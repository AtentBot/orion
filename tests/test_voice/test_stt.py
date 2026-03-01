"""Testes do Speech-to-Text (Whisper)."""
from __future__ import annotations

from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from orion.models import TranscriptionResult


@pytest.mark.asyncio
async def test_transcribe_success() -> None:
    """Testa transcrição bem-sucedida de áudio."""
    mock_resp = MagicMock()
    mock_resp.status_code = 200
    mock_resp.raise_for_status = MagicMock()
    mock_resp.json.return_value = {"text": "Quero um sistema de CRM"}

    with patch("orion.voice.stt.settings"), \
         patch("httpx.AsyncClient") as mock_client_cls:
        mock_client = AsyncMock()
        mock_client.post.return_value = mock_resp
        mock_client.__aenter__ = AsyncMock(return_value=mock_client)
        mock_client.__aexit__ = AsyncMock(return_value=False)
        mock_client_cls.return_value = mock_client

        from orion.voice.stt import transcribe_audio

        result = await transcribe_audio(b"fake_audio_bytes")

        assert isinstance(result, TranscriptionResult)
        assert result.text == "Quero um sistema de CRM"
        assert result.language == "pt"


@pytest.mark.asyncio
async def test_transcribe_failure_returns_empty() -> None:
    """Testa que falha retorna TranscriptionResult com texto vazio."""
    with patch("orion.voice.stt.settings"), \
         patch("httpx.AsyncClient") as mock_client_cls:
        mock_client = AsyncMock()
        mock_client.post.side_effect = Exception("API down")
        mock_client.__aenter__ = AsyncMock(return_value=mock_client)
        mock_client.__aexit__ = AsyncMock(return_value=False)
        mock_client_cls.return_value = mock_client

        from orion.voice.stt import transcribe_audio

        result = await transcribe_audio(b"fake_audio")

        assert isinstance(result, TranscriptionResult)
        assert result.text == ""


@pytest.mark.asyncio
async def test_transcribe_with_language() -> None:
    """Testa que o parâmetro language é passado corretamente."""
    mock_resp = MagicMock()
    mock_resp.status_code = 200
    mock_resp.raise_for_status = MagicMock()
    mock_resp.json.return_value = {"text": "Hello world"}

    with patch("orion.voice.stt.settings"), \
         patch("httpx.AsyncClient") as mock_client_cls:
        mock_client = AsyncMock()
        mock_client.post.return_value = mock_resp
        mock_client.__aenter__ = AsyncMock(return_value=mock_client)
        mock_client.__aexit__ = AsyncMock(return_value=False)
        mock_client_cls.return_value = mock_client

        from orion.voice.stt import transcribe_audio

        result = await transcribe_audio(b"audio", language="en")

        assert result.language == "en"
        call_kwargs = mock_client.post.call_args
        data = call_kwargs.kwargs.get("data") or call_kwargs[1].get("data")
        assert data["language"] == "en"
