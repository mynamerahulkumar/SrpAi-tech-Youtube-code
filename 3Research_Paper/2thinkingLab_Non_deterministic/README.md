## Defeating Nondeterminism in LLM Inference — Manim Video

This project renders a 6–8 minute educational video (slides + animations) using Manim, based on the Thinking Machines blog/PDF "Defeating Nondeterminism in LLM Inference".

### Install

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

If you prefer `pipx`/`uv`, use that instead.

### Render

```bash
manim -pqh video/nondeterminism_manim.py FinalCompositeScene
```

- `-pqh` opens the preview, high quality. For production: `-p --format=mp4 -ql` for faster draft or `-p --format=mp4 -qh` for high quality.

### Timing

The script targets ~6–8 minutes. If your machine renders faster/slower TTS overlays or you want longer explanations, adjust `SCENE_DURATIONS` and `VOICEOVER_PAUSE` in `video/nondeterminism_manim.py`.

### Sources

- Blog/PDF: Defeating Nondeterminism in LLM Inference
  - Blog: https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/
  - PDF: resources/Defeating_Nondeterminism_in_LLM.pdf


