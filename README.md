# 📋 数字产品发布管家

> 系统化管理数字产品从构思到上线的全流程

一个专为数字产品创作者设计的项目管理工具,帮助你系统化地完成 Prompt 包、在线课程、小工具、Newsletter 等数字产品的发布流程。

## ✨ 核心特性

- **📦 4种预设模板**：Prompt 包、在线课程、小工具、Newsletter
- **✅ 任务管理**：完整的 Checklist，跟踪每个环节
- **📊 进度追踪**：可视化进度条，实时查看完成情况
- **💾 数据持久化**：JSON 存储，支持导入导出
- **🖥️ 双模式操作**：CLI 命令行 + Web 可视化界面
- **🎨 现代化界面**：简洁美观的 Web UI
- **🔧 高度可定制**：支持自定义任务和模板

## 📸 预览

### Web 界面
- **项目列表**：卡片式展示所有产品项目
- **项目详情**：分阶段展示任务，支持实时更新
- **进度追踪**：直观的进度条和统计信息

### CLI 工具
- 快速创建和管理项目
- 查看详细进度报告
- 支持任务批量操作

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 初始化

```bash
python launcher.py init
```

### 3. 创建第一个项目

#### 方式一：使用 Web 界面

```bash
# 启动 Web 服务器
python launcher.py serve

# 浏览器访问 http://localhost:5000
```

#### 方式二：使用 CLI 命令

```bash
# 创建新项目
python launcher.py create \
  --name "AI 设计 Prompt 包" \
  --type prompt-pack \
  --description "专注于汽车外观设计的 AI Prompt 合集"

# 查看项目列表
python launcher.py list

# 查看项目详情
python launcher.py show --id proj_xxxxx
```

## 📚 详细文档

### 产品类型模板

#### 📦 Prompt 包模板
包含 6 个阶段，30 个任务：
- 产品打磨（6 个任务）
- 营销准备（5 个任务）
- 定价策略（4 个任务）
- 平台上架（6 个任务）
- 发布推广（5 个任务）
- 售后运营（4 个任务）

#### 🎓 在线课程模板
包含 5 个阶段，23 个任务：
- 课程设计（4 个任务）
- 内容制作（5 个任务）
- 平台搭建（5 个任务）
- 营销上线（5 个任务）
- 运营维护（4 个任务）

#### 🛠️ 小工具模板
包含 5 个阶段，26 个任务：
- 产品开发（6 个任务）
- 部署上线（6 个任务）
- 商业化（5 个任务）
- 推广获客（5 个任务）
- 用户运营（4 个任务）

#### 📧 Newsletter 模板
包含 5 个阶段，25 个任务：
- 准备阶段（5 个任务）
- 内容制作（5 个任务）
- 推广订阅（5 个任务）
- 商业化（5 个任务）
- 持续运营（5 个任务）

### CLI 命令参考

```bash
# 项目管理
python launcher.py create --name "项目名" --type [prompt-pack|online-course|tool|newsletter]
python launcher.py list [--status all|in-progress|completed]
python launcher.py show --id <project_id>
python launcher.py progress --id <project_id>

# 任务管理
python launcher.py task complete --project <project_id> --task <task_id>
python launcher.py task uncomplete --project <project_id> --task <task_id>
python launcher.py task toggle --project <project_id> --task <task_id>
python launcher.py task add --project <project_id> --phase "阶段名" --text "任务描述"

# 模板管理
python launcher.py templates list
python launcher.py templates show <template_id>

# 数据管理
python launcher.py export --output backup.json

# Web 服务
python launcher.py serve
```

### API 接口

#### 项目接口
- `GET /api/projects` - 获取所有项目
- `POST /api/projects` - 创建新项目
- `GET /api/projects/<id>` - 获取项目详情
- `PUT /api/projects/<id>` - 更新项目
- `DELETE /api/projects/<id>` - 删除项目

#### 任务接口
- `POST /api/projects/<id>/tasks/<task_id>/toggle` - 切换任务状态
- `POST /api/projects/<id>/tasks` - 添加任务
- `PUT /api/projects/<id>/tasks/<task_id>` - 更新任务
- `DELETE /api/projects/<id>/tasks/<task_id>` - 删除任务

