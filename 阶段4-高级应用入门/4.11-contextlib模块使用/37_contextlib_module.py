# 37_contextlib_module.py - contextlib 模块示例

# 使用 contextlib.contextmanager
from contextlib import contextmanager

@contextmanager
def managed_resource(name):
    print(f"Opening {name}")
    resource = open(f'{name}.txt', 'r')
    try:
        yield resource
    finally:
        resource.close()
        print(f"Closing {name}")

with managed_resource("file") as f:
    content = f.read()

# 使用 contextlib.nullcontext
from contextlib import nullcontext

with nullcontext():
    print("Using nullcontext")

# 使用 contextlib.ExitStack
from contextlib import ExitStack

with ExitStack() as stack:
    file1 = stack.enter_context(open('file1.txt', 'r'))
    file2 = stack.enter_context(open('file2.txt', 'r'))
    content1 = file1.read()
    content2 = file2.read()

# 使用 contextlib.closing
from contextlib import closing

with closing(open('file.txt', 'r')) as f:
    content = f.read()

# 使用 contextlib.suppress
from contextlib import suppress

with suppress(FileNotFoundError, PermissionError):
    with open('nonexistent.txt', 'r') as f:
        content = f.read()

print("contextlib 模块示例完成")
