from PIL import Image
from PIL import ImageEnhance
from PIL import ImageFilter
from PIL import ImageDraw

image = Image.open("batman.png")

print("Image opened successfully!")
print("Width:", image.width)
print("Height:", image.height)
print("Format:", image.format)

pixels = image.load()
print(image.info)

#Average Colours

total_red = 0
total_green = 0
total_blue = 0
total_pixels = image.width * image.height

for y in range(image.height):
    for x in range(image.width):
        pixel = pixels[x, y]
        total_red += pixel[0]
        total_green += pixel[1]
        total_blue += pixel[2]

avg_red = total_red / total_pixels
avg_green = total_green / total_pixels
avg_blue = total_blue / total_pixels

print("Avg red:", avg_red)
print("Avg green:", avg_green)
print("Avg blue:", avg_blue)

#Brightness
brightness = round((avg_blue + avg_red + avg_green)/3, 2)
print("\nBrightness:", brightness)
if brightness > 128:
    print("Brighter zone")
else:
    print("Darker zone")

darker_pixels = 0
for i in range(image.width):
    for j in range(image.height):
        sum1 = 0
        pixel = pixels[i,j]
        sum1 = (pixel[0]+pixel[1]+pixel[2])/3
        if sum1 < 128:
            darker_pixels += 1
print("\nNo.of Darker pixels:", darker_pixels)
percentage = round((darker_pixels/total_pixels)*100,2)
print("Percentage:", percentage)

#Converting to Grayscale

Gimage = image.convert("L")
print("Original mode:", image.mode)
print("Grayscale mode:", Gimage.mode)

Bimage = Image.new("L", Gimage.size)

for i in range(Gimage.width):
    for j in range(Gimage.height):
        pixel = Gimage.getpixel((i,j))
        if pixel <= 128:
            Bimage.putpixel((i,j), 0)
        else:
            Bimage.putpixel((i,j), 255)

Bimage.save("threshold_image.png")

#Image Resizing

lanczos = image.resize((1080,1080),Image.Resampling.LANCZOS)
Bilinear = image.resize((1080,1080),Image.Resampling.BILINEAR)
Bicubic = image.resize((1080,1080),Image.Resampling.BICUBIC)
nearest = image.resize((1080,1080),Image.Resampling.NEAREST)
lanczos.save("lanczos_image.png")
Bilinear.save("bilinear_image.png")
Bicubic.save("bicubic_image.png")
nearest.save("nearest_image.png")

#Cropping

crop_image = image.crop((10,10,200,300))
crop_image.save("Crop_image.png")

#Rotation

rotate_image = image.rotate(20,expand=True)
rotate_image.save("rotate_image.png")

#Enhance

Enhance_B = ImageEnhance.Brightness(image)

Enhanced_image = Enhance_B.enhance(0.5)
Enhanced_image = ImageEnhance.Contrast(Enhanced_image).enhance(2)
Enhanced_image = ImageEnhance.Sharpness(Enhanced_image).enhance(2)
Enhanced_image = ImageEnhance.Color(Enhanced_image).enhance(2)

Enhanced_image.save("Enhanced_image.png")

# Filters

var = ImageFilter.GaussianBlur(2)
blur_1 = Enhanced_image.filter(var)
sharp_blur = blur_1.filter(ImageFilter.SHARPEN)
edge = sharp_blur.filter(ImageFilter.FIND_EDGES)
edge.save("Blurred_10.png")

#Drawing

draw_image = image.copy()
draw = ImageDraw.Draw(draw_image)
draw.line((100,20,500,20), fill = "red", width = 5)
draw.rectangle((10,10,400,300), outline = "blue", width = 5)
draw.ellipse((10,10,400,400), outline = "red", width = 5)
draw.text((10,100),"BATMAN",fill = "black")
draw_image.save("Drawn.png")
