# Illustrated guide

Open [explore.html](explore.html) in a browser for four interactive steps. The HTML is self-contained. The animated [guide.gif](guide.gif) shows the same deductions.

With Pillow 10.1 or later already available, run:

    python3 figures/make_guide.py

The diagram text is stored in [steps.json](steps.json).

## Rotating coordinate model

The model illustrates Q3475; see the repo proof for the argument. Schematic positions. The highlighted edges have actual weight two; the other drawing edges indicate original membership.

The HTML viewer is offline and embeds its coordinate data. The GIF is a full 48-frame azimuth rotation. Both use orthographic projection and the same numerical unit on every axis. Categorical and schematic axes are identified in the viewer. The point and edge coordinates and legend are in rotate-model.json.

To regenerate both files from this directory with Python and Pillow:

    python3 render_rotate.py --font '/path/to/Regular.ttf' --bold '/path/to/Bold.ttf'

Use a regular font with Greek and mathematical glyphs. Alternate fonts may change GIF bytes.
