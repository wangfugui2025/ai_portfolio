"""读取大日志文件，提取含“NG”的行"""

from pathlib import Path


def extract_ng_lines(log_path: str, output_path: str = "") -> list[str]:
    """
    逐行读取日志文件，找出所有含"NG"的行。
    不一次性加载到内存。
    """
    ng_lines = []
    with open(log_path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            if "NG" in line:
                ng_lines.append(line.strip())
    return ng_lines


if __name__ == "__main__":
    # 选一个模拟日志文件测试
    log_file = Path("test_log.txt")
    log_file.write_text(
        "2024-01-01 10:00:01 OK 检测通过\n"
        "2024-01-01 10:00:02 NG 极片划痕\n"
        "2024-01-01 10:00:03 OK 检测通过\n"
        "2024-01-01 10:00:04 NG 极片凹陷\n"
        "2024-01-01 10:00:05 OK 检测通过\n",
        encoding="utf-8",
    )

    results = extract_ng_lines(str(log_file))
    print(f"找到{len(results)}条NG记录：")
    for line in results:
        print(f"    {line}")

    log_file.unlink()
    print("\n✅ 测试完成")
