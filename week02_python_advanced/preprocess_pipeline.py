"""
第2周 · 周六综合练习：图像预处理 pipeline

综合运用本周学的 5 个知识点：
  - *args / **kwargs
  - map / filter / lambda
  - 列表推导式
  - 生成器 yield
  - 装饰器 @timer
"""

import time
import functools
from pathlib import Path
from typing import Callable, List, Tuple, Generator, Optional
import numpy as np


# ============================================================
# 1. 装饰器 @timer（第5天）
# ============================================================
def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"  [timer] {func.__name__} 耗时: {end - start:.4f}s")
        return result
    return wrapper


# ============================================================
# 2. 变换函数（每个函数只做一件事）
# ============================================================
def resize(img: np.ndarray, size: Tuple[int, int]) -> np.ndarray:
    """缩放到指定尺寸（用 numpy 切片模拟，上课会换成 cv2.resize）"""
    h, w = img.shape[:2]
    target_w, target_h = size
    # 简单粗暴：取左上角裁剪 + 零填充
    result = np.zeros((target_h, target_w, 3), dtype=np.uint8)
    copy_h = min(h, target_h)
    copy_w = min(w, target_w)
    result[:copy_h, :copy_w] = img[:copy_h, :copy_w]
    return result


def normalize(img: np.ndarray) -> np.ndarray:
    """像素归一化到 [0, 1]"""
    return img.astype(np.float32) / 255.0


def denormalize(img: np.ndarray) -> np.ndarray:
    """归一化转回 uint8 [0, 255]"""
    if img.dtype != np.uint8:
        return np.clip(img * 255.0, 0, 255).astype(np.uint8)#原始像素值=归一化值×255
    return img


def to_grayscale(img: np.ndarray) -> np.ndarray:
    """转灰度图"""
    # Y = 0.299R + 0.587G + 0.114B
    gray = (img[:, :, 0] * 0.299 +
            img[:, :, 1] * 0.587 +
            img[:, :, 2] * 0.114)
    return gray.astype(np.uint8)


def bgr_to_rgb(img: np.ndarray) -> np.ndarray:
    """OpenCV 读的是 BGR → 转 RGB"""
    return img[:, :, ::-1]


def add_noise(img: np.ndarray, intensity: int = 20) -> np.ndarray:
    """加随机噪声"""
    noise = np.random.randint(-intensity, intensity + 1, img.shape, dtype=np.int16)
    noisy = img.astype(np.int16) + noise
    return np.clip(noisy, 0, 255).astype(np.uint8)


# ============================================================
# 3. 核心：Pipeline（用 *args 接收任意数量变换）
# ============================================================
class PreprocessPipeline:
    """
    图像预处理管线。
    可以链式添加变换步骤，对图片文件夹批量处理。
    """

    def __init__(self, *steps: Callable):
        """
        *steps: 任意数量的变换函数，按传入顺序执行
        """
        self.steps: List[Callable] = list(steps)

    def add_step(self, func: Callable) -> None:
        """添加一个变换步骤"""
        self.steps.append(func)

    @timer
    def run(self, img: np.ndarray, **params) -> np.ndarray:
        """
        对单张图片执行全部变换。

        **params: 额外参数
          比如 noise_intensity=30 会传给 add_noise
        """
        for step in self.steps:
            # 如果步骤是 add_noise 且传了 noise_intensity
            if step == add_noise and 'noise_intensity' in params:
                img = step(img, intensity=params['noise_intensity'])
            else:
                img = step(img)
        return img

    @timer
    def batch(self, folder: str, extensions=(".jpg", ".png", ".bmp"), **params) \
            -> List[Tuple[str, np.ndarray]]:
        """
        批量处理整个文件夹的图片。
        返回 [(文件名, 处理后图片), ...]
        """
        folder_path = Path(folder)
        results = []
        for f in folder_path.iterdir():
            if f.suffix.lower() in extensions:
                img = np.random.randint(0, 256, (100, 100, 3), dtype=np.uint8)
                processed = self.run(img, **params)
                results.append((f.name, processed))
        return results

    def __str__(self) -> str:
        steps_str = " → ".join(s.__name__ for s in self.steps)
        return f"Pipeline({steps_str})"

    def __repr__(self) -> str:
        return self.__str__()


# ============================================================
# 4. 生成器：逐张读取图片（第4天）
# ============================================================
def image_generator(folder: str, extensions=(".jpg", ".png", ".bmp")) \
        -> Generator[Tuple[str, np.ndarray], None, None]:
    """
    生成器：每次 yield 一张图片，不占内存。
    """
    folder_path = Path(folder)
    for f in folder_path.iterdir():
        if f.suffix.lower() in extensions:
            img = np.random.randint(0, 256, (100, 100, 3), dtype=np.uint8)
            yield f.name, img


# ============================================================
# 5. 测试
# ============================================================
if __name__ == "__main__":
    # 创建模拟数据
    test_folder = Path("test_images")
    test_folder.mkdir(exist_ok=True)
    for i in range(5):
        img = np.random.randint(0, 256, (200, 300, 3), dtype=np.uint8)
        np.save(str(test_folder / f"img_{i:03d}.npy"), img)
    print(f"创建了 {len(list(test_folder.iterdir()))} 个模拟图片文件\n")

    # ----- 用 *args 构建 pipeline -----
    pipeline = PreprocessPipeline(
        normalize,    # 步骤1：归一化
        add_noise,    # 步骤2：加噪（参数通过 **kwargs 传入）
    )
    print(f"Pipeline: {pipeline}\n")

    # ----- 处理单张 -----
    img = np.random.randint(0, 256, (200, 300, 3), dtype=np.uint8)
    print("处理单张图片：")
    result = pipeline.run(img, noise_intensity=40)
    print(f"  输入: {img.shape}, dtype={img.dtype}")
    print(f"  输出: {result.shape}, dtype={result.dtype}, max={result.max():.4f}\n")

    # ----- 用生成器逐张读取 + pipeline 处理 -----
    print("生成器 + 管线批量处理：")
    for name, img in image_generator(str(test_folder)):
        processed = pipeline.run(img, noise_intensity=25)
        print(f"  {name}: {img.shape} → {processed.shape} (dtype={str(processed.dtype)[:6]})")

    # ----- 清理 -----
    import shutil
    shutil.rmtree(test_folder)
    print("\n✅ Pipeline 测试完成")
