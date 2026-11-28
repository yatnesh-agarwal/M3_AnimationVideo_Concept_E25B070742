# Linear Transformations — silent Manim recreation

## Video Details
- Duration: **4 minutes 50 seconds (4:50)**
- Format: MP4
- Aspect ratio: 16:9 landscape
- Resolution: 1080p
- Frame rate: 30 fps
- Video encoding: H.264
- Audio: No audio track

The video includes an opening frame with the project title, concept, student name, and ID, and a closing frame with the summary and credits.

## Contents
- `manim_scene.py` — editable Manim Community Edition scene, divided into six chapters.
- `render_video.py` — self-contained Pillow/FFmpeg renderer with procedurally drawn vectors and marker.
- `assets/keyframes/` — visual keyframes used for the delivered MP4.
- `encode_keyframes.sh` — rebuilds the included silent MP4 from the supplied keyframes.
- `linear_transformations_silent.mp4` — rendered silent 1080p video.
- `storyboard.pdf` — chapter-by-chapter storyboard and mathematical content.
- `requirements.txt` — Python dependencies.

## Credits, Tools & AI Disclosure
- **Animation engine:** Manim Community Edition (Python)
- **Graphics & mathematics:** NumPy, Pillow, LaTeX
- **Video encoding:** FFmpeg (1080p, 30 fps, H.264)
- **AI assistance:** ChatGPT was used for script refinement and Manim animation assistance.

### Mathematical References
- M3 Linear Algebra Course Syllabus
- Gilbert Strang, *Introduction to Linear Algebra*
- 3Blue1Brown, *Essence of Linear Algebra*

## Render the included silent video
The pre-rendered MP4 is included. To reproduce the exact delivered keyframe-based MP4:
```bash
bash encode_keyframes.sh
```
To render the procedural vector version from Python instead:
```bash
python render_video.py linear_transformations_silent.mp4
```
Requires FFmpeg and Pillow. Both paths write H.264 video with no audio stream. The delivered MP4 is a keyframe-driven visual reconstruction; the included Manim scene is the editable animation source.

## Render with Manim
Install the dependencies and system packages required by Manim Community Edition (Cairo, Pango, FFmpeg), then:
```bash
manim -pqh manim_scene.py LinearTransformations
```
For final 1080p quality:
```bash
manim -qh manim_scene.py LinearTransformations
```
Manim's `-qh` flag selects high quality. Rendering through Manim may require more time and a working Cairo/Pango installation.

## Viva guide: how the code works
1. `construct()` calls the six chapter methods in presentation order.
2. `heading()` creates a consistent serif chapter title.
3. `plane()` creates a coordinate grid using `NumberPlane`.
4. `notes()` places the mathematical explanation on the right side.
5. `Arrow`, `GrowArrow`, `Create`, `Write`, and `Transform` animate mathematical objects.
6. The linearity chapter illustrates additivity, scalar multiplication, and the fixed-origin condition.
7. The basis chapter explains that the columns of a matrix are the images of the standard basis vectors.
8. The Mira example applies the same linear combination to the transformed basis vectors.
9. The determinant chapter shows area scaling and orientation.
10. The summary condenses the three main ideas.

## Mathematical convention used in the example
The displayed matrix is
\[
A=\begin{bmatrix}2&1\\0&1\end{bmatrix}.
\]
Its columns are `T(e1) = (2, 0)` and `T(e2) = (1, 1)`. For `v = e1 + 2e2 = (1, 2)`,
`T(v) = (2, 0) + 2(1, 1) = (4, 2)`. Its determinant is `2`, so areas are
scaled by a factor of `|det(A)| = 2` and orientation is preserved.

## Notes on fidelity
This is a carefully reconstructed, source-inspired animation, not a frame-for-frame copy.
Scene headings, the basis-vector explanation, the worked transformation, determinant
interpretation, dark palette, coordinate-grid aesthetic, and mascot marker are retained.
The reference audio has been removed completely. The delivered video is silent.