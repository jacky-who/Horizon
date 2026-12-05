"""YouTube video transcript extractor using native httpx (zero extra dependencies)."""

from __future__ import annotations

import html
import json
import logging
import re
import xml.etree.ElementTree as ET
from typing import Any, List, Optional
from urllib.parse import parse_qs, urlparse

import httpx

from .base import BaseExtractor
from ..models import YouTubeTranscriptExtractorConfig

logger = logging.getLogger(__name__)

_WATCH_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/135.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9,zh-CN;q=0.8",
}

_INNERTUBE_URL = "https://www.youtube.com/youtubei/v1/player"
_ANDROID_CONTEXT = {
    "client": {
        "clientName": "ANDROID",
        "clientVersion": "20.10.38",
        "hl": "en",
        "gl": "US",
    }
}


def extract_video_id(url: str) -> Optional[str]:
    """Extract 11-char YouTube video ID from common YouTube URL formats."""
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    if host.endswith("youtu.be"):
        vid = parsed.path.lstrip("/").split("/")[0]
        return vid if re.fullmatch(r"[\w-]{11}", vid) else None
    if "youtube.com" in host:
        qs = parse_qs(parsed.query)
        if "v" in qs and qs["v"]:
            vid = qs["v"][0]
            return vid if re.fullmatch(r"[\w-]{11}", vid) else None
        for prefix in ("/shorts/", "/live/", "/embed/"):
            if parsed.path.startswith(prefix):
                vid = parsed.path[len(prefix) :].split("/")[0]
                return vid if re.fullmatch(r"[\w-]{11}", vid) else None
    return None


def _pick_best_track(
    tracks: List[dict[str, Any]], preferred_langs: List[str]
) -> Optional[dict[str, Any]]:
    """Select the highest-priority caption track (manual preferred over auto-generated)."""
    if not tracks:
        return None

    def score(track: dict[str, Any]) -> tuple[int, int]:
        lang = str(track.get("languageCode", "")).lower()
        is_asr = 1 if track.get("kind") == "asr" else 0
        for idx, pref in enumerate(preferred_langs):
            p = pref.lower()
            if lang == p or lang.startswith(p + "-"):
                return (idx, is_asr)
        return (len(preferred_langs), is_asr)

    return min(tracks, key=score)


def _parse_json3(raw: str) -> str:
    data = json.loads(raw)
    chunks: List[str] = []
    for event in data.get("events", []):
        segs = event.get("segs")
        if not segs:
            continue
        piece = "".join(s.get("utf8", "") for s in segs).replace("\n", " ").strip()
        if piece:
            chunks.append(piece)
    return re.sub(r"\s+", " ", " ".join(chunks)).strip()


def _parse_xml(raw: str) -> str:
    root = ET.fromstring(raw)
    chunks: List[str] = []
    for elem in root.iter():
        if elem.tag in ("text", "p") and elem.text:
            piece = html.unescape(elem.text).replace("\n", " ").strip()
            if piece:
                chunks.append(piece)
    return re.sub(r"\s+", " ", " ".join(chunks)).strip()


class YouTubeTranscriptExtractor(BaseExtractor):
    """Fetch YouTube video captions as clean text for AI summarization."""

    def __init__(self, config: YouTubeTranscriptExtractorConfig):
        self._config = config

    async def extract(self, url: str, client: httpx.AsyncClient) -> Optional[str]:
        video_id = extract_video_id(url)
        if not video_id:
            return None

        tracks = await self._fetch_tracks_innertube(video_id, client)
        if not tracks:
            tracks = await self._fetch_tracks_watch_page(video_id, client)
        if not tracks:
            logger.info("No caption tracks found for YouTube video %s", video_id)
            return None

        track = _pick_best_track(tracks, self._config.languages)
        if not track or not track.get("baseUrl"):
            return None

        base_url = track["baseUrl"]
        text = await self._download_track(base_url, client)
        if not text:
            return None

        lang = track.get("languageCode", "unknown")
        kind = "auto-captions" if track.get("kind") == "asr" else "captions"
        header = f"[YouTube Transcript ({lang}, {kind})]\n"
        limit = max(1000, self._config.max_chars)
        return (header + text)[:limit]

    async def _fetch_tracks_innertube(
        self, video_id: str, client: httpx.AsyncClient
    ) -> List[dict[str, Any]]:
        try:
            resp = await client.post(
                _INNERTUBE_URL,
                json={"context": _ANDROID_CONTEXT, "videoId": video_id},
                headers={"User-Agent": "com.google.android.youtube/20.10.38 (Linux; U; Android 14)"},
                timeout=15.0,
            )
            resp.raise_for_status()
            data = resp.json()
            return (
                data.get("captions", {})
                .get("playerCaptionsTracklistRenderer", {})
                .get("captionTracks", [])
            ) or []
        except Exception as exc:
            logger.debug("Innertube caption fetch failed for %s: %s", video_id, exc)
            return []

    async def _fetch_tracks_watch_page(
        self, video_id: str, client: httpx.AsyncClient
    ) -> List[dict[str, Any]]:
        try:
            resp = await client.get(
                f"https://www.youtube.com/watch?v={video_id}",
                headers=_WATCH_HEADERS,
                follow_redirects=True,
                timeout=15.0,
            )
            resp.raise_for_status()
            m = re.search(r'"captionTracks"\s*:\s*(\[.*?\])', resp.text)
            if not m:
                return []
            return json.loads(m.group(1))
        except Exception as exc:
            logger.debug("Watch page caption fetch failed for %s: %s", video_id, exc)
            return []

    async def _download_track(
        self, base_url: str, client: httpx.AsyncClient
    ) -> Optional[str]:
        # Try json3 first (cleanest), fallback to default XML.
        sep = "&" if "?" in base_url else "?"
        try:
            resp = await client.get(f"{base_url}{sep}fmt=json3", headers=_WATCH_HEADERS, timeout=15.0)
            resp.raise_for_status()
            if resp.text.lstrip().startswith("{"):
                parsed = _parse_json3(resp.text)
                if parsed:
                    return parsed
        except Exception as exc:
            logger.debug("json3 caption parse failed, falling back to XML: %s", exc)

        try:
            resp = await client.get(base_url, headers=_WATCH_HEADERS, timeout=15.0)
            resp.raise_for_status()
            return _parse_xml(resp.text) or None
        except Exception as exc:
            logger.warning("Failed to download YouTube caption track: %s", exc)
            return None
