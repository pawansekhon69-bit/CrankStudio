"""Orthographic cutaway of a centered slider-crank. Coordinates in mm."""
import argparse
from drives import LESSONS, draw_drive
import subprocess
from functools import lru_cache
from math import sin, cos, sqrt, tau, pi
from PIL import Image, ImageDraw, ImageFont, features

TEXT = {
    'en': [('PISTON', 'The piston moves straight.'),
           ('CONNECTING ROD', 'The rod swings as it moves.'),
           ('CRANKPIN', 'This pin travels in a circle.'),
           ('STROKE', 'One turn. One round trip.'),
           ('NEXT', 'Why is it slower at the ends?')],
    'hi': [('पिस्टन', 'पिस्टन सीधा ऊपर और नीचे चलता है।'),
           ('कनेक्टिंग रॉड', 'रॉड चलते हुए झूलती है।'),
           ('क्रैंक पिन', 'यह पिन गोल घूमता है।'),
           ('स्ट्रोक', 'एक चक्कर में एक बार ऊपर और नीचे।'),
           ('अगला सवाल', 'दोनों सिरों पर गति क्यों घटती है?')]
}


def pose(angle, r=40, length=145):
    if not 0 < r < length:
        raise ValueError('Require 0 < crank radius < rod length')
    x, y = r*sin(angle), r*cos(angle)
    return x, y, y + sqrt(length**2 - x**2)


@lru_cache(None)
def font(size, lang):
    if lang == 'hi' and not features.check('raqm'):
        raise RuntimeError('Hindi requires Pillow with libraqm')
    name = 'NotoSansDevanagari-Bold' if lang == 'hi' else 'DejaVuSans-Bold'
    return ImageFont.truetype(name + '.ttf', size)


def frame(t, lang='en', width=1080, turns=5):
    u = width/1080
    im = Image.new('RGB', (width, width*16//9), '#091522')
    d = ImageDraw.Draw(im)
    for i in range(0, 1920, 72):
        d.line((0,i*u,width,i*u), '#102234')
        if i < 1080:
            d.line((i*u,0,i*u,1920*u), '#102234')
    gold, white, mint = '#ffcb46', '#f1f6ff', '#52e1d2'

    def label(y, text, size, color, language='en'):
        while True:
            f = font(round(size*u), language)
            if d.textlength(text, font=f) < width*.82:
                break
            size -= 1
        d.text((width*.48,y*u), text, color, font=f, anchor='mm')

    index = min(4, int(t*5))
    title, caption = TEXT[lang][index]
    label(175, 'CRANK STUDIO    /    01', 30, mint)
    label(282, title, 68, gold, lang)
    label(1515, caption, 52, white, lang)
    label(1610, 'R  40 mm      /      S  80 mm', 32, mint)
    d.rectangle((150*u,1680*u,(150+740*t)*u,1686*u), gold)

    a = tau*turns*t
    x, y, h = pose(a)
    yaw = .31*cos(tau*t)
    zoom = sin(pi*t)**2
    scale = (3.1+.45*zoom)*u

    def p(X,Y,Z=0):
        depth = Z*cos(yaw)-X*sin(yaw)
        return (520*u+scale*(X*cos(yaw)+Z*sin(yaw)),
                (917+60*zoom)*u-scale*(.985*(Y-80)-.17*depth))

    def disk(X,Y,Z,r,color):
        d.polygon([p(X+r*cos(i*tau/80),Y+r*sin(i*tau/80),Z)
                   for i in range(80)],color)

    def link(A,B,w,color):
        d.line([p(*A),p(*B)],color,round(scale*w))
        for joint in (A,B):
            disk(*joint,w/2,color)

    # Cylinder strips, back shell first. Front half remains open.
    def barrel(lo,hi,r,base,back=False):
        points = []
        for j in range(121):
            b = pi*j/120
            X,Z = r*cos(b), r*sin(b)*(-1 if back else 1)
            points.append((p(X,lo,Z),p(X,hi,Z)))
            if j:
                k = .45+.42*sin(b)+.38*abs(cos(b*2.3+.3))**10
                color = tuple(min(255,int(v*k)) for v in base)
                d.polygon([*points[-2],*reversed(points[-1])],color)
        if not back:
            d.polygon([p(r*cos(i*tau/100),hi,r*sin(i*tau/100))
                       for i in range(100)],base)

    barrel(82,226,51,(39,76,96),True)
    for side in (-51,51):
        d.line([p(side,82),p(side,226)],mint,round(3*u))
    for radius,color in [(70,'#364e63'),(67,'#192e44'),(55,'#233f57'),
                         (51,'#0c1928'),(41,mint),(40,'#102030')]:
        disk(0,0,-24,radius,color)
    link((0,0,-12),(x,y,-12),35,'#bd7629')
    disk(0,0,-8,13,'#ffe192')
    for w,c in [(23,'#425d75'),(18,'#adc9d6'),(9,'#4c7189')]:
        link((x,y,0),(0,h,0),w,c)
    steel = (186,209,222)
    barrel(h-22,h+31,47,steel)
    for offset in (12,19,26):
        barrel(h+offset,h+offset+3,47.4,(44,63,80))
    for X,Y,Z in [(0,h,48),(x,y,8)]:
        for radius,color in [(15,'#162939'),(13,gold),(9,'#ac6725'),(6,'#243947')]:
            disk(X,Y,Z,radius,color)
    target = [(0,h+22,46),(x/2,(y+h)/2,0),(x,y,8)][index%3]
    if index < 3:
        X,Y = p(*target)
        d.line([(X,Y),(800*u,Y),(860*u,Y-60*u)],gold,round(4*u))
        d.ellipse((X-8*u,Y-8*u,X+8*u,Y+8*u),gold)
    return im


def render(output, lang='en', width=1080, seconds=10, turns=5, scene="crank"):
    if seconds < 1 or turns < 1 or turns > seconds*3:
        raise ValueError('Choose 1 to 3 turns per second or slower')
    cmd = ['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24',
           '-s',f'{width}x{width*16//9}','-r','30','-i','-','-c:v','libx264',
           '-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-movflags',
           '+faststart',output]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for i in range(seconds*30):
            t = i/(seconds*30)
            image = (frame(t,lang,width,turns) if scene == "crank" else
                     draw_drive(scene,t,lang,width,turns,font))
            proc.stdin.write(image.tobytes())
    if proc.returncode:
        raise RuntimeError('Encoding failed')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scene',choices=['crank', *LESSONS],default='crank')
    parser.add_argument('--lang',choices=TEXT,default='en')
    parser.add_argument('--output',default='crank.mp4')
    parser.add_argument('--width',type=int,choices=[360,540,720,1080],default=1080)
    parser.add_argument('--seconds',type=int,default=10)
    parser.add_argument('--turns',type=int,default=5)
    render(**vars(parser.parse_args()))
