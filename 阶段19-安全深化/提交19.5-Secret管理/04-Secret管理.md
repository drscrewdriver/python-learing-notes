# Python Secret 管理指南

## 1. .env 文件管理

### 基本用法
```python
# .env 文件示例
# database_url=postgresql://user:password@localhost/db
# api_key=your_api_key_here
# secret_key=super_secret_123
```

### 安全原则
- 将 .env 加入 .gitignore
- 提供 .env.example 作为模板
- 使用强密码和密钥
- 定期轮换凭据

## 2. python-dotenv 使用

```python
from dotenv import load_dotenv
import os

# 加载 .env 文件
load_dotenv()

# 获取环境变量
database_url = os.getenv('DATABASE_URL')
api_key = os.getenv('API_KEY')

# 指定文件路径
load_dotenv('/path/to/.env')

# 覆盖现有变量
load_dotenv('.env', override=True)

# 从字符串加载
from io import StringIO
dotenv_file = StringIO("KEY=value")
load_dotenv(stream=dotenv_file)
```

### 类型安全读取
```python
from dotenv import dotenv_values

config = dotenv_values('.env')
port = int(config['PORT'])
debug = config['DEBUG'].lower() == 'true'
```

## 3. Keyring 库

### 安装
```bash
pip install keyring
```

### 用法
```python
import keyring
import getpass

# 设置密码
keyring.set_password('myapp', 'username', 'password123')

# 获取密码
password = keyring.get_password('myapp', 'username')

# 删除密码
keyring.delete_password('myapp', 'username')

# 使用服务名和用户名作为键
service_id = 'github.com'
username = 'user123'
keyring.set_password(service_id, username, 'token_xyz')

token = keyring.get_password(service_id, username)
```

### 后端配置
```python
import keyring
from keyring.backends import Windows, KeyringBackend

# 查看可用后端
keyring.get_keyring()

# 设置特定后端
# Linux: keyring.backends.SecretService, keyring.backends.Keyring
# Windows: keyring.backends.Windows.WinVaultKeyring
# macOS: keyring.backends.macOS.Keychain
```

## 4. HashiCorp Vault 集成

### 安装
```bash
pip install hvac
```

### 连接 Vault
```python
import hvac
import os

# 方式1: 使用 token
client = hvac.Client(
    url='http://localhost:8200',
    token='s.xxxxx'
)

# 方式2: 使用 AppRole
auth_response = client.auth.approle.login(
    role_id='my-role-id',
    secret_id='my-secret-id'
)
client.token = auth_response['auth']['client_token']

# 验证连接
if client.is_authenticated():
    print("Vault 连接成功")
```

### 读写 Secret
```python
# 写入 Secret (KV v1)
client.secrets.kv.v1.create_or_update_secret(
    path='mysql/credentials',
    secret_dict={
        'username': 'dbuser',
        'password': 'secure_pass_123'
    },
    mount_point='secret'
)

# 读取 Secret
read_response = client.secrets.kv.v1.read_secret(
    path='mysql/credentials',
    mount_point='secret'
)
credentials = read_response['data']

# KV v2 用法
client.secrets.kv.v2.create_or_update_secret(
    path='app/config',
    secret_dict={'api_key': 'key123'},
    mount_point='secret'
)

response = client.secrets.kv.v2.read_secret(
    path='app/config',
    mount_point='secret'
)
api_key = response['data']['data']['api_key']
```

### 动态凭据
```python
# 数据库静态凭据
client.write('database/roles/my-role', ttl='1h')

# 读取动态凭据
creds = client.read('database/creds/my-role')
print(f"用户名: {creds['data']['username']}")
print(f"密码: {creds['data']['password']}")
print(f"过期时间: {creds['data']['expiration_time']}")
```

## 5. AWS Secrets Manager

### 安装
```bash
pip install boto3
```

