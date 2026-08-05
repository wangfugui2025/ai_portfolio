"""通用工具：计时器"""

import time
import functools


def timer(func):
    """装饰器：打印函数执行时间"""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"  [timer] {func.__name__} 耗时: {end - start:.4f}s")
        return result

    return wrapper
