"""Regenerate the standalone Colab notebook after changing crank.py."""
from pathlib import Path
import json

cells = [
    '# Crank Studio\nRun all cells in a fresh Colab runtime. Select en or hi below. Two cells write drives.py and crank.py in the runtime.',
    '!apt-get update -qq && apt-get install -y -qq ffmpeg fonts-dejavu-core fonts-noto-core\n%pip install -q "Pillow>=10.2,<14"',
    '%%writefile drives.py\n' + Path('drives.py').read_text(),
    '%%writefile crank.py\n' + Path('crank.py').read_text(),
    '''scene = "gears" #@param ["crank","gears","rack","yoke"]
language = "hi" #@param ["hi","en"]
width = 540 #@param [360,540,720,1080] {type:"raw"}
from subprocess import run
from IPython.display import Video
run(["python","crank.py","--scene",scene,"--lang",language,"--width",str(width)], check=True)
Video("crank.mp4",embed=True,width=300)''',
    'from google.colab import files\nfiles.download("crank.mp4")'
]
book = dict(nbformat=4, nbformat_minor=4, metadata=dict(
    kernelspec=dict(name='python3', display_name='Python 3')), cells=[])
for i, source in enumerate(cells):
    cell = dict(cell_type='markdown', source=source.splitlines(True), metadata={})
    if i:
        cell.update(cell_type='code', outputs=[], execution_count=None)
    book['cells'].append(cell)
Path('CrankStudio.ipynb').write_text(json.dumps(book, indent=1, ensure_ascii=False))
