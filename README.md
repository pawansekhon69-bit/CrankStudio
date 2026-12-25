# Crank Studio

## Day-to-Day 3D

[Download the five original source kits and production tools](DayToDay3D.zip) · [Read the step-by-step guide](DayToDay3D.md)

Follow a zip tie, lighter, fuel nozzle, air hammer or truck horn from the outside into the mechanism. Each project has ten review images, a timing sheet, Hindi text for Muse and subtitles. The kit includes a Blender preview script and a tool to synchronize exported voice clips. Recorded narration is separate. The lighter previews are drafts.

![Ten frames from the NozzleFlow cutaway](NozzleFlow-Review.jpg)

## Python animation generator

Create silent vertical mechanical lessons for apprentices. Version 0.2 includes four mechanisms. English and Hindi captions are burned into the video.

![Animated preview of gears, a rack and a Scotch yoke](drives.gif)

| Scene | What to watch | Classroom question |
| --- | --- | --- |
| crank | Piston with a connecting rod | When does the piston stop briefly? |
| gears | 24 and 48 tooth spur gears | How far does the large gear turn per input revolution? |
| rack | A reversing pinion and sliding rack | How does the travel depend on pitch radius? |
| yoke | A rotating pin in a horizontal slot | Why does the slider stop at the top and bottom? |

## Try it in a browser

[Open the notebook in Colab](https://colab.research.google.com/github/pawansekhon69-bit/CrankStudio/blob/main/CrankStudio.ipynb) or upload CrankStudio.ipynb to [Colab](https://colab.research.google.com/) using File → Upload notebook. Run all cells in a fresh CPU runtime. The notebook includes the renderer. Change scene, language or width and rerun the last two cells for another export.

## Local rendering on Ubuntu

Use Python 3.11 or later in a virtual environment.

    sudo apt-get update
    sudo apt-get install ffmpeg fonts-dejavu-core fonts-noto-core
    python -m pip install -r requirements.txt
    python crank.py --scene gears --turns 4 --output gears.mp4
    python crank.py --scene rack --lang hi --output steering.mp4
    python crank.py --scene yoke --output yoke.mp4
    python crank.py --lang hi --width 540 --output lesson-hi.mp4
    python crank.py --lang en --seconds 10 --turns 5 --output lesson-en.mp4

Default output is crank.mp4 at 1080 × 1920, 30 fps. Existing output is overwritten. Width choices are 360, 540, 720 and 1080. Hindi needs a Pillow build with RAQM. Edit TEXT in crank.py or LESSONS in drives.py to change captions. Keep each sentence short enough for a phone.

## What moves

For gears, the driven angle is −24/48 times the input angle. Use an even number of turns for a seamless gear cycle. For the rack, one radian of clockwise input moves the rack 45 mm left at the chosen pitch radius. The yoke displacement is 38 sin(θ) mm with downward positive. For rack and yoke, --turns counts complete oscillations. Gear teeth are simplified profiles. See the [KHK gear dimension reference](https://cdn.imagearchive.com/homemodelenginemachinist/data/attach/74/74343-Calculation-of-Gear-Dimensions-KHK-Gears.pdf).

### Slider-crank

With crank angle measured from vertical, crankpin coordinates are x = r sin θ and y = r cos θ. The wrist pin stays on the centerline at y + √(L² − x²). With r = 40 mm and L = 145 mm the stroke is 80 mm. See [slider-crank geometry](https://catalogimages.wiley.com/images/db/pdf/9781119454502.excerpt.pdf).

This is an educational schematic. The camera projects 3D cylinder surfaces and layered links into a 2D drawing. The front half of the bore is removed. Joint sizes and depth offsets are illustrative. The crank turns uniformly. No combustion, forces or collision simulation is included.

## Contribute

Try a lesson with an apprentice. Can they point out the crankpin and explain why the stroke is twice the radius? Report unclear captions and motion errors through the issue template. Include a timestamp and steps to reproduce.

Run python -m unittest -v before opening a pull request. Add a regression test for each fixed bug. Run python notebook.py after renderer changes and check a short MP4 in each affected language. For new mechanisms include the governing relationship and a source. A useful next lesson would plot piston speed near each dead center.

Licensed under Apache-2.0. Development included AI assistance.
