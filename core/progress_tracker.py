"""
进度追踪器
"""
from typing import Dict, List
from datetime import datetime
from dateutil import parser as date_parser


class ProgressTracker:
    """追踪和分析项目进度"""

    def __init__(self, project_manager):
        self.pm = project_manager

    def get_project_progress(self, project_id: str) -> Dict:
        """获取项目详细进度"""
        project = self.pm.get_project(project_id)
        if not project:
            return {}

        phases_progress = []
        for phase in project['phases']:
            total = len(phase['tasks'])
            completed = sum(1 for task in phase['tasks'] if task.get('completed', False))
            percentage = (completed / total * 100) if total > 0 else 0

            phases_progress.append({
                'name': phase['name'],
                'total': total,
                'completed': completed,
                'percentage': round(percentage, 2),
                'status': 'completed' if percentage == 100 else ('in-progress' if completed > 0 else 'pending')
            })

        return {
            'project': {
                'id': project['id'],
                'name': project['name'],
                'type': project['type']
            },
            'overall': project['progress'],
            'phases': phases_progress,
            'created': project['createdAt'],
            'updated': project['updatedAt'],
            'targetLaunch': project.get('targetLaunchDate')
        }

    def get_completion_statistics(self, project_id: str) -> Dict:
        """获取完成统计信息"""
        project = self.pm.get_project(project_id)
        if not project:
            return {}

        # 获取所有已完成的任务
        completed_tasks = []
        for phase in project['phases']:
            for task in phase['tasks']:
                if task.get('completed') and task.get('completedAt'):
                    completed_tasks.append({
                        'id': task['id'],
                        'text': task['text'],
                        'completedAt': task['completedAt'],
                        'phase': phase['name']
                    })

        # 按完成时间排序
        completed_tasks.sort(key=lambda x: x['completedAt'])

        # 计算平均每日完成任务数
        if completed_tasks and len(completed_tasks) > 1:
            first_completion = date_parser.parse(completed_tasks[0]['completedAt'])
            last_completion = date_parser.parse(completed_tasks[-1]['completedAt'])
            days = (last_completion - first_completion).days + 1
            avg_per_day = len(completed_tasks) / days if days > 0 else 0
        else:
            avg_per_day = 0

        # 预计剩余天数
        remaining_tasks = project['progress']['total'] - project['progress']['completed']
        estimated_days = remaining_tasks / avg_per_day if avg_per_day > 0 else None

        return {
            'totalCompleted': len(completed_tasks),
            'recentCompletions': completed_tasks[-5:] if completed_tasks else [],
            'averagePerDay': round(avg_per_day, 2),
            'remainingTasks': remaining_tasks,
            'estimatedDaysRemaining': round(estimated_days) if estimated_days else None
        }

    def get_all_projects_summary(self) -> Dict:
        """获取所有项目的摘要"""
        projects = self.pm.list_projects()

        summary = {
            'total': len(projects),
            'inProgress': len([p for p in projects if p['status'] == 'in-progress']),
            'completed': len([p for p in projects if p['status'] == 'completed']),
            'projects': []
        }

        for project in projects:
            summary['projects'].append({
                'id': project['id'],
                'name': project['name'],
                'type': project['type'],
                'status': project['status'],
                'progress': project['progress']['percentage'],
                'updated': project['updatedAt']
            })

        return summary

    def get_pending_tasks(self, project_id: str) -> List[Dict]:
        """获取待办任务列表"""
        project = self.pm.get_project(project_id)
        if not project:
            return []

        pending_tasks = []
        for phase in project['phases']:
            for task in phase['tasks']:
                if not task.get('completed', False):
                    pending_tasks.append({
                        'id': task['id'],
                        'text': task['text'],
                        'phase': phase['name'],
                        'priority': task.get('priority', 'medium'),
                        'dueDate': task.get('dueDate'),
                        'notes': task.get('notes')
                    })

        return pending_tasks

    def get_completed_tasks(self, project_id: str) -> List[Dict]:
        """获取已完成任务列表"""
        project = self.pm.get_project(project_id)
        if not project:
            return []

        completed_tasks = []
        for phase in project['phases']:
            for task in phase['tasks']:
                if task.get('completed', False):
                    completed_tasks.append({
                        'id': task['id'],
                        'text': task['text'],
                        'phase': phase['name'],
                        'completedAt': task.get('completedAt'),
                        'notes': task.get('notes')
                    })

        return completed_tasks
