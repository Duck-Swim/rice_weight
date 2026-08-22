from PIL import Image

img = Image.open("rice1.jpg")
print(f"原图尺寸: {img.size}")  # (宽度, 高度)

# 2. 裁剪：crop((left, top, right, bottom))
cropped = img.crop((500, 1690, 2500, 3490))
cropped.save("rice1cropped.jpg")

# 3. 显示看看效果
cropped.show()