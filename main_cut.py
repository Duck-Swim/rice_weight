import os
from PIL import Image

LEFT, TOP, RIGHT, BOTTOM = 500, 1690, 2500, 3490

# 输入文件夹和输出文件夹
input_dir = "raw_rice"  # 原始图片所在文件夹
output_dir = "cropped_rice"  # 裁剪后保存的文件夹

# 创建输出文件夹（如果不存在的话）
os.makedirs(output_dir, exist_ok=True)

# 批量处理
for filename in os.listdir(input_dir):
    if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
        # 打开图片
        img_path = os.path.join(input_dir, filename)
        img = Image.open(img_path)

        # 裁剪
        cropped = img.crop((LEFT, TOP, RIGHT, BOTTOM))

        # 保存（保留原文件名）
        out_path = os.path.join(output_dir, filename)
        cropped.save(out_path)
        print(f"已处理: {filename}")