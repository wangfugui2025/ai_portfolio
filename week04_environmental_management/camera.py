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


# ============ 原有业务测试代码 ============
if __name__ == "__main__":
    # 创建一个面阵相机
    cam1 = AreaScanCamera(
        brand="海康机器人",
        resolution=(2448, 2048),
        ip="192.168.1.10",
        fps=60,
    )
    print(repr(cam1))
    print(cam1)

    # 连接并拍照
    cam1.connect()
    img = cam1.capture()
    print(f"图片尺寸: {img.shape}")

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
    print(f"单行尺寸: {line.shape}")
    cam2.disconnect()

    print("\n✅ 所有测试通过！")


# ===================== pytest 测试用例（5个Camera基类测试）=====================
import pytest

def test_camera_init():
    """1. 测试相机初始化参数正常赋值"""
    cam = Camera(brand="海康", resolution=(2448, 2048), ip="192.168.1.10")
    assert cam.brand == "海康"
    assert cam.resolution == (2448, 2048)
    assert cam.ip == "192.168.1.10"
    assert cam._connected is False


def test_resolution_setter_negative_raise():
    """2. 测试非法分辨率赋值抛出ValueError"""
    cam = Camera(brand="大华", resolution=(1000, 1000))
    with pytest.raises(ValueError):
        cam.resolution = (0, 800)
    with pytest.raises(ValueError):
        cam.resolution = (1200, -100)


def test_capture_without_connect_raise():
    """3. 未连接相机调用capture抛出ConnectionError"""
    cam = Camera(brand="巴斯勒", resolution=(1920, 1080))
    with pytest.raises(ConnectionError, match="相机未连接"):
        cam.capture()


def test_capture_success_after_connect():
    """4. 连接成功后拍照，返回合法图像数组"""
    cam = Camera(brand="巴斯勒", resolution=(100, 50))
    cam.connect()
    img = cam.capture()
    assert isinstance(img, np.ndarray)
    assert img.shape == (50, 100, 3)
    assert img.dtype == np.uint8


def test_connect_disconnect_state():
    """5. connect / disconnect 正确切换连接状态"""
    cam = Camera(brand="海康", resolution=(1280, 720))
    assert cam._connected is False
    cam.connect()
    assert cam._connected is True
    cam.disconnect()
    assert cam._connected is False