"""
项目管理器
"""
import json
import uuid
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional
import config
from core.template_manager import TemplateManager


class ProjectManager:
    """管理所有产品项目"""

    def __init__(self, data_file: Path = None):
        self.data_file = data_file or config.PROJECTS_FILE
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        self.template_manager = TemplateManager()
        self.projects = self._load_projects()

    def _load_projects(self) -> List[Dict]:
        """加载项目数据"""
        if self.data_file.exists():
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    return data.get('projects', [])
            except Exception as e:
                print(f"加载项目数据失败: {e}")
                return []
        return []

    def _save_projects(self):
        """保存项目数据"""
        data = {
            'version': '1.0',
            'projects': self.projects,
            'lastUpdated': datetime.utcnow().isoformat() + 'Z'
        }
        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"保存项目数据失败: {e}")

    def _calculate_progress(self, phases: List[Dict]) -> Dict:
        """计算项目进度"""
        total = sum(len(phase['tasks']) for phase in phases)
        completed = sum(
            sum(1 for task in phase['tasks'] if task.get('completed', False))
            for phase in phases
        )
        percentage = (completed / total * 100) if total > 0 else 0

        return {
            'total': total,
            'completed': completed,
            'percentage': round(percentage, 2)
        }

    def create_project(self, name: str, template_id: str, **kwargs) -> Optional[Dict]:
        """创建新项目"""
        # 加载模板
        template = self.template_manager.get_template(template_id)
        if not template:
            print(f"模板 {template_id} 不存在")
            return None

        # 深拷贝模板的phases，确保每个任务都有completed字段
        phases = []
        for phase in template['phases']:
            phase_copy = {
                'name': phase['name'],
                'tasks': []
            }
            for task in phase['tasks']:
                task_copy = {
                    'id': task['id'],
                    'text': task['text'],
                    'completed': False
                }
                phase_copy['tasks'].append(task_copy)
            phases.append(phase_copy)

        project = {
            'id': f"proj_{uuid.uuid4().hex[:8]}",
            'name': name,
            'type': template_id,
            'typeIcon': template.get('icon', '📋'),
            'typeName': template.get('name', template_id),
            'description': kwargs.get('description', ''),
            'status': 'in-progress',
            'createdAt': datetime.utcnow().isoformat() + 'Z',
            'updatedAt': datetime.utcnow().isoformat() + 'Z',
            'targetLaunchDate': kwargs.get('targetLaunchDate'),
            'metadata': kwargs.get('metadata', {}),
            'progress': self._calculate_progress(phases),
            'phases': phases
        }

        self.projects.append(project)
        self._save_projects()
        return project

    def get_project(self, project_id: str) -> Optional[Dict]:
        """获取项目"""
        for project in self.projects:
            if project['id'] == project_id:
                return project
        return None

    def list_projects(self, status: str = None) -> List[Dict]:
        """列出所有项目，可按状态筛选"""
        if status:
            return [p for p in self.projects if p['status'] == status]
        return self.projects

    def update_project(self, project_id: str, updates: Dict) -> Optional[Dict]:
        """更新项目信息"""
        project = self.get_project(project_id)
        if project:
            project.update(updates)
            project['updatedAt'] = datetime.utcnow().isoformat() + 'Z'

            # 重新计算进度
            if 'phases' in updates:
                project['progress'] = self._calculate_progress(project['phases'])

            self._save_projects()
            return project
        return None

    def delete_project(self, project_id: str) -> bool:
        """删除项目"""
        original_count = len(self.projects)
        self.projects = [p for p in self.projects if p['id'] != project_id]
        if len(self.projects) < original_count:
            self._save_projects()
            return True
        return False

    def update_project_progress(self, project_id: str) -> Optional[Dict]:
        """更新项目进度"""
        project = self.get_project(project_id)
        if project:
            project['progress'] = self._calculate_progress(project['phases'])
            project['updatedAt'] = datetime.utcnow().isoformat() + 'Z'

            # 检查是否全部完成
            if project['progress']['percentage'] == 100:
                project['status'] = 'completed'
            else:
                project['status'] = 'in-progress'

            self._save_projects()
            return project
        return None

    def export_project(self, project_id: str, output_path: Path) -> bool:
        """导出项目数据"""
        project = self.get_project(project_id)
        if project:
            try:
                with open(output_path, 'w', encoding='utf-8') as f:
                    json.dump(project, f, ensure_ascii=False, indent=2)
                return True
            except Exception as e:
                print(f"导出项目失败: {e}")
        return False

    def import_project(self, input_path: Path) -> Optional[Dict]:
        """导入项目数据"""
        try:
            with open(input_path, 'r', encoding='utf-8') as f:
                project = json.load(f)
                # 生成新的ID避免冲突
                project['id'] = f"proj_{uuid.uuid4().hex[:8]}"
                project['createdAt'] = datetime.utcnow().isoformat() + 'Z'
                project['updatedAt'] = datetime.utcnow().isoformat() + 'Z'
                self.projects.append(project)
                self._save_projects()
                return project
        except Exception as e:
            print(f"导入项目失败: {e}")
        return None
