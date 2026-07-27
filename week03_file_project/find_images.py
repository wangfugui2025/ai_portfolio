"""第3周 · 第1天：用 pathlib 遍历文件夹，找出所有图片文件"""

from pathlib import Path


def find_image_files(root_dir: str) -> list[Path]:
    """递归找出文件夹下所有 .jpg / .png / .bmp 文件"""
    exts = (".jpg", ".png", ".bmp")
    image_paths: list[Path] = []
    for ext in exts:
        image_paths.extend(Path(root_dir).rglob(f"*{ext}"))
    return image_paths


if __name__ == "__main__":
    folder = r"D:\Work\项目\电极水波纹\image\测试"
    imgs = find_image_files(folder)
    print(f"找到 {len(imgs)} 个图片文件：")
    for p in imgs:
        print(f"  {p.name}  ({p.stat().st_size / 1024:.1f} KB)")
