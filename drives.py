"""Front-view schematics. Dimensions are in design pixels at 1080p."""
from math import sin, cos, pi, tau
from PIL import Image, ImageDraw

LESSONS = {
    'gears': (
        ('SPUR GEARS', 'The small gear drives the large one.', 'They turn in opposite directions.', 'Twice the teeth, half the speed.', 'What if we add a third gear?'),
        ('स्पर गियर', 'छोटा गियर बड़े गियर को घुमाता है।', 'दोनों उलटी दिशाओं में घूमते हैं।', 'दोगुने दाँत, आधी रफ़्तार।', 'तीसरा गियर लगाने से क्या होगा?')),
    'rack': (
        ('RACK & PINION', 'Watch the yellow tooth.', 'The rack slides in a straight line.', 'Reverse the gear to reverse the rack.', 'What changes with a larger pinion?'),
        ('रैक और पिनियन', 'पीले दाँत को देखिए।', 'रैक सीधी रेखा में चलता है।', 'गियर उलटा घुमाएँ तो रैक भी दिशा बदलेगा।', 'बड़े पिनियन से क्या बदलेगा?')),
    'yoke': (
        ('SCOTCH YOKE', 'The pin travels in a circle.', 'It slides sideways inside the slot.', 'The yoke follows the pin up and down.', 'Where does the yoke move fastest?'),
        ('स्कॉच योक', 'पिन गोल घूमता है।', 'पिन खाँचे में दाएँ-बाएँ खिसकता है।', 'योक पिन के साथ ऊपर और नीचे चलता है।', 'योक सबसे तेज़ कहाँ चलता है?'))
}


def motion(scene, angle):
    if scene == 'gears':
        return angle, -angle/2
    if scene == 'rack':
        turn = .84*sin(angle)
        return turn, -180*turn
    if scene == 'yoke':
        return 190*cos(angle), 190*sin(angle)
    raise ValueError(scene)


def draw_drive(scene, t, lang, width, cycles, font):
    scale = width/1080
    bg, rim, hub = '#081522', '#304c65', '#132f43'
    gold, mint, steel = '#ffcb46', '#54e2d0', '#bdd8e9'
    img = Image.new('RGB', (width,width*16//9), bg)
    d = ImageDraw.Draw(img)

    def pt(x,y):
        return round(x*scale), round(y*scale)

    def disc(x,y,r,c):
        d.ellipse([pt(x-r,y-r),pt(x+r,y+r)],c)

    def box(left,top,right,bottom,r,c):
        d.rounded_rectangle([pt(left,top),pt(right,bottom)],round(r*scale),c)

    def label(y,s,size,c,language='en'):
        f = font(round(size*scale),language)
        while d.textlength(s,font=f) > .82*width:
            size -= 1
            f = font(round(size*scale),language)
        d.text(pt(520,y),s,c,font=f,anchor='mm')

    def gear(x,y,n,a,color):
        r = n*6
        pitch = tau/n
        for depth,shade in [(14,rim),(0,color)]:
            for i in range(n):
                points = []
                for offset,rad in [(-.33,r-16),(-.16,r+11),(.16,r+11),(.33,r-16)]:
                    b = a+(i+offset)*pitch
                    points.append(pt(x+rad*cos(b),y+depth+rad*sin(b)))
                d.polygon(points,gold if depth==0 and i==0 else shade)
            disc(x,y+depth,r-13,shade)
        disc(x,y,r-24,hub)
        disc(x,y,r-34,color)
        for i in range(6):
            b = a+i*tau/6
            disc(x+.56*r*cos(b),y+.56*r*sin(b),.17*r,bg)
        for radius,c in [(36,rim),(29,bg),(15,steel)]:
            disc(x,y,radius,c)
        disc(x+.76*r*cos(a),y+.76*r*sin(a),10,gold)

    for x in range(0,1080,60):
        for y in range(0,1920,60):
            disc(x,y,2,rim)
    copy = LESSONS[scene][int(lang=='hi')]
    label(174,'CRANK STUDIO    /    0'+str(list(LESSONS).index(scene)+2),30,mint)
    label(293,copy[0],75,gold,lang)
    a = tau*cycles*t
    first,second = motion(scene,a)
    if scene == 'gears':
        gear(520,672,24,pi/2+first,mint)
        gear(520,1104,48,-pi/2+pi/48+second,steel)
        metric = '24 T     /     48 T      •      2 : 1'
    elif scene == 'rack':
        box(84,1088,956,1228,28,rim)
        box(90,1098,950,1218,24,bg)
        for i in range(-16,17):
            x = 520+second+12*pi*(i+.5)
            d.polygon([pt(x+dx*12*pi,y) for dx,y in
                       [(-.33,1100),(-.16,1069),(.16,1069),(.33,1100)]],steel)
        box(-1,1095,1081,1194,0,steel)
        box(-1,1114,1081,1176,0,hub)
        box(508+second,1102,532+second,1187,6,gold)
        gear(520,900,30,pi/2+first,mint)
        metric = f'{first*180/pi:+.1f}°     /     {second/4:+.1f} mm'
    else:
        for radius,c in [(252,rim),(243,hub),(205,bg),(200,rim),(180,hub)]:
            disc(520,946,radius,c)
        for y in (946-190,946+190):
            d.line([pt(172,y),pt(868,y)],mint,max(1,round(scale*3)))
        for guide in (199,841):
            box(guide-14,616,guide+14,1276,10,rim)
            box(guide-5,623,guide+5,1269,5,steel)
        x,y = 520+first,946+second
        for guide in (199,841):
            box(guide-26,y-53,guide+26,y+53,9,steel)
        d.line([pt(520,946),pt(x,y)],mint,round(scale*48))
        disc(520,946,30,steel)
        box(216,y-68,824,y+68,55,steel)
        box(249,y-37,791,y+37,35,bg)
        disc(x,y,36,gold)
        disc(x,y,18,hub)
        metric = f'Y    {second/5:+.1f} mm      /      ±38 mm'
    label(1498,copy[min(4,int(t*4)+1)],51,'#eff6ff',lang)
    label(1610,metric,36,mint)
    box(140,1680,140+760*t,1687,2,gold)
    return img
