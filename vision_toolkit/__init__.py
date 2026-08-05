"""
vision_toolkit — 工业视觉工具包

用法:
    from vision_toolkit import Camera, PreprocessPipeline, timer
    from vision_toolkit.transforms import normalize, add_noise
    from vision_toolkit.io import find_images, safe_read_image
"""

from .exceptions import (
    ImageProcessError,
    ImageReadError,
    ImageSizeError,
    ImageTypeError,
)
from .utils import timer
from .transforms import normalize, add_noise, flip, to_grayscale, bgr_to_rgb
from .pipeline import PreprocessPipeline
from .io import find_images, safe_read_image, image_generator

__all__ = [
    "ImageProcessError",
    "ImageReadError",
    "ImageSizeError",
    "ImageTypeError",
    "timer",
    "normalize",
    "add_noise",
    "flip",
    "to_grayscale",
    "bgr_to_rgb",
    "PreprocessPipeline",
    "find_images",
    "safe_read_image",
    "image_generator",
]
__version__ = "0.1.0"
