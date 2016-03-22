# 14_standard_library.py - 标准库初探示例

import json
import csv
import glob
import shutil
import tempfile
import itertools
import functools
import operator

# json
data = {"name": "Alice", "age": 25}
json_str = json.dumps(data)
parsed = json.loads(json_str)

# csv
import io
output = io.StringIO()
writer = csv.writer(output)
writer.writerow(["name", "age"])
writer.writerow(["Alice", 25])
writer.writerow(["Bob", 30])
print(output.getvalue())

# glob
pattern = "*.py"
files = glob.glob(pattern)
print(files)

# shutil
with tempfile.TemporaryDirectory() as tmpdir:
    src = "/etc/passwd"
    dst = os.path.join(tmpdir, "passwd")
    shutil.copy(src, dst)
    print(dst)

# itertools
count = itertools.count(1)
print(next(count))
print(next(count))

# functools
@functools.lru_cache(maxsize=100)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(10))

# operator
numbers = [1, 2, 3, 4, 5]
squared = list(map(operator.mul, numbers, numbers))
print(squared)

print("标准库初探示例完成")
