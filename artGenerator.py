from PIL import Image, ImageDraw
import random


def color(i, j):
    r = int(i*scale/im.width*256)
    g = int((((im.width+im.height)/2-(i*scale+j*scale))/(im.width+im.height))*256)
    b = int(j*scale/im.height*256)
    return random.randint(r-delta, r+delta), random.randint(g-delta, g+delta), random.randint(b-delta, b+delta)

def color2(i, j):
    r = int((((im.width+im.height)/2-(i*scale+j*scale))/(im.width+im.height))*256)
    g = int(j*scale/im.height*256)
    b = int(i*scale/im.width*256)
    return random.randint(r-delta, r+delta), random.randint(g-delta, g+delta), random.randint(b-delta, b+delta)

scale = 40
delta = 15

im = Image.new("RGB", (1920, 1080), "#000000")
draw = ImageDraw.Draw(im)


for i in range(int(im.width / scale)):
    for j in range(int(im.height / scale)+2):
        x = (i) * scale
        y = (j-1) * scale
        # draw.rectangle((x, y, x + scale, y + scale), fill=color())
        draw.polygon(((x * 2, y), (x * 2 + scale, y + scale / 2), (x * 2, y + scale)), fill=color(i, j))
        draw.polygon(((x * 2 + scale, y + scale / 2), (x * 2 + scale * 2, y + scale), (x * 2 + scale, y + scale * 3 / 2)), fill=color(i,j))
        draw.polygon(((x * 2 + scale, y + scale / 2), (x * 2, y + scale), (x * 2 + scale, y + scale * 3 / 2)), fill=color(i,j))
        draw.polygon(((x * 2 + scale * 2, y + scale), (x * 2 + scale, y + scale * 3 / 2), (x * 2 + scale * 2, y + scale * 2)), fill=color(i,j))

# im.show()
im.save("image.png")
