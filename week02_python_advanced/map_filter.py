"""第2周 · 第2天：map / filter / lambda"""

# ===== 数据：模拟工业相机拍摄的一批图片尺寸 =====
image_sizes = [
    (2448, 2048),
    (1920, 1080),
    (4096, 2160),
    (1280, 720),
    (8192, 1),  # 线扫
    (640, 480),
    (5120, 5120),
]

# ===== 任务 1：用 map + lambda 计算每张图片的总像素数 =====
# 结果示例：[5013504, 2073600, 8847360, 921600, 8192, 307200, 26214400]
# 你来写：
pixels = list(map(lambda x: x[0] * x[1], image_sizes))

# ===== 任务 2：用 filter + lambda 筛选出分辨率大于 200 万像素的图 =====
# 结果示例：[(2448, 2048), (4096, 2160), (5120, 5120)]
# 你来写：
large = list(filter(lambda x: x[0] * x[1] > 2000000, image_sizes))

# ===== 任务 3：用 sorted + key=lambda 按图片宽度从大到小排序 =====
# 结果示例：[(8192, 1), (5120, 5120), (4096, 2160), (2448, 2048), (1920, 1080), (1280, 720), (640, 480)]
# 你来写：
sorted_by_width = sorted(image_sizes, key=lambda x: x[0], reverse=True)

# ===== 任务 4：用 map 把所有 (宽, 高) 转成字符串 "宽×高" =====
# 结果示例：["2448×2048", "1920×1080", ...]
# 你来写：
formatted = list(map(lambda x: f"{x[0]}*{x[1]}", image_sizes))

if __name__ == "__main__":
    # 打印上面四个任务的结果
    print("任务1 像素数:", pixels)
    print("任务2 >200万:", large)
    print("任务3 按宽度:", sorted_by_width)
    print("任务4 格式化:", formatted)
