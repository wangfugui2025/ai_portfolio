# Python 速查表

> 持续更新。记不住的放这里，面试前翻一遍。

## 类与对象

```python
class MyClass:
    class_var = 0  # 类变量，所有实例共享

    def __init__(self, name):  # 构造函数
        self.name = name  # 实例变量

    def method(self):
        pass

    @classmethod
    def class_method(cls):  # 类方法，第一个参数是类
        pass

    @staticmethod
    def static_method():  # 静态方法，不需要 self/cls
        pass

    def __str__(self):  # print(obj) 时调用，给人看的
        return f"MyClass({self.name})"

    def __repr__(self):  # repr(obj) 时调用，给开发者看的
        return f"MyClass(name='{self.name}')"
```

## 魔术方法速查

| 方法 | 触发 |
|------|------|
| `__str__` | `print(obj)` |
| `__repr__` | `repr(obj)` |
| `__len__` | `len(obj)` |
| `__getitem__` | `obj[key]` |
| `__setitem__` | `obj[key] = val` |
| `__iter__` | `for x in obj` |
| `__call__` | `obj()` |
| `__enter__/__exit__` | `with obj:` |

## 推导式

```python
# 列表
[x*2 for x in range(10) if x % 2 == 0]

# 字典
{k: v for k, v in zip(keys, values)}

# 集合
{x for x in lst if x > 0}

# 生成器（省内存）
(x*2 for x in range(1000000))
```

## 装饰器模板

```python
import functools
import time

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print(f"{func.__name__} 耗时: {time.time()-start:.3f}s")
        return result
    return wrapper
```

## 常见错误

- 可变默认参数：`def f(lst=[])` ❌ → `def f(lst=None)` ✅
- `self` 忘记写
- `__init__` 写成 `__init_` 或 `_init__`
- 缩进混用 tab 和空格
