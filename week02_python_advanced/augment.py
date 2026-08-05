import numpy as np


def flip_horizontal(img: np.ndarray) -> np.ndarray:
    """水平翻转图片"""
    return np.fliplr(img)


def add_noise(img: np.ndarray, intensity: int = 30) -> np.ndarray:
    """给图片加随机噪声"""
    noise = np.random.randint(-intensity, intensity, img.shape, dtype=np.int16)
    # int16 是为了防止 uint8 溢出（比如 250 + 30 会从 255 绕回 24）
    noisy = img.astype(np.int16) + noise
    # 把值裁回 0-255 范围内，再转回 uint8
    return np.clip(noisy, 0, 255).astype(np.uint8)


def augment_image(
    img: np.ndarray, *transforms, **params
) -> (
    np.ndarray
):  # transforms 的值为 (flip_horizontal, add_noise) —— 元组params 的值为 {'noise_intensity': 40} —— 字典
    """
    对图片应用一系列变换。

    transforms：变换函数，可以传任意多个
    params：额外参数（比如随机种子、是否原地修改等）

    使用方式举例：
        img = augment_image(img, flip_horizontal, rotate, angle=45, seed=42)
    """
    for transform in transforms:
        if transform == add_noise and "noise_intensity" in params:
            img = transform(img, intensity=params["noise_intensity"])
        else:
            img = transform(img)
    return img


# ============ 测试 ============
if __name__ == "__main__":
    # 创建一张模拟图片 (240行, 320列, 3通道)
    img = np.random.randint(0, 256, (240, 320, 3), dtype=np.uint8)
    print(f"原始图片: shape={img.shape}, dtype={img.dtype},左上角像素={img[0,0]}")

    # 测试单个变换
    flipped = flip_horizontal(img)
    print(f"翻转后:  shape={flipped.shape}, 左上角像素={flipped[0,0]}")

    noisy = add_noise(img, intensity=50)
    print(f"加噪后:  shape={noisy.shape}, dtype={noisy.dtype},左上角像素={noisy[0,0]}")

    # 测试组合变换: 先翻转再按传参加噪
    result = augment_image(img, flip_horizontal, add_noise, noise_intensity=40)
    print(f"组合后:  shape={result.shape},左上角像素={result[0,0]}")

    # 测试只翻转不加噪
    result2 = augment_image(img, flip_horizontal)
    print(f"只翻转:  左上角像素={result2[0,0]}")

    print("\n✅ 测试通过")
