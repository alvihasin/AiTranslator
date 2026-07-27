from typing import Optional
from transformers import MarianMTModel, MarianTokenizer
import torch


class Translator:
    """Simple wrapper around MarianMT for language-pair translation.

    Default model is Helsinki-NLP/opus-mt-<src>-<tgt>.
    """

    def __init__(self, src: str = "en", tgt: str = "fr", model_name: Optional[str] = None, device: Optional[str] = None):
        self.src = src
        self.tgt = tgt
        self.model_name = model_name or f"Helsinki-NLP/opus-mt-{src}-{tgt}"
        requested = device or ("cuda" if torch.cuda.is_available() else "cpu")
        # ensure valid device
        if requested.startswith("cuda") and not torch.cuda.is_available():
            self.device = "cpu"
        else:
            self.device = requested
        self._load()

    def _load(self):
        try:
            self.tokenizer = MarianTokenizer.from_pretrained(self.model_name)
            self.model = MarianMTModel.from_pretrained(self.model_name).to(self.device)
        except Exception:
            # raise with model context to help debugging
            raise RuntimeError(f"Failed to load model '{self.model_name}'. Check internet connection and model name.")

    def translate(self, text, max_length: int = 512):
        if text is None:
            return ""
        single = isinstance(text, str)
        texts = [text] if single else list(text)
        inputs = self.tokenizer(texts, return_tensors="pt", padding=True, truncation=True)
        # move tensors to device if necessary
        try:
            inputs = {k: v.to(self.device) for k, v in inputs.items()}
            translated = self.model.generate(**inputs, max_length=max_length)
        except Exception as e:
            raise RuntimeError(f"Translation failed: {e}")
        outputs = [self.tokenizer.decode(t, skip_special_tokens=True) for t in translated]
        return outputs[0] if single else outputs
