# 示例数据

本目录包含示例项目数据，帮助你快速了解数据结构和使用方式。

## 文件说明

### sample_project.json
一个完整的示例项目：「AI 汽车设计 Prompt 包」

**特点**：
- 类型：Prompt 包
- 进度：46.67% (14/30 任务已完成)
- 包含所有6个阶段的详细任务
- 展示了任务的不同状态：已完成、进行中、待办
- 包含备注、优先级、截止日期等高级功能
- 包含一个自定义任务示例

## 使用方式

### 1. 查看示例结构
直接打开 `sample_project.json` 文件查看完整的项目数据结构。

### 2. 导入示例项目

将示例项目导入到你的系统中：

```bash
# 方法1：手动复制
cp examples/sample_project.json data/projects.json

# 方法2：使用 Python 导入
python -c "
import json
from pathlib import Path

# 读取示例
with open('examples/sample_project.json', 'r', encoding='utf-8') as f:
    sample = json.load(f)

# 读取现有项目（如果有）
projects_file = Path('data/projects.json')
if projects_file.exists():
    with open(projects_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
        projects = data.get('projects', [])
else:
    projects = []

# 添加示例项目
projects.append(sample)

# 保存
with open('data/projects.json', 'w', encoding='utf-8') as f:
    json.dump({
        'version': '1.0',
        'projects': projects,
        'lastUpdated': '2024-11-19T00:00:00Z'
    }, f, ensure_ascii=False, indent=2)

print('示例项目已导入！')
"
```

### 3. 查看导入的项目

启动 Web 服务或使用 CLI 查看：

```bash
# Web 界面
python launcher.py serve

# CLI 查看
python launcher.py list
python launcher.py show --id proj_sample01
```

## 数据结构说明

### 项目基本信息
```json
{
  "id": "proj_sample01",           // 项目唯一ID
  "name": "AI 汽车设计 Prompt 包",  // 项目名称
  "type": "prompt-pack",            // 模板类型
  "typeIcon": "📦",                 // 类型图标
  "typeName": "Prompt 包",          // 类型名称
  "description": "...",             // 项目描述
  "status": "in-progress",          // 状态：in-progress/completed
  "createdAt": "...",               // 创建时间（ISO 8601格式）
  "updatedAt": "...",               // 更新时间
  "targetLaunchDate": "...",        // 目标上线日期
  "metadata": {...}                 // 额外元数据
}
```

### 进度信息
```json
{
  "progress": {
    "total": 30,                    // 总任务数
    "completed": 14,                // 已完成任务数
    "percentage": 46.67             // 完成百分比
  }
}
```

### 阶段和任务
```json
{
  "phases": [
    {
      "name": "产品打磨",           // 阶段名称
      "tasks": [
        {
          "id": 1,                  // 任务ID
          "text": "确定主题...",    // 任务描述
          "completed": true,        // 是否完成
          "completedAt": "...",     // 完成时间（可选）
          "notes": "...",           // 备注（可选）
          "priority": "high",       // 优先级（可选）
          "dueDate": "...",         // 截止日期（可选）
          "custom": true            // 是否为自定义任务（可选）
        }
      ]
    }
  ]
}
```

## 自定义示例

你可以基于示例创建自己的项目：

1. 复制 `sample_project.json`
2. 修改项目信息（name, description等）
3. 调整任务状态
4. 添加或删除任务
5. 导入到系统中

## 更多示例

你可以创建更多示例项目：

```bash
# 创建在线课程示例
python launcher.py create \
  --name "Claude Code 实战课" \
  --type online-course \
  --description "从零到一掌握 Claude Code"

# 创建小工具示例
python launcher.py create \
  --name "Markdown 转 PDF" \
  --type tool \
  --description "在线 Markdown 转 PDF 工具"

# 创建 Newsletter 示例
python launcher.py create \
  --name "AI 工具周刊" \
  --type newsletter \
  --description "每周精选最新 AI 工具"
```

---

**提示**：示例数据仅供参考，实际使用时请根据你的项目需求调整。
