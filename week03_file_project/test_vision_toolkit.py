"""验证 vision_toolkit 包能正常导入和使用"""

import sys
from pathlib import Path

# 把 ai_portfolio 加到搜索路径，这样 import vision_toolkit 就能找到
sys.path.insert(0, str(Path(__file__).parent.parent))

import numpy as np
from vision_toolkit import (
    timer,
    normalize,
    add_noise,
    flip,
    to_grayscale,
    PreprocessPipeline,
    find_images,
    image_generator,
    ImageSizeError,
)

# ----- 测试 1：导入验证 -----
print("1. 导入成功")
print(f"   transforms: normalize, add_noise, flip, to_grayscale")
print(f"   pipeline:   PreprocessPipeline")
print(f"   io:         find_images, image_generator")
print(f"   exceptions: ImageSizeError")

# ----- 测试 2：单函数调用 -----
print("\n2. 变换函数测试")
img = np.random.randint(0, 256, (300, 400, 3), dtype=np.uint8)
print(f"   flip:       {img.shape} → {flip(img).shape}")
print(f"   normalize:  dtype={normalize(img).dtype}, max={normalize(img).max():.3f}")
print(f"   add_noise:  {img.shape} → {add_noise(img, 30).shape}")

# ----- 测试 3：Pipeline -----
print("\n3. Pipeline 测试")
pipeline = PreprocessPipeline(normalize, add_noise)
result = pipeline.run(img, noise_intensity=25)
print(f"   {pipeline}")
print(
    f"   输入: {img.shape} dtype={img.dtype} → 输出: dtype={result.dtype} max={result.max():.3f}"
)

# ----- 测试 4：异常 -----
print("\n4. 异常测试")
try:
    raise ImageSizeError("测试异常抛出")
except ImageSizeError as e:
    print(f"   ImageSizeError 抛出成功: {e}")

print("\n✅ vision_toolkit 包验证通过")
