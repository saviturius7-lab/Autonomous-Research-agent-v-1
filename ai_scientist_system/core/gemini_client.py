"""Gemini client wrapper with graceful local fallback.

If the `google-generativeai` package or API key is unavailable, this client
returns deterministic, structured text so the pipeline can run without errors.
"""

from __future__ import annotations

import os
from typing import Optional


class GeminiClient:
    """Small wrapper around Gemini with safe fallback behavior."""

    def __init__(self, model: str = "gemini-1.5-flash") -> None:
        self.model_name = model
        self._model = None
        self._api_available = False

        api_key = (
            os.getenv("GEMINI_API_KEY")
            or os.getenv("GEMINI_KEY_1")
            or os.getenv("GEMINI_KEY_2")
            or os.getenv("GEMINI_KEY_3")
            or os.getenv("GEMINI_KEY_4")
        )

        if not api_key:
            return

        try:
            import google.generativeai as genai  # type: ignore

            genai.configure(api_key=api_key)
            self._model = genai.GenerativeModel(model)
            self._api_available = True
        except Exception:
            self._model = None
            self._api_available = False

    def generate(self, prompt: str, *, system_hint: Optional[str] = None) -> str:
        """Generate text from Gemini when available, else deterministic fallback."""
        if self._api_available and self._model is not None:
            final_prompt = prompt if not system_hint else f"{system_hint}\n\n{prompt}"
            try:
                response = self._model.generate_content(final_prompt)
                text = getattr(response, "text", "")
                if text:
                    return text
            except Exception:
                pass

        snippet = " ".join(prompt.split())[:260]
        return (
            "[Fallback GeminiClient Response]\n"
            "Gemini API unavailable; generated deterministic placeholder output.\n"
            f"Prompt snippet: {snippet}"
        )
