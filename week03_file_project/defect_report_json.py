"""第3周 · 第3天：把缺陷检测结果写成 JSON 报告"""

import json
from pathlib import Path
from datetime import datetime
from typing import Optional


def save_report(report: dict, output_path: str) -> None:
    """
    把检测报告写入 JSON 文件。
    indent=2 让文件人类可读，ensure_ascii=False 保留中文。
    """
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)


def load_report(path: str) -> dict:
    """从 JSON 文件读回报告"""
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


# ============================================================
# 示例：一次真实的工业缺陷检测报告
# ============================================================
if __name__ == "__main__":
    report = {
        # ---- 检测元信息 ----
        "report_id": "RPT-20240722-001",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "line": "3号产线",
        "product": "锂电池极片",
        "batch": "B20240722-03",
        # ---- 检测配置 ----
        "config": {
            "algorithm": "YOLOv8 + OpenCV后处理",
            "camera": "海康机器人 2448×2048",
            "threshold": 0.65,
            "roi": {"x1": 120, "y1": 80, "x2": 2320, "y2": 1960},
        },
        # ---- 检测结果 ----
        "summary": {
            "total_images": 1500,
            "ok_count": 1483,
            "ng_count": 17,
            "pass_rate": 98.87,
        },
        # ---- 每条缺陷的详细信息 ----
        "defects": [
            {
                "id": 1,
                "image": "img_0234.jpg",
                "type": "划痕",  # 工业上常见的缺陷类型
                "severity": "minor",  # minor / major / critical
                "bbox": [845, 312, 920, 368],
                "area_pixels": 4200,
                "confidence": 0.94,
                "remark": "",
            },
            {
                "id": 2,
                "image": "img_0567.jpg",
                "type": "凹陷",
                "severity": "major",
                "bbox": [1200, 450, 1380, 610],
                "area_pixels": 28800,
                "confidence": 0.87,
                "remark": "尺寸超标，建议人工复检",
            },
            {
                "id": 3,
                "image": "img_0891.jpg",
                "type": "气泡",
                "severity": "critical",
                "bbox": [340, 890, 410, 960],
                "area_pixels": 4900,
                "confidence": 0.96,
                "remark": "气泡位于焊接区，整批打回",
            },
        ],
    }

    # ---- 写入 JSON ----
    output_file = Path("defect_report.json")
    save_report(report, str(output_file))
    print(f"报告已保存到: {output_file.absolute()}\n")

    # ---- 读回验证 ----
    loaded = load_report(str(output_file))
    s = loaded["summary"]
    print(
        f"批次 {loaded['batch']}: 共 {s['total_images']} 张, "
        f"NG {s['ng_count']} 张, 通过率 {s['pass_rate']:.2f}%"
    )
    print(f"缺陷明细共 {len(loaded['defects'])} 条：")
    for d in loaded["defects"]:
        print(
            f"  #{d['id']} {d['image']} | {d['type']} | "
            f"bbox={d['bbox']} | conf={d['confidence']:.2f}"
        )

    # ---- 清理 ----
    output_file.unlink()
    print("\n✅ JSON 读写测试完成")
