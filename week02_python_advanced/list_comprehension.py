"""第2周 · 第3天：列表推导式"""

from pathlib import Path

# ===== 模拟场景：用 pathlib 找到所有 >100KB 的图片 =====
# 先创建一些假文件来测试
import os
import tempfile

# 如果你有真实文件夹，把下面路径改成你的
image_dir = Path(r"D:\Work\项目\电极Taping\Image\原图2025-04-01")

# 一行推导式：找出 >100KB 的图片
large_images = [
    f
    for f in image_dir.iterdir()  # image_dir.iterdir() 会返回一个迭代器，当遍历它时，会逐个产生该目录下的所有文件和子目录的路径对象（也是 Path 对象）。
    if f.suffix.lower()
    in (".jpg", ".png", ".bmp")  # Path 自带属性，自动提取文件后缀（带小数点）
    and f.stat().st_size
    > 100
    * 1024  # 100KB = 100 × 1024 字节#stat() 读取操作系统存储的文件元信息，返回一个文件状态对象#文件状态对象的属性，代表文件大小，单位：字节 (Byte)
]

print(">100KB 的图片文件：")
for f in large_images:
    print(f"  {f.name}  ({f.stat().st_size / 1024:.1f} KB)")
