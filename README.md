AI Translator
===============

Simple AI translation project using Hugging Face MarianMT.

Quickstart
----------

1. Create a Python virtual environment and activate it:

Unix / macOS:

```bash
python -m venv .venv
source .venv/bin/activate
```

Windows (PowerShell):

```powershell
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the web app:

```bash
python app.py
```

4. Use the CLI:

```bash
python cli.py --text "Hello world" --src en --tgt fr
```

Notes
-----
- Models are loaded from Hugging Face (internet required).
- Large models may require GPU or take time to download.
