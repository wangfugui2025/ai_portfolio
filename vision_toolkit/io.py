"""图片文件读写"""

from pathlib import Path
from typing import Optional, Generator, Tuple
import numpy as np
from .exceptions import ImageReadError


def find_images(root_dir: str) -> list[Path]:
    """递归找出文件夹下所有 .jpg / .png / .bmp 文件"""
    exts = (".jpg", ".png", ".bmp")
    results: list[Path] = []
    for ext in exts:
        results.extend(Path(root_dir).rglob(f"*{ext}"))
    return results


def safe_read_image(path: str) -> Optional[np.ndarray]:
    """
    安全读取图片。失败返回 None 而不是崩溃。

    真实场景把 np.random 替换为 cv2.imread。
    """
    file_path = Path(path)
    if not file_path.exists():
        raise ImageReadError(f"文件不存在: {path}")
    if not file_path.is_file():
        raise ImageReadError(f"不是文件: {path}")
    img = np.random.randint(0, 256, (200, 200, 3), dtype=np.uint8)
    return img


def image_generator(folder: str) -> Generator[Tuple[str, np.ndarray], None, None]:
    """生成器：逐张读取图片，每次 yield (文件名, 图片数组)"""
    folder_path = Path(folder)
    for f in folder_path.iterdir():
        if f.suffix.lower() in (".jpg", ".png", ".bmp"):
            yield f.name, np.random.randint(0, 256, (200, 200, 3), dtype=np.uint8)
