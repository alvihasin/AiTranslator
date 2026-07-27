try:
	from .model import Translator  # type: ignore
except Exception:
	# Provide a lightweight fallback when transformers or torch aren't available.
	class Translator:
		def __init__(self, src: str = "en", tgt: str = "fr", model_name=None, device=None):
			self.src = src
			self.tgt = tgt

		def translate(self, text, max_length: int = 512):
			# Simple echo fallback with a clear notice
			if text is None:
				return ""
			if isinstance(text, str):
				return f"[NO-MODEL] ({self.src}->{self.tgt}) {text}"
			return [f"[NO-MODEL] ({self.src}->{self.tgt}) {t}" for t in text]

__all__ = ["Translator"]
