# 02-交互式Python

## IPython

### 安装与启动
```bash
pip install ipython
ipython
```

### 基础使用
```python
# 自动补全
# 输入变量名后按Tab键

# 查看文档
?print        # 查看print函数文档
??print       # 查看print函数源码

# 运行shell命令
!ls -la       # 执行shell命令
!grep "pattern" file.txt

# 魔法命令
%ls           # 列出目录(类似ls命令)
%who          # 列出当前变量
%timeit x = 1 # 测量代码执行时间
%run script.py # 运行Python脚本
%edit         # 打开编辑器编辑代码
```

### 高级功能
```python
# 历史命令
%hist         # 显示命令历史
%hist -n      # 带行号显示
%hist -g pattern # 搜索历史命令

# 保存和加载
%save foo 1-5     # 保存命令1-5到foo.py
%save foo 1- ~10  # 保存命令1到倒数第10条
%load foo.py      # 加载并执行脚本

# 交互式调试
%debug            # 进入调试模式
%pdb on           # 异常时自动进入调试
%pastebin         # 上传代码到pastebin

# 魔法命令参数
%timeit -n 1000 -r 5 my_function()  # 指定循环次数和重复次数
%run -d script.py                   # 调试模式运行
```

### 配置
创建 `~/.ipython/profile_default/ipython_config.py`:

```python
c = get_config()

# 历史设置
c.HistoryAccessor.enabled = True
c.HistoryAccessor.hist_file = '~/.ipython/profile_default/history.sqlite'

# 自动补全
c.Completer.use_jedi = True

# 魔法命令
c.InteractiveShellApp.exec_lines = [
    '%matplotlib inline',
    'import numpy as np',
    'import pandas as pd'
]

# 颜色方案
c.TerminalInteractiveShell.colors = 'Linux'
```

## ptpython

### 安装与启动
```bash
pip install ptpython
ptpython
```

### 特性
```python
# 语法高亮
# 输入时自动语法高亮显示

# 智能补全
# 按Tab显示补全建议

# 括号匹配
# 自动配对括号,显示匹配

# 状态栏
# 显示当前行号,输入模式

# 多行编辑
# 支持多行代码输入和编辑

# 历史搜索
# Ctrl+R搜索历史命令
```

### 配置
创建 `~/.ptpython/config.py`:

```python
def configure(repl):
    # 配置颜色方案
    repl.ptpython.app.vi_container.show_vi_cursor = True
    
    # 自动补全
    repl.auto_suggest = True
    
    # 验证输入
    repl.validate_python_input = True
    
    # 配置补全器
    repl.completer.keywords = True
    repl.completer.magic_methods = True
    
    # 显示文档字符串
    repl.show_docstring = True
    
    # 显示参数提示
    repl.show_signature = True
    
    # 配置输入函数
    repl.prompt_label = '>>> '
    repl.multi_line_prompt = '... '
```

## bpython

### 安装与启动
```bash
pip install bpython
bpython
```

### 特性
```python
# 嵌入式文档
# 鼠标悬停查看文档

# 语法高亮
# 实时语法高亮

# 参数提示
# 函数调用时显示参数

# 自动缩进
# 支持自动缩进

# 历史查看
# 上下键切换历史命令
# Ctrl+G查看历史列表
```

### 配置
创建 `~/.config/bpython/config`:

```ini
[general]
# 字体设置
font = monospace 12

# 颜色方案
color_scheme = default
# 可选值: default, monokai, zenburn, solarized

# 自动补全
auto_rewrite_completer = True

# 显示文档
show_highlighting = True

# 行号
show_line_numbers = False

# 自动缩进
auto_indent = True

# 交互式帮助
require_on_key = False
```

## IPython与Jupyter集成

### 将IPython作为默认解释器
```bash
# 在VSCode中设置
{
    "python.defaultInterpreterPath": "ipython",
    "python.terminal.executeInFileDir": true
}

# 在PyCharm中
Settings → Tools → Python Console
Use IPython if available: ✓
```

### 使用Jupyter Notebook
```python
# 安装
pip install jupyter notebook

# 启动
jupyter notebook

# 在代码中嵌入
%matplotlib inline
import matplotlib.pyplot as plt

# 交互式图表
plt.plot([1, 2, 3, 4])
plt.show()

# 运行细胞格
Shift+Enter  # 运行并选中下一个
Ctrl+Enter   # 运行并保持当前
Alt+Enter    # 运行并在下方插入新格
```

### 魔法命令示例
```python
# 魔法命令列表
%lsmagic

# 时间测量
%%timeit
x = [i**2 for i in range(1000)]

# 代码分析
%%prun
def slow_function():
    return sum(i**2 for i in range(10000))
slow_function()

# 魔法命令别名
%alias ll ls -la
%alias_warnings True

# 环境变量
%env MY_VAR=value
%env

# 运行外部脚本
%run -i external_script.py

# 系统命令
%pwd          # 显示当前目录
%cd /tmp      # 改变目录
%ls           # 列出文件
%cat file.txt # 显示文件内容
```

## 实用技巧

### 快速测试代码
```python
# IPython
%timeit x = sum(range(1000000))

# ptpython
>>> %timeit -n 1000 sum(range(1000))

# bpython
%timeit [x*x for x in range(1000)]
```

### 调试技巧
```python
# 在IPython中调试
def test_function():
    x = 1
    y = 2
    break_here = True  # 设置断点
    
test_function()

# 调试模式
%debug
# 或
from ipython import embed
embed()

# 使用pdb集成
import pdb
pdb.pm()  # post-mortem调试
```

### 数据可视化
```python
# IPython
%matplotlib inline
import matplotlib.pyplot as plt

# 交互式图表
%matplotlib notebook
plt.plot([1, 2, 3])

# 使用plotly
import plotly.graph_objects as go
fig = go.Figure(data=[go.Scatter(y=[1, 2, 3])])
fig.show()

# 使用bplot (bpython特有)
import bpython.autocomplete
```

## 推荐工作流

### 日常开发
```bash
# 启动IPython
ipython

# 加载常用库
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
```

### 调试会话
```bash
# 使用ptpython进行交互式调试
ptpython

# 导入需要调试的模块
from myapp import MyClass
obj = MyClass()

# 交互式测试
obj.method()
```

### 教学演示
```bash
# 启动Jupyter Notebook
jupyter notebook

# 创建新笔记本
# 逐行讲解代码
# 运行代码片段
# 查看结果
```

## 性能优化

### 测量性能
```python
# IPython
%timeit -n 100 -r 10 my_function()

# ptpython
>>> %timeit -o [i**2 for i in range(1000)]

# bpython
%timeit [x for x in range(1000)]
```

### 内存分析
```python
# IPython
%load_ext memory_profiler
%memit sum(range(1000000))

# 或
from pympler import tracker
tr = tracker.SummaryTracker()
# 运行代码
tr.print_diff()
```
