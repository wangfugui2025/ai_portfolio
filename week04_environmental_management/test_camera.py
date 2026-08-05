# test_camera.py
from week01_python_oop.camera import Camera, AreaScanCamera, LineScanCamera
import pytest
import numpy as np

# 1. 测试相机初始化参数正常赋值
def test_camera_init():
    cam = Camera(brand="海康", resolution=(2448, 2048), ip="192.168.1.10")
    assert cam.brand == "海康"
    assert cam.resolution == (2448, 2048)
    assert cam.ip == "192.168.1.10"
    # 默认未连接
    assert cam._connected is False

# 2. 测试 resolution setter 非法分辨率抛出 ValueError
def test_resolution_setter_negative_raise():
    cam = Camera(brand="大华", resolution=(1000, 1000))
    # 宽度为0
    with pytest.raises(ValueError):
        cam.resolution = (0, 800)
    # 高度负数
    with pytest.raises(ValueError):
        cam.resolution = (1200, -100)

# 3. 测试未连接状态直接调用capture抛出ConnectionError
def test_capture_without_connect_raise():
    cam = Camera(brand="巴斯勒", resolution=(1920, 1080))
    with pytest.raises(ConnectionError, match="相机未连接"):
        cam.capture()

# 4. 测试正常连接后拍照，返回合法numpy图片数组
def test_capture_success_after_connect():
    cam = Camera(brand="巴斯勒", resolution=(100, 50))
    cam.connect()
    img = cam.capture()
    # 校验返回图片维度 (h,w,3) uint8
    assert isinstance(img, np.ndarray)
    assert img.shape == (50, 100, 3)
    assert img.dtype == np.uint8

# 5. 测试 connect / disconnect 正确修改连接状态
def test_connect_disconnect_state():
    cam = Camera(brand="海康", resolution=(1280, 720))
    assert cam._connected is False

    cam.connect()
    assert cam._connected is True

    cam.disconnect()
    assert cam._connected is False

def test_areascan_camera_inherit():
    cam = AreaScanCamera("海康", (2048,1536), fps=30)
    assert cam.fps == 30