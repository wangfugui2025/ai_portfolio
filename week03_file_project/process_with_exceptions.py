"""第3周 · 第4天：给图片处理流程加完整的异常处理"""

import json
import traceback
from pathlib import Path
from datetime import datetime
from typing import Optional
import numpy as np


# ============================================================
# 1. 自定义异常（每种错误都有名字，出问题一眼就知道是哪类）
# ============================================================
class ImageProcessError(Exception):
    """图片处理基类异常"""


class ImageReadError(ImageProcessError):
    """图片读取失败（文件损坏 / 格式不支持 / 不存在）"""


class ImageSizeError(ImageProcessError):
    """图片尺寸异常（太小 / 分辨率不对）"""


class ImageTypeError(ImageProcessError):
    """图片类型异常（不是 numpy 数组 / dtype 不对）"""


# ============================================================
# 2. 带完整异常处理的图片读取
# ============================================================
def safe_read_image(path: str) -> Optional[np.ndarray]:
    """
    安全读取图片，所有可能的异常都有对应的处理。

    异常层级：
      FileNotFoundError → 文件不存在        → 返回 None
      PermissionError   → 没权限            → 返回 None
      OSError           → 文件损坏/IO错误    → 返回 None
      Exception         → 未知错误          → 返回 None
    """
    file_path = Path(path)

    # ----- try 块：只放可能出错的代码 -----
    try:
        if not file_path.exists():
            raise FileNotFoundError(f"文件不存在: {path}")

        if not file_path.is_file():
            raise IsADirectoryError(f"路径是文件夹不是文件: {path}")

        # 用 numpy 模拟读图（真实场景换成 cv2.imread）
        img = np.random.randint(0, 256, (200, 200, 3), dtype=np.uint8)

        # 验证读取结果
        if img is None:
            raise ImageReadError(f"图片解析失败（可能文件损坏）: {path}")

    # ----- except 块：从具体到笼统 -----
    except FileNotFoundError as e:
        print(f"[跳过] {e}")
        return None

    except PermissionError:
        print(f"[跳过] 无权限读取: {path}")
        return None

    except ImageReadError as e:
        print(f"[跳过] {e}")
        return None

    except Exception as e:
        # 未知错误：打印完整堆栈，方便排查
        print(f"[异常] 未知错误 @ {path}: {e}")
        traceback.print_exc()
        return None

    # ----- else 块：try 没抛异常才执行 -----
    else:
        print(f"[OK] 读取成功: {file_path.name}")

    # ----- finally 块：不管成不成都执行 -----
    finally:
        pass  # 这里可以放清理逻辑，比如关闭文件句柄

    return img


# ============================================================
# 3. 带验证的图片预处理
# ============================================================
def validate_image(img: np.ndarray, min_size: int = 10) -> None:
    """
    验证图片是否合法。不合法直接 raise。
    调用方负责 try/except。
    """
    # 检查类型
    if not isinstance(img, np.ndarray):
        raise ImageTypeError(f"不是 numpy 数组，收到: {type(img)}")

    # 检查维度（必须是 2 维灰度 或 3 维彩色）
    if img.ndim not in (2, 3):
        raise ImageSizeError(f"图片维度错误，需要 2 或 3，收到: {img.ndim}")

    # 检查最小尺寸
    h, w = img.shape[:2]
    if h < min_size or w < min_size:
        raise ImageSizeError(f"图片太小: {w}x{h}（最小 {min_size}x{min_size}）")

    # 灰度图 dtype 通常是 uint8，float 图要特殊处理
    if img.dtype not in (np.uint8, np.float32, np.float64):
        raise ImageTypeError(f"不支持的 dtype: {img.dtype}")


def safe_preprocess(img: np.ndarray) -> Optional[np.ndarray]:
    """带完整异常保护的预处理流程"""
    try:
        # 步骤1：验证
        validate_image(img)

        # 步骤2：转灰度（会触发异常的分支）
        if img.ndim == 3:
            gray = (
                img[:, :, 0] * 0.299 + img[:, :, 1] * 0.587 + img[:, :, 2] * 0.114
            ).astype(np.uint8)
        else:
            gray = img

        # 步骤3：中值滤波去噪（模拟）
        result = gray

    except ImageSizeError as e:
        print(f"[预处理-跳过] 尺寸异常: {e}")
        return None

    except ImageTypeError as e:
        print(f"[预处理-跳过] 类型异常: {e}")
        return None

    except Exception as e:
        print(f"[预处理-异常] {e}")
        traceback.print_exc()
        return None

    else:
        # try 全部通过
        return result


# ============================================================
# 4. 批量处理 + 异常汇总
# ============================================================
def batch_process(folder: str, output_report: str = "batch_report.json") -> dict:
    """
    批量处理图片，不因单张失败而整体崩溃。
    最后输出汇总报告。
    """
    folder_path = Path(folder)
    results = {"ok": [], "skipped": [], "errors": []}

    if not folder_path.exists():
        raise FileNotFoundError(f"文件夹不存在: {folder}")

    for f in folder_path.iterdir():
        if f.suffix.lower() not in (".jpg", ".png", ".bmp"):
            continue

        try:
            img = safe_read_image(str(f))
            if img is None:
                results["skipped"].append(f.name)
                continue

            processed = safe_preprocess(img)
            if processed is None:
                results["errors"].append(
                    {
                        "file": f.name,
                        "error": "预处理失败",
                    }
                )
                continue

            results["ok"].append(f.name)

        except Exception as e:
            # 最后的兜底：任何没预料到的错误
            results["errors"].append(
                {
                    "file": f.name,
                    "error": str(e),
                }
            )
            traceback.print_exc()

    # 写报告
    report = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "folder": str(folder_path.absolute()),
        "total": len(results["ok"]) + len(results["skipped"]) + len(results["errors"]),
        "ok_count": len(results["ok"]),
        "skipped_count": len(results["skipped"]),
        "error_count": len(results["errors"]),
        "errors": results["errors"],
    }
    with open(output_report, "w", encoding="utf-8") as fp:
        json.dump(report, fp, indent=2, ensure_ascii=False)

    print(
        f"\n批次完成: OK={report['ok_count']} "
        f"跳过={report['skipped_count']} 错误={report['error_count']}"
    )
    print(f"报告: {output_report}")
    return report


# ============================================================
# 5. 测试
# ============================================================
if __name__ == "__main__":
    # 造一个模拟文件夹
    test_dir = Path("test_batch")
    test_dir.mkdir(exist_ok=True)
    for i in range(5):
        img = np.random.randint(0, 256, (200, 300, 3), dtype=np.uint8)
        np.save(str(test_dir / f"img_{i:03d}.npy"), img)
    # 造一个空文件模拟损坏
    (test_dir / "broken.jpg").touch()

    print("=" * 50)
    print("批量处理开始")
    print("=" * 50)

    batch_process(str(test_dir), "batch_report.json")

    # 清理
    import shutil

    (test_dir / "broken.jpg").unlink()
    for f in test_dir.iterdir():
        f.unlink()
    test_dir.rmdir()
    Path("batch_report.json").unlink()
    print("\n✅ 异常处理测试完成")
