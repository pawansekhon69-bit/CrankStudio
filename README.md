# Crank Studio

Create silent vertical mechanical lessons for apprentices. Version 0.1 models one mechanism, a centered slider-crank. English and Hindi captions are burned into the video.

![Connecting rod cutaway](example.png)

## Try it in a browser

[Open the notebook in Colab](https://colab.research.google.com/github/pawansekhon69-bit/CrankStudio/blob/main/CrankStudio.ipynb) or upload CrankStudio.ipynb to [Colab](https://colab.research.google.com/) using File → Upload notebook. Run all cells in a fresh CPU runtime. The notebook includes the renderer. Change language or width and rerun the last two cells for another export.

## Local rendering on Ubuntu

Use Python 3.11 or later in a virtual environment.

    sudo apt-get update
    sudo apt-get install ffmpeg fonts-dejavu-core fonts-noto-core
    python -m pip install -r requirements.txt
    python crank.py --lang hi --width 540 --output lesson-hi.mp4
    python crank.py --lang en --seconds 10 --turns 5 --output lesson-en.mp4

Default output is crank.mp4 at 1080 × 1920, 30 fps. Existing output is overwritten. Width choices are 360, 540, 720 and 1080. Hindi needs a Pillow build with RAQM. Edit TEXT in crank.py to change captions. Keep each sentence short enough for a phone.

## What moves

With crank angle measured from vertical, crankpin coordinates are x = r sin θ and y = r cos θ. The wrist pin stays on the centerline at y + √(L² − x²). With r = 40 mm and L = 145 mm the stroke is 80 mm. See [slider-crank geometry](https://catalogimages.wiley.com/images/db/pdf/9781119454502.excerpt.pdf).

This is an educational schematic. The camera projects 3D cylinder surfaces and layered links into a 2D drawing. The front half of the bore is removed. Joint sizes and depth offsets are illustrative. The crank turns uniformly. No combustion, forces or collision simulation is included.

## Contribute

Try a lesson with an apprentice. Can they point out the crankpin and explain why the stroke is twice the radius? Report unclear captions and motion errors through the issue template. Include a timestamp and steps to reproduce.

Run python -m unittest -v before opening a pull request. Add a regression test for each fixed bug. Run python notebook.py after renderer changes and check a short MP4 in each affected language. For new mechanisms include the governing relationship and a source. A useful next lesson would plot piston speed near each dead center.

Licensed under Apache-2.0. Development included AI assistance.
