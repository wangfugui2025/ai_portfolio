"""
第1周 · 第1天作业：Camera 类

要求：
1. 写一个 Camera 类，模拟工业相机
2. 属性：品牌(brand)、分辨率(resolution，如 (1920,1080))、IP地址(ip)
3. 方法：connect() 连接、capture() 拍照（返回一张模拟图片）、disconnect() 断开
4. 用 @property 保护分辨率，不允许设为负数或零
5. 写 __str__ 和 __repr__
6. 写类型注解

提示：拍照不需要真的返回图片数据，返回一个用 numpy 创建的随机数组即可。
"""

import numpy as np
from typing import Tuple, Optional
import time
import functools


# ============ 装饰器 ============
def timer(func):
    """打印函数执行时间"""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        run_time = end_time - start_time
        print(f"[timer] {func.__name__} 耗时: {run_time:.4f}s")
        return result

    return wrapper


class Camera:
    """工业相机基类"""

    def __init__(
        self,
        brand: str,
        resolution: Tuple[int, int],
        ip: str = "192.168.1.100",
    ) -> None:
        self.brand = brand
        self._resolution = resolution
        self.ip = ip
        self._connected: bool = False

    # ============ @property 保护分辨率 ============
    @property
    def resolution(self) -> Tuple[int, int]:
        return self._resolution

    @resolution.setter
    def resolution(self, value: Tuple[int, int]) -> None:
        w, h = value
        if w <= 0 or h <= 0:
            raise ValueError(f"分辨率必须为正数，收到: {value}")
        self._resolution = value

    # ============ 基本方法 ============
    def connect(self) -> bool:
        """连接相机"""
        self._connected = True
        print(f"[{self.brand}] 相机已连接 @ {self.ip}")
        return True

    @timer
    def capture(self) -> Optional[np.ndarray]:
        """拍照，返回一张模拟图片"""
        if not self._connected:
            raise ConnectionError("相机未连接，请先调用 connect()")
        w, h = self.resolution
        # 生成随机图片模拟采集
        img = np.random.randint(0, 256, (h, w, 3), dtype=np.uint8)
        print(f"[{self.brand}] 拍照成功: {w}x{h}")
        return img

    def disconnect(self) -> None:
        """断开相机连接"""
        self._connected = False
        print(f"[{self.brand}] 相机已断开")

    # ============ 魔术方法 ============
    def __str__(self) -> str:
        status = "已连接" if self._connected else "未连接"
        return f"Camera(brand={self.brand}, resolution={self.resolution}, ip={self.ip}, status={status})"

    def __repr__(self) -> str:
        return f"Camera(brand='{self.brand}', resolution={self.resolution}, ip='{self.ip}')"


# ============ 继承：面阵相机 ============
class AreaScanCamera(Camera):
    """面阵相机 —— 一次拍一整张图"""

    def __init__(
        self,
        brand: str,
        resolution: Tuple[int, int],
        ip: str = "192.168.1.100",
        fps: int = 30,
    ) -> None:
        super().__init__(brand, resolution, ip)
        self.fps = fps

    def capture(self) -> Optional[np.ndarray]:
        print(f"[{self.brand}] 面阵模式拍照 @ {self.fps}fps")
        return super().capture()

    def __str__(self) -> str:
        return super().__str__() + f", fps={self.fps}"


# ============ 继承：线扫相机 ============
class LineScanCamera(Camera):
    """线扫相机 —— 一次拍一行，用于连续物料检测"""

    def __init__(
        self,
        brand: str,
        resolution: Tuple[int, int],
        ip: str = "192.168.1.100",
        line_rate: int = 8000,
    ) -> None:
        super().__init__(brand, resolution, ip)
        self.line_rate = line_rate  # Hz

    def capture_line(self) -> np.ndarray:
        """采集一行"""
        if not self._connected:
            raise ConnectionError("相机未连接，请先调用 connect()")
        w, _ = self.resolution
        line = np.random.randint(0, 256, (1, w, 3), dtype=np.uint8)
        return line

    def __str__(self) -> str:
        return super().__str__() + f", line_rate={self.line_rate}Hz"


# ============ 测试代码 ============
if __name__ == "__main__":
    # 创建一个面阵相机
    cam1 = AreaScanCamera(
        brand="海康机器人",
        resolution=(2448, 0),
        ip="192.168.1.10",
        fps=60,
    )
    print(repr(cam1))
    print(cam1)

    # 连接并拍照
    cam1.connect()
    img = cam1.capture()
    print(f"图片尺寸: {img.shape}")  # 应为 (2048, 2448, 3)

    # 测试分辨率保护
    try:
        cam1.resolution = (2448, 0)
    except ValueError as e:
        print(f"分辨率校验生效: {e}")

    cam1.disconnect()

    # 未连接时拍照应报错
    try:
        cam1.capture()
    except ConnectionError as e:
        print(f"异常捕获生效: {e}")

    print("\n--- 线扫相机测试 ---")
    cam2 = LineScanCamera(
        brand="DALSA",
        resolution=(8192, 1),
        ip="192.168.1.20",
        line_rate=14000,
    )
    cam2.connect()
    line = cam2.capture_line()
    print(f"单行尺寸: {line.shape}")  # 应为 (1, 8192, 3)
    cam2.disconnect()

    print("\n✅ 所有测试通过！")
