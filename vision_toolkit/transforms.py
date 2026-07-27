"""图像变换函数集合"""

import numpy as np
from .exceptions import ImageTypeError, ImageSizeError


def flip(img: np.ndarray) -> np.ndarray:
    """水平翻转"""
    return np.fliplr(img)


def to_grayscale(img: np.ndarray) -> np.ndarray:
    """RGB → 灰度（Y = 0.299R + 0.587G + 0.114B）"""
    if img.ndim != 3:
        raise ImageTypeError(f"需要 3 通道图片，收到 ndim={img.ndim}")
    gray = (img[:, :, 0] * 0.299 +
            img[:, :, 1] * 0.587 +
            img[:, :, 2] * 0.114)
    return gray.astype(np.uint8)


def bgr_to_rgb(img: np.ndarray) -> np.ndarray:
    """BGR → RGB（反转通道顺序）"""
    return img[:, :, ::-1]


def normalize(img: np.ndarray) -> np.ndarray:
    """像素归一化到 [0, 1]，输出 float32"""
    return img.astype(np.float32) / 255.0


def add_noise(img: np.ndarray, intensity: int = 20) -> np.ndarray:
    """添加随机噪声，自动处理 uint8 溢出"""
    noise = np.random.randint(-intensity, intensity + 1, img.shape, dtype=np.int16)
    return np.clip(img.astype(np.int16) + noise, 0, 255).astype(np.uint8)
