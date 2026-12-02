# pairwise-text-count-truncate

## 领域

应用开发

## 主题

字数统计与边界截断

## 说明

计数按字素簇、截断按码点边界、草稿按规整后保存。

## 目录

- `mobile/__init__.py`
- `mobile/textcount.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_textcount.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
