"""
任务管理器
"""
from datetime import datetime
from typing import Dict, Optional


class TaskManager:
    """管理项目中的任务"""

    def __init__(self, project_manager):
        self.pm = project_manager

    def toggle_task(self, project_id: str, task_id: int) -> Optional[Dict]:
        """切换任务完成状态"""
        project = self.pm.get_project(project_id)
        if not project:
            return None

        for phase in project['phases']:
            for task in phase['tasks']:
                if task['id'] == task_id:
                    task['completed'] = not task.get('completed', False)
                    if task['completed']:
                        task['completedAt'] = datetime.utcnow().isoformat() + 'Z'
                    else:
                        task.pop('completedAt', None)
                    break

        # 更新进度
        return self.pm.update_project_progress(project_id)

    def complete_task(self, project_id: str, task_id: int) -> Optional[Dict]:
        """标记任务为完成"""
        project = self.pm.get_project(project_id)
        if not project:
            return None

        for phase in project['phases']:
            for task in phase['tasks']:
                if task['id'] == task_id:
                    task['completed'] = True
                    task['completedAt'] = datetime.utcnow().isoformat() + 'Z'
                    break

        return self.pm.update_project_progress(project_id)

    def uncomplete_task(self, project_id: str, task_id: int) -> Optional[Dict]:
        """取消任务完成状态"""
        project = self.pm.get_project(project_id)
        if not project:
            return None

        for phase in project['phases']:
            for task in phase['tasks']:
                if task['id'] == task_id:
                    task['completed'] = False
                    task.pop('completedAt', None)
                    break

        return self.pm.update_project_progress(project_id)

    def add_task(self, project_id: str, phase_name: str, task_text: str, **kwargs) -> Optional[Dict]:
        """添加自定义任务"""
        project = self.pm.get_project(project_id)
        if not project:
            return None

        # 找到指定阶段
        target_phase = None
        for phase in project['phases']:
            if phase['name'] == phase_name:
                target_phase = phase
                break

        if not target_phase:
            print(f"阶段 '{phase_name}' 不存在")
            return None

        # 生成新任务ID
        max_id = max(
            (task['id'] for p in project['phases'] for task in p['tasks']),
            default=0
        )

        new_task = {
            'id': max_id + 1,
            'text': task_text,
            'completed': False,
            'custom': True,
            **kwargs
        }

        target_phase['tasks'].append(new_task)

        return self.pm.update_project_progress(project_id)

    def update_task(self, project_id: str, task_id: int, updates: Dict) -> Optional[Dict]:
        """更新任务信息"""
        project = self.pm.get_project(project_id)
        if not project:
            return None

        for phase in project['phases']:
            for task in phase['tasks']:
                if task['id'] == task_id:
                    task.update(updates)
                    break

        project['updatedAt'] = datetime.utcnow().isoformat() + 'Z'
        self.pm._save_projects()

        return project

    def delete_task(self, project_id: str, task_id: int) -> Optional[Dict]:
        """删除自定义任务"""
        project = self.pm.get_project(project_id)
        if not project:
            return None

        for phase in project['phases']:
            original_count = len(phase['tasks'])
            # 只能删除自定义任务
            phase['tasks'] = [
                t for t in phase['tasks']
                if not (t['id'] == task_id and t.get('custom', False))
            ]

            if len(phase['tasks']) < original_count:
                break

        return self.pm.update_project_progress(project_id)

    def add_task_note(self, project_id: str, task_id: int, note: str) -> Optional[Dict]:
        """添加任务备注"""
        return self.update_task(project_id, task_id, {'notes': note})

    def set_task_priority(self, project_id: str, task_id: int, priority: str) -> Optional[Dict]:
        """设置任务优先级"""
        if priority not in ['high', 'medium', 'low']:
            print(f"无效的优先级: {priority}")
            return None
        return self.update_task(project_id, task_id, {'priority': priority})

    def set_task_due_date(self, project_id: str, task_id: int, due_date: str) -> Optional[Dict]:
        """设置任务截止日期"""
        return self.update_task(project_id, task_id, {'dueDate': due_date})
