"""vision_toolkit 自定义异常"""


class ImageProcessError(Exception):
    """图片处理基类异常"""


class ImageReadError(ImageProcessError):
    """图片读取失败（文件损坏 / 格式不支持）"""


class ImageSizeError(ImageProcessError):
    """图片尺寸异常"""


class ImageTypeError(ImageProcessError):
    """图片类型异常"""
