# Linear Transformations — GitHub Project

This repository packages the **latest uploaded video** (`video/linear_transformations_final.mp4`), its updated storyboard, representative frame references, and editable Manim source for the mathematical animation concepts.

## Current deliverable

| Property | Value |
|---|---|
| Video | `video/linear_transformations_final.mp4` |
| Duration | 4 minutes 40.4 seconds (280.4 s) |
| Resolution | 1920 × 1080 (Full HD) |
| Aspect ratio | 16:9 |
| Frame rate | 30 fps |
| Video codec | H.264 / MP4 |
| Audio stream | AAC stereo, 48 kHz |
| Storyboard | `docs/storyboard_updated.pdf` |

The supplied MP4 contains an AAC audio stream. Metadata alone does not identify the speaker or verify a particular voice identity.

## Project structure

```text
Linear_Transformations_GitHub/
├── README.md
├── VIDEO_METADATA.txt
├── requirements.txt
├── .gitignore
├── video/linear_transformations_final.mp4
├── docs/storyboard_updated.pdf
├── src/manim_scene.py
├── assets/reference_frames/ (six chapter stills)
└── legacy_draft/
    ├── README_earlier_silent_draft.md
    └── render_video_earlier_silent_draft.py
```

## Storyboard and scene sequence

The updated storyboard is based on the latest MP4 and sampled visual frames. It divides the video into six approximate chapters:

1. **A map that changes** — 0:00–0:55
2. **The rules of the journey** — 0:55–1:35
3. **Two arrows tell the story** — 1:35–2:15
4. **Find Mira’s destination** — 2:15–2:55
5. **What changed—and what survived?** — 2:55–3:55
6. **The map is now yours** — 3:55–4:40.4

See `docs/storyboard_updated.pdf` for visual reference frames, equations, explanations and M3 viva talking points. Chapter boundaries are approximate editorial timings.

## Mathematical example

The transformation is represented by

\[
A = \begin{bmatrix}2 & 1\\0 & 1\end{bmatrix}.
\]

Its columns are the images of the standard basis vectors: `T(e1) = (2, 0)` and `T(e2) = (1, 1)`. For `v = (1, 2) = e1 + 2e2`:

\[
T(v)=(2,0)+2(1,1)=(4,2).
\]

The determinant is `2`, so areas scale by `|det(A)| = 2`, and the positive sign means orientation is preserved.

## Manim source

`src/manim_scene.py` is an editable Manim Community Edition reference scene. It demonstrates coordinate planes, arrows, vector addition, basis images, matrix columns, the worked example, and determinant/area interpretation.

**Reproducibility note:** the latest MP4 was supplied as a rendered video file. The included Manim scene is a separate editable reference implementation; it is **not** asserted to regenerate the uploaded MP4 frame-for-frame or with identical timing. The earlier Pillow/FFmpeg silent-draft renderer is stored under `legacy_draft/` and is explicitly labelled as an earlier draft, not the current video build process.

### Install Manim

Manim Community Edition requires FFmpeg and system dependencies for Cairo/Pango. Then install Python packages:

```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\\Scripts\\activate
python -m pip install -r requirements.txt
```

Render the editable reference scene:

```bash
manim -pqh src/manim_scene.py LinearTransformations
```

This creates an independent Manim render. It does not overwrite the supplied final MP4.

## Check the delivered MP4

```bash
ffprobe -v error -show_entries format=duration:stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels -of json video/linear_transformations_final.mp4
```

## M3 viva talking points

- A linear transformation preserves vector addition and scalar multiplication.
- The images of the standard basis vectors become the columns of the matrix.
- Once the basis images are known, linearity determines the transformation for every vector.
- The determinant gives signed area scaling in two dimensions; its sign records orientation.
- A non-zero determinant means the transformation is invertible.

## Notes

- The storyboard describes the current 4:40.4 video, not the earlier 5:30 silent draft.
- The six JPEGs in `assets/reference_frames/` are representative stills sampled from the current video.
