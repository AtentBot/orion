"""Testes do Text-to-Speech (ElevenLabs)."""
from __future__ import annotations

from unittest.mock import AsyncMock, MagicMock, patch

import pytest


@pytest.mark.asyncio
async def test_synthesize_success() -> None:
    """Testa síntese de voz bem-sucedida."""
    mock_resp = MagicMock()
    mock_resp.status_code = 200
    mock_resp.raise_for_status = MagicMock()
    mock_resp.content = b"audio_mp3_bytes"

    with patch("orion.voice.tts.settings") as mock_settings, \
         patch("httpx.AsyncClient") as mock_client_cls:
        mock_settings.elevenlabs_voice_id = "voice123"
        mock_settings.elevenlabs_api_key.get_secret_value.return_value = "xi-key"

        mock_client = AsyncMock()
        mock_client.post.return_value = mock_resp
        mock_client.__aenter__ = AsyncMock(return_value=mock_client)
        mock_client.__aexit__ = AsyncMock(return_value=False)
        mock_client_cls.return_value = mock_client

        from orion.voice.tts import synthesize_speech

        result = await synthesize_speech("Olá, como vai?")

        assert result == b"audio_mp3_bytes"
        mock_client.post.assert_awaited_once()


@pytest.mark.asyncio
async def test_synthesize_failure_returns_empty_bytes() -> None:
    """Testa que falha retorna bytes vazio."""
    with patch("orion.voice.tts.settings") as mock_settings, \
         patch("httpx.AsyncClient") as mock_client_cls:
        mock_settings.elevenlabs_voice_id = "voice123"
        mock_settings.elevenlabs_api_key.get_secret_value.return_value = "xi-key"

        mock_client = AsyncMock()
        mock_client.post.side_effect = Exception("ElevenLabs down")
        mock_client.__aenter__ = AsyncMock(return_value=mock_client)
        mock_client.__aexit__ = AsyncMock(return_value=False)
        mock_client_cls.return_value = mock_client

        from orion.voice.tts import synthesize_speech

        result = await synthesize_speech("Teste")

        assert result == b""


@pytest.mark.asyncio
async def test_synthesize_sends_voice_settings() -> None:
    """Testa que as configurações de voz são enviadas no request."""
    mock_resp = MagicMock()
    mock_resp.status_code = 200
    mock_resp.raise_for_status = MagicMock()
    mock_resp.content = b"audio"

    with patch("orion.voice.tts.settings") as mock_settings, \
         patch("httpx.AsyncClient") as mock_client_cls:
        mock_settings.elevenlabs_voice_id = "voice456"
        mock_settings.elevenlabs_api_key.get_secret_value.return_value = "xi-key"

        mock_client = AsyncMock()
        mock_client.post.return_value = mock_resp
        mock_client.__aenter__ = AsyncMock(return_value=mock_client)
        mock_client.__aexit__ = AsyncMock(return_value=False)
        mock_client_cls.return_value = mock_client

        from orion.voice.tts import synthesize_speech

        await synthesize_speech("Teste de voz")

        call_kwargs = mock_client.post.call_args
        url = call_kwargs.args[0] if call_kwargs.args else call_kwargs[0][0]
        assert "voice456" in url
        payload = call_kwargs.kwargs.get("json") or call_kwargs[1].get("json")
        assert payload["text"] == "Teste de voz"
        assert "voice_settings" in payload
        assert payload["voice_settings"]["stability"] == 0.65
