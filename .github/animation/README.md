# Render the comparison GIF

The [HTML source](../../assets/features/skill-and-ryze.html) shows the results from the [sample audit](../../examples/real-run-audit.md). The renderer takes six screenshots in a local Chromium browser and combines them with Pillow.

```text
python .github/animation/render.py --browser <browser-path> --work-dir <render-directory>
```
