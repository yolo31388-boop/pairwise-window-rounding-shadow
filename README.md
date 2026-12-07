# pairwise-window-rounding-shadow

## 领域

应用开发

## 主题

窗口圆角与阴影渲染

## 说明

绘制按像素、裁切按边距、圆角按超采样。

## 目录

- `desktop/__init__.py`
- `desktop/winround.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_winround.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