### 基本操作
```python
import boto3
import json
import os
from botocore.exceptions import ClientError

# 创建 client
session = boto3.session.Session()
client = session.client(
    service_name='secretsmanager',
    region_name='us-east-1'
)

# 创建 Secret
def create_secret(name, description):
    try:
        response = client.create_secret(
            Name=name,
            Description=description,
            SecretString=json.dumps({
                'username': 'admin',
                'password': 'secure_password'
            }),
            Tags=[
                {'Key': 'Environment', 'Value': 'Production'}
            ]
        )
        return response['ARN']
    except ClientError as e:
        print(f"错误: {e}")
        return None

# 读取 Secret
def get_secret(name):
    try:
        response = client.get_secret_value(SecretId=name)
        return json.loads(response['SecretString'])
    except ClientError as e:
        print(f"错误: {e}")
        return None

# 更新 Secret
def update_secret(name, new_values):
    try:
        current = get_secret(name)
        current.update(new_values)
        client.put_secret_value(
            SecretId=name,
            SecretString=json.dumps(current)
        )
    except ClientError as e:
        print(f"错误: {e}")

# 删除 Secret (带回收站)
def delete_secret(name, recovery_days=30):
    try:
        client.delete_secret(
            SecretId=name,
            RecoveryWindowInDays=recovery_days
        )
    except ClientError as e:
        print(f"错误: {e}")

# 使用示例
if __name__ == '__main__':
    # 创建
    arn = create_secret('myapp/prod/db', 'Database credentials')
    
    # 读取
    creds = get_secret('myapp/prod/db')
    if creds:
        os.environ['DB_USER'] = creds['username']
        os.environ['DB_PASS'] = creds['password']
```

### 自动轮换
```python
# 创建 Lambda 函数进行自动轮换
def lambda_handler(event, context):
    arn = event['SecretId']
    token = event['ClientRequestToken']
    step = event['Step']
    
    if step == 'createSecret':
        # 创建新版本
        client.put_secret_value(
            SecretId=arn,
            ClientRequestToken=token,
            SecretString='new_creds',
            VersionStages=['AWSPENDING']
        )
    elif step == 'testSecret':
        # 验证新凭据
        pass
    elif step == 'finishSecret':
        # 完成轮换
        client.update_secret_version_stage(
            SecretId=arn,
            VersionStage='AWSPREVIOUS',
            RemoveFromVersionId=token,
            MoveToVersionId=event['VersionId']
        )
```

## 6. 环境变量最佳实践

### 命名规范
```python
# 使用大写和下划线
API_KEY = 'value'
DATABASE_URL = 'value'
MAX_CONNECTIONS = '100'

# 前缀分类
APP_PREFIX = 'myapp_'
DB_HOST = f'{APP_PREFIX}db_host'
DB_PORT = f'{APP_PREFIX}db_port'
```

### 验证和默认值
```python
import os
from typing import Optional

def get_required_env(name: str) -> str:
    """获取必需的环境变量"""
    value = os.getenv(name)
    if not value:
        raise ValueError(f"Missing required environment variable: {name}")
    return value

def get_optional_env(name: str, default: Optional[str] = None) -> Optional[str]:
    """获取可选的环境变量"""
    return os.getenv(name, default)

def get_int_env(name: str, default: int = 0) -> int:
    """获取整数类型的环境变量"""
    value = os.getenv(name, str(default))
    try:
        return int(value)
    except ValueError:
        return default

def get_bool_env(name: str, default: bool = False) -> bool:
    """获取布尔类型的环境变量"""
    value = os.getenv(name, str(default)).lower()
    return value in ('true', '1', 'yes')
```

### 开发/生产隔离
```python
import os

ENV = os.getenv('ENV', 'development')

config = {
    'development': {
        'debug': True,
        'database': 'sqlite:///dev.db'
    },
    'production': {
        'debug': False,
        'database': os.getenv('DATABASE_URL')
    }
}

app_config = config[ENV]
```

## 7. Secret 轮换

### 手动轮换流程
```python
import os
import time
import secretbox  # 或使用其他加密库

class SecretRotator:
    def __init__(self, secrets_manager):
        self.sm = secrets_manager
    
    def rotate_secret(self, secret_name, rotation_lambda_arn=None):
        """轮换 Secret"""
        # 1. 创建新凭据
        new_creds = self._generate_new_credentials()
        
        # 2. 保存新版本
        self.sm.put_secret_value(
            SecretId=secret_name,
            SecretString=json.dumps(new_creds),
            VersionStages=['AWSPENDING']
        )
        
        # 3. 验证新凭据
        self._verify_credentials(new_creds)
        
        # 4. 完成轮换
        self.sm.update_secret_version_stage(
            SecretId=secret_name,
            VersionStage='AWSPREVIOUS',
            RemoveFromVersionId='current_version_id'
        )
        
        return new_creds
    
    def _generate_new_credentials(self):
        """生成新凭据"""
        return {
            'username': 'user_' + os.urandom(8).hex(),
            'password': os.urandom(32).hex()
        }
    
    def _verify_credentials(self, creds):
        """验证凭据"""
        # 测试连接数据库等
        pass
```

