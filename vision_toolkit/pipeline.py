"""预处理管线"""

from pathlib import Path
from typing import Callable, List, Optional
import numpy as np
from .utils import timer
from .io import safe_read_image
from .exceptions import ImageProcessError


class PreprocessPipeline:
    """
    图像预处理管线。按顺序应用变换函数。

    用法:
        pipeline = PreprocessPipeline(normalize, add_noise)
        result = pipeline.run(img, noise_intensity=40)
    """

    def __init__(self, *steps: Callable):
        self.steps: List[Callable] = list(steps)

    def add_step(self, func: Callable) -> None:
        """追加一个变换步骤"""
        self.steps.append(func)

    @timer
    def run(self, img: np.ndarray, **params) -> np.ndarray:
        """对单张图片执行全部变换"""
        for step in self.steps:
            if step.__name__ == "add_noise" and "noise_intensity" in params:
                img = step(img, intensity=params["noise_intensity"])
            else:
                img = step(img)
        return img

    def batch(self, folder: str, **params) -> dict:
        """
        批量处理文件夹。
        返回 {"ok": [...], "skipped": [...], "errors": [...]}
        """
        folder_path = Path(folder)
        results = {"ok": [], "skipped": [], "errors": []}

        for f in folder_path.iterdir():
            if f.suffix.lower() not in (".jpg", ".png", ".bmp"):
                continue
            try:
                img = safe_read_image(str(f))
                if img is None:
                    results["skipped"].append(f.name)
                    continue
                processed = self.run(img, **params)
                results["ok"].append(f.name)
            except ImageProcessError as e:
                results["errors"].append({"file": f.name, "error": str(e)})
        return results

    def __str__(self) -> str:
        return " → ".join(s.__name__ for s in self.steps)

    def __repr__(self) -> str:
        return f"PreprocessPipeline({', '.join(s.__name__ for s in self.steps)})"
