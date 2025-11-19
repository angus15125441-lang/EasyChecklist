"""
配置管理模块
"""
import os
from pathlib import Path

# 项目根目录
BASE_DIR = Path(__file__).parent

# 数据目录
DATA_DIR = BASE_DIR / 'data'
PROJECTS_FILE = DATA_DIR / 'projects.json'
BACKUPS_DIR = DATA_DIR / 'backups'

# 模板目录
TEMPLATES_DIR = BASE_DIR / 'templates'
CUSTOM_TEMPLATES_DIR = TEMPLATES_DIR / 'custom'

# 报告目录
REPORTS_DIR = BASE_DIR / 'reports'

# Web配置
WEB_HOST = os.getenv('WEB_HOST', '0.0.0.0')
WEB_PORT = int(os.getenv('WEB_PORT', 5000))
DEBUG = os.getenv('DEBUG', 'True').lower() == 'true'

# 确保目录存在
DATA_DIR.mkdir(parents=True, exist_ok=True)
BACKUPS_DIR.mkdir(parents=True, exist_ok=True)
CUSTOM_TEMPLATES_DIR.mkdir(parents=True, exist_ok=True)
REPORTS_DIR.mkdir(parents=True, exist_ok=True)