#### 其他接口
- `GET /api/templates` - 获取所有模板
- `GET /api/templates/<id>` - 获取模板详情
- `GET /api/projects/<id>/progress` - 获取进度详情
- `GET /api/projects/<id>/statistics` - 获取统计信息
- `GET /api/summary` - 获取所有项目摘要

## 📁 项目结构

```
product-launch-manager/
├── launcher.py                   # CLI 主程序
├── config.py                     # 配置管理
├── requirements.txt              # Python 依赖
├── README.md                     # 项目文档
├── USER_GUIDE.md                 # 用户指南
├── core/                         # 核心功能模块
│   ├── __init__.py
│   ├── project_manager.py        # 项目管理
│   ├── task_manager.py           # 任务管理
│   ├── progress_tracker.py       # 进度追踪
│   └── template_manager.py       # 模板管理
├── web/                          # Web 应用
│   ├── app.py                    # Flask 应用
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css         # 样式表
│   │   └── js/
│   │       ├── app.js            # 首页 JS
│   │       └── project.js        # 详情页 JS
│   └── templates/
│       ├── index.html            # 项目列表页
│       └── project_detail.html   # 项目详情页
├── templates/                    # Checklist 模板
│   ├── prompt-pack.json
│   ├── online-course.json
│   ├── tool.json
│   ├── newsletter.json
│   └── custom/                   # 自定义模板
├── data/                         # 数据目录
│   ├── projects.json             # 项目数据
│   └── backups/                  # 备份文件
├── reports/                      # 报告输出
└── examples/                     # 示例数据
    └── sample_project.json
```

## 🎯 使用场景

### 场景 1：发布 Prompt 包
1. 创建项目，选择「Prompt 包」模板
2. 按照 Checklist 依次完成任务：
   - 收集整理 Prompt
   - 测试效果
   - 设计封面和文案
   - 选择平台上架
   - 推广发布
3. 实时追踪进度，确保不遗漏环节

### 场景 2：开发 SaaS 小工具
1. 创建项目，选择「小工具」模板
2. 系统化完成开发流程：
   - 产品开发
   - 部署上线
   - 商业化设置
   - 推广获客
   - 用户运营

### 场景 3：启动 Newsletter
1. 创建项目，选择「Newsletter」模板
2. 跟踪从准备到运营的全流程
3. 添加自定义任务适应个人需求

## ⚙️ 配置

### 环境变量
在项目根目录创建 `.env` 文件：

```env
# Web 服务配置
WEB_HOST=0.0.0.0
WEB_PORT=5000
DEBUG=True
```

### 数据存储
- 数据文件位置：`data/projects.json`
- 备份目录：`data/backups/`
- 模板目录：`templates/`

## 🔧 自定义

### 创建自定义模板

1. 复制现有模板：
```bash
cp templates/prompt-pack.json templates/custom/my-template.json
```

2. 编辑模板文件，修改阶段和任务

3. 使用自定义模板：
```bash
python launcher.py create --name "我的项目" --type my-template
```

### 添加自定义任务

在 Web 界面或 CLI 中都可以添加：

```bash
python launcher.py task add \
  --project proj_xxxxx \
  --phase "营销准备" \
  --text "联系设计师朋友推广" \
  --priority high
```

## 🛠️ 技术栈

- **后端**：Python 3.7+
- **Web 框架**：Flask 2.3+
- **CLI 工具**：Click 8.1+
- **UI 美化**：Rich 13.0+
- **前端**：原生 HTML/CSS/JavaScript
- **数据存储**：JSON

## 📝 开发计划

- [ ] 导出 Markdown 格式的进度报告
- [ ] 时间追踪功能
- [ ] 里程碑管理
- [ ] 数据可视化图表
- [ ] 多人协作支持
- [ ] 模板市场

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

## 👨‍💻 作者

Product Launch Manager

---

**开始系统化地管理你的数字产品发布吧！** 🚀