### 定期轮换调度
```python
from datetime import datetime, timedelta
import schedule

class RotatorScheduler:
    def __init__(self,_rotator, secret_names, interval_days=90):
        self.rotator = rotator
        self.secret_names = secret_names
        self.interval_days = interval_days
    
    def start(self):
        for name in self.secret_names:
            schedule.every(self.interval_days).days.do(
                self._rotate_with_logging,
                name
            )
    
    def _rotate_with_logging(self, name):
        try:
            print(f"[{datetime.now()}] 开始轮换: {name}")
            new_creds = self.rotator.rotate_secret(name)
            print(f"[{datetime.now()}] 轮换完成: {name}")
        except Exception as e:
            print(f"[{datetime.now()}] 轮换失败: {name}, 错误: {e}")
```

## 8. Secret 扫描

### 使用 git-secrets
```bash
# 安装 git-secrets
brew install git-secrets  # macOS
git clone https://github.com/awslabs/git-secrets.git
cd git-secrets && make install

# 配置 git-secrets
git secrets --register-aws
git secrets --add '[A-Za-z0-9/+=]{40}'  # AWS Secret Key
git secrets --add '[A-Za-z0-9/+=]{40}' --add-parent

# 运行扫描
git secrets --scan
git secrets --scan-file filename.py
```

### Python 扫描脚本
```python
import re
import sys
import os
from pathlib import Path

class SecretScanner:
    PATTERNS = {
        'aws_access_key': r'AKIA[0-9A-Z]{16}',
        'aws_secret_key': r'[A-Za-z0-9/+=]{40}',
        'jwt_token': r'eyJ[A-Za-z0-9_-]*\.eyJ[A-Za-z0-9_-]*\.[A-Za-z0-9_-]*',
        'private_key': r'-----BEGIN (?:RSA |EC |DSA )?PRIVATE KEY-----',
        'password': r'(?i)(password|passwd|pwd)\s*[:=]\s*["\']?[^"\'\s]+["\']?',
        'api_key': r'(?i)(api[_-]?key|apikey)\s*[:=]\s*["\']?[^"\'\s]+["\']?',
    }
    
    def __init__(self, paths):
        self.paths = [Path(p) for p in paths]
    
    def scan(self):
        results = []
        
        for path in self.paths:
            if path.is_file():
                results.extend(self._scan_file(path))
            elif path.is_dir():
                for file_path in path.rglob('*'):
                    if self._is_code_file(file_path):
                        results.extend(self._scan_file(file_path))
        
        return results
    
    def _is_code_file(self, path):
        code_extensions = {'.py', '.js', '.ts', '.java', '.go', '.rb'}
        return path.suffix in code_extensions and '.git' not in str(path)
    
    def _scan_file(self, file_path):
        findings = []
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                for line_num, line in enumerate(f, 1):
                    for secret_type, pattern in self.PATTERNS.items():
                        if re.search(pattern, line):
                            findings.append({
                                'file': str(file_path),
                                'line': line_num,
                                'type': secret_type,
                                'content': line.strip()[:100]
                            })
        except Exception:
            pass
        
        return findings

# 使用示例
if __name__ == '__main__':
    scanner = SecretScanner(['./code'])
    findings = scanner.scan()
    
    if findings:
        print(f"发现 {len(findings)} 个潜在 Secret:")
        for f in findings[:10]:  # 只显示前10个
            print(f"{f['file']}:{f['line']} - {f['type']}")
    else:
        print("未发现敏感信息")
```

### CI/CD 集成
```python
# check_secrets.py
import sys
from pathlib import Path

def main():
    # 扫描最近提交的文件
    import subprocess
    result = subprocess.run(
        ['git', 'diff', '--name-only', 'HEAD~1'],
        capture_output=True,
        text=True
    )
    
    files = result.stdout.strip().split('\n')
    files = [f for f in files if f]
    
    if not files:
        print("无文件变更")
        return 0
    
    scanner = SecretScanner(files)
    findings = scanner.scan()
    
    if findings:
        print("检测到潜在 Secret,提交被阻止!")
        for f in findings:
            print(f"  {f['file']}:{f['line']} - {f['type']}")
        return 1
    
    return 0

if __name__ == '__main__':
    sys.exit(main())
```

## 附加建议

1. **使用密码管理器**: 1Password, Bitwarden 等

2. **加密存储**: 使用 cryptography 库
```python
from cryptography.fernet import Fernet
import os

key = Fernet.generate_key()
cipher = Fernet(key)

# 加密
encrypted = cipher.encrypt(b'secret_value')

# 解密
decrypted = cipher.decrypt(encrypted)
```

3. **最小权限原则**: 只授予必要的访问权限

4. **审计日志**: 记录所有 Secret 访问

5. **使用专用工具**: HashiCorp Vault, AWS Secrets Manager, Azure Key Vault

6. **代码审查**: 将 Secret 管理纳入代码审查流程

7. **培训团队**: 定期进行安全意识培训
