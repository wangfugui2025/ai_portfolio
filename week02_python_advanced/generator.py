"""第2周 · 第4天：生成器 yield"""

from pathlib import Path
import numpy as np
import cv2


def image_generator(folder_path: str, extensions=(".jpg", ".png", ".bmp")):
    """
    批量读取图片的生成器。
    每次 yield 一张图片，不在内存里存两张。

    参数：
        folder_path: 图片文件夹路径
        extensions:  要读取的图片格式

    使用方式：
        for img, name in image_generator("./data"):
            process(img)
    """
    # 你来写
    # 用 pathlib 遍历文件夹
    folder = Path(folder_path)
    for file_path in folder.iterdir():
        if file_path.suffix.lower() in extensions:
            img = cv2.imread(str(file_path))  # 读图
            yield img, file_path.name         # 暂停，返回 (图片, 文件名)



# ============ 测试 ============
if __name__ == "__main__":
    # 如果没图片文件夹，先造一个模拟的
    fake_folder = Path("test_images")
    fake_folder.mkdir(exist_ok=True)
    for i in range(5):
        img = np.random.randint(0, 256, (100, 100, 3), dtype=np.uint8)
        cv2.imwrite(str(fake_folder / f"img_{i:03d}.png"), img)
        print(f"  创建模拟图片 {i}")

    print("\n用生成器逐张读取：")
    for img, name in image_generator("test_images"):
        print(f"  读到: {name}, shape={img.shape}")
        # 验证：img 是有效的 numpy 数组

    # 清理
    import shutil
    shutil.rmtree("test_images")
    print("\n✅ 测试完成")
