# 📖 用户指南

欢迎使用数字产品发布管家！本指南将帮助你快速上手。

## 目录

1. [安装和配置](#安装和配置)
2. [Web 界面使用](#web-界面使用)
3. [CLI 命令使用](#cli-命令使用)
4. [实战案例](#实战案例)
5. [常见问题](#常见问题)

## 安装和配置

### 系统要求
- Python 3.7 或更高版本
- pip 包管理器

### 安装步骤

1. **克隆或下载项目**
```bash
git clone <repository-url>
cd product-launch-manager
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

3. **初始化**
```bash
python launcher.py init
```

✅ 安装完成！现在可以开始使用了。

## Web 界面使用

### 启动 Web 服务

```bash
python launcher.py serve
```

浏览器访问：`http://localhost:5000`

### 创建项目

1. 点击右上角「➕ 新建产品」按钮
2. 填写项目信息：
   - **产品名称**：例如「AI 汽车设计 Prompt 包」
   - **产品类型**：选择预设模板
   - **简短描述**：（可选）
   - **目标上线日期**：（可选）
3. 点击「创建」按钮

### 查看项目列表

- **筛选**：使用顶部的「全部」「进行中」「已完成」按钮
- **进度**：每个卡片显示完成百分比和进度条
- **操作**：点击「查看详情」进入详情页

### 管理任务

在项目详情页中：

1. **完成任务**：勾选任务前的复选框
2. **展开/收起阶段**：点击阶段标题
3. **添加自定义任务**：点击阶段底部的「➕ 添加自定义任务」
4. **查看进度**：顶部显示总体进度和统计信息

### 删除项目

在项目列表页，点击项目卡片的「🗑️ 删除」按钮，确认后删除。

⚠️ **注意**：删除操作不可恢复！

## CLI 命令使用

### 基础命令

#### 创建项目
```bash
python launcher.py create \
  --name "我的产品" \
  --type prompt-pack \
  --description "产品描述" \
  --target-date 2024-12-31
```

**参数说明**：
- `--name, -n`：产品名称（必填）
- `--type, -t`：产品类型（必填）
  - `prompt-pack`：Prompt 包
  - `online-course`：在线课程
  - `tool`：小工具
  - `newsletter`：Newsletter
- `--description, -d`：产品描述（可选）
- `--target-date`：目标上线日期（可选，格式：YYYY-MM-DD）

#### 列出所有项目
```bash
# 列出所有项目
python launcher.py list

# 只显示进行中的项目
python launcher.py list --status in-progress

# 只显示已完成的项目
python launcher.py list --status completed
```

#### 查看项目详情
```bash
python launcher.py show --id proj_xxxxx
```

显示项目的所有阶段和任务，以及完成状态。

#### 查看进度统计
```bash
python launcher.py progress --id proj_xxxxx
```

显示详细的进度信息和统计数据。

### 任务管理命令

#### 完成任务
```bash
python launcher.py task complete \
  --project proj_xxxxx \
  --task 1
```

#### 取消完成状态
```bash
python launcher.py task uncomplete \
  --project proj_xxxxx \
  --task 1
```

#### 切换任务状态
```bash
python launcher.py task toggle \
  --project proj_xxxxx \
  --task 1
```

#### 添加自定义任务
```bash
python launcher.py task add \
  --project proj_xxxxx \
  --phase "营销准备" \
  --text "联系设计师朋友推广" \
  --priority high
```

**优先级选项**：
- `high`：高优先级
- `medium`：中优先级
- `low`：低优先级

### 模板管理命令

#### 列出所有模板
```bash
python launcher.py templates list
```

#### 查看模板详情
```bash
python launcher.py templates show prompt-pack
```

### 数据管理命令

#### 导出数据
```bash
# 导出到默认文件（backup_<时间戳>.json）
python launcher.py export

# 导出到指定文件
python launcher.py export --output my_backup.json
```

## 实战案例

### 案例 1：发布 AI Prompt 包

**背景**：你准备发布一个针对汽车外观设计的 AI Prompt 合集。

**步骤**：

1. **创建项目**
```bash
python launcher.py create \
  --name "AI 汽车设计 Prompt 包" \
  --type prompt-pack \
  --description "专注于汽车外观设计的 AI Prompt 合集" \
  --target-date 2024-12-15
```

2. **开始执行任务**

打开 Web 界面（`python launcher.py serve`），进入项目详情页。

3. **第一阶段：产品打磨**
   - ✅ 确定 Prompt 包主题和目标用户（已完成）
   - ✅ 收集和整理 10-50 个高质量 Prompt
   - ✅ 测试每个 Prompt 的效果
   - ✅ 编写使用说明和示例
   - ✅ 设计 Prompt 分类和组织结构
   - ✅ 准备 Demo 截图和效果展示

4. **添加自定义任务**

在「营销准备」阶段添加：
```bash
python launcher.py task add \
  --project proj_xxxxx \
  --phase "营销准备" \
  --text "制作 30 秒产品演示视频"
```

5. **跟踪进度**
```bash
python launcher.py progress --id proj_xxxxx
```

6. **继续完成剩余任务**，直到 100% 完成！

### 案例 2：开发在线工具

**背景**：开发一个 Markdown 转 PDF 的在线工具。

1. **创建项目**
```bash
python launcher.py create \
  --name "Markdown to PDF 转换器" \
  --type tool
```

2. **按阶段推进**
   - **产品开发**：完成核心功能开发
   - **部署上线**：部署到 Vercel
   - **商业化**：接入 Stripe 支付
   - **推广获客**：在 ProductHunt 发布
   - **用户运营**：收集反馈并迭代

3. **使用 Web 界面实时更新任务状态**

### 案例 3：启动 Newsletter

**背景**：创建一个关于 AI 工具的周刊。

1. **创建项目**
```bash
python launcher.py create \
  --name "AI 工具周刊" \
  --type newsletter \
  --description "每周精选最新 AI 工具和使用技巧"
```

2. **完成准备阶段**
   - 确定主题：AI 工具评测和教程
   - 选择平台：Substack
   - 设计栏目结构

3. **持续运营**
   - 每周撰写内容
   - 推广订阅
   - 分析数据优化

## 常见问题

### Q1: 如何修改项目名称或描述？

**A**: 目前需要通过编辑 `data/projects.json` 文件。未来版本将支持 Web 界面编辑。

### Q2: 可以恢复已删除的项目吗？

**A**: 不能。删除操作不可恢复。建议定期使用 `export` 命令备份数据。

### Q3: 如何创建自己的模板？

**A**:
1. 复制现有模板：`cp templates/prompt-pack.json templates/custom/my-template.json`
2. 编辑 JSON 文件，修改阶段和任务
3. 修改 `id`、`name`、`icon`、`description` 字段
4. 使用：`python launcher.py create --name "项目" --type my-template`

### Q4: 数据存储在哪里？

**A**: 所有数据存储在 `data/projects.json` 文件中。该文件使用 JSON 格式，可以手动编辑。

### Q5: Web 服务可以公网访问吗？

**A**: 默认配置仅限本地访问。如需公网访问，需要：
1. 修改 `config.py` 中的 `WEB_HOST`
2. 配置防火墙和安全措施
3. 建议使用 nginx 等反向代理

### Q6: 支持团队协作吗？

**A**: 当前版本为单机版，不支持多人协作。团队协作功能在开发计划中。

### Q7: 如何设置任务优先级？

**A**: 使用 CLI 命令：
```bash
python launcher.py task add \
  --project proj_xxxxx \
  --phase "阶段名" \
  --text "任务描述" \
  --priority high
```

或在 Web 界面添加自定义任务时设置（开发中）。

### Q8: 可以导出进度报告吗？

**A**: 当前版本支持导出原始 JSON 数据。导出 Markdown 格式报告功能在开发中。

### Q9: 出现错误怎么办？

**A**:
1. 检查 Python 版本（需要 3.7+）
2. 确认依赖已安装：`pip install -r requirements.txt`
3. 查看错误信息，尝试重启服务
4. 检查 `data/projects.json` 文件格式是否正确

### Q10: 如何更新到最新版本？

**A**:
1. 备份数据：`python launcher.py export --output backup.json`
2. 更新代码（git pull 或重新下载）
3. 重新安装依赖：`pip install -r requirements.txt`
4. 重启服务

## 🎯 最佳实践

### 1. 定期更新进度
- 每天或每周固定时间更新任务状态
- 保持进度条实时反映真实情况

### 2. 合理使用自定义任务
- 添加特定于你项目的任务
- 删除不适用的默认任务

### 3. 设置目标日期
- 为项目设置合理的上线日期
- 根据进度调整计划

### 4. 定期备份
- 每周执行一次 `export` 命令
- 将备份文件保存到云存储

### 5. 充分利用阶段分类
- 专注于当前阶段的任务
- 完成一个阶段再进入下一个

## 📞 获取帮助

- 查看帮助：`python launcher.py --help`
- 查看子命令帮助：`python launcher.py <command> --help`
- 提交 Issue：GitHub Issues

---

**祝你的数字产品发布顺利！** 🚀
