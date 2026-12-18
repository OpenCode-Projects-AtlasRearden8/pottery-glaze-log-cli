"""Tests for ollama endpoint configuration and fallback behavior."""

import os

from pottery_glaze_log.ollama import get_endpoint_url, DEFAULT_OLLAMA_URL


def test_get_endpoint_url_default():
    url = get_endpoint_url()
    assert url == DEFAULT_OLLAMA_URL.rstrip("/") + "/v1/chat/completions"


def test_get_endpoint_url_with_base():
    url = get_endpoint_url("http://example.com/")
    assert url == "http://example.com/v1/chat/completions"


def test_get_endpoint_url_env_override(monkeypatch):
    monkeypatch.setenv("OLLAMA_URL", "http://custom:1234")
    url = get_endpoint_url()
    assert url == "http://custom:1234/v1/chat/completions"


def test_get_endpoint_url_explicit_wins(monkeypatch):
    monkeypatch.setenv("OLLAMA_URL", "http://custom:1234")
    url = get_endpoint_url("http://example.com")
    assert url == "http://example.com/v1/chat/completions"


def test_troubleshoot_falls_back(monkeypatch, capsys):
    from pottery_glaze_log import ollama
    ollama.troubleshoot("crawling", 6, "http://localhost:1")  # nothing listening
    out = capsys.readouterr().out
    assert "[Local] For 'crawling' at cone 6:" in out
