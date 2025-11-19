#!/usr/bin/env python3
"""
数字产品发布管家 - CLI 工具
"""
import sys
from pathlib import Path
import click
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, BarColumn, TextColumn, TaskProgressColumn
from rich import box

from core.project_manager import ProjectManager
from core.task_manager import TaskManager
from core.progress_tracker import ProgressTracker
from core.template_manager import TemplateManager

console = Console()
pm = ProjectManager()
tm = TaskManager(pm)
pt = ProgressTracker(pm)
template_manager = TemplateManager()


@click.group()
@click.version_option(version='1.0.0')
def cli():
    """📋 数字产品发布管家 - 管理你的产品发布流程"""
    pass


@cli.command()
def init():
    """初始化数据目录"""
    try:
        console.print("[green]✓[/green] 数据目录已初始化")
        console.print(f"数据文件: {pm.data_file}")
    except Exception as e:
        console.print(f"[red]✗[/red] 初始化失败: {e}")


@cli.command()
@click.option('--name', '-n', required=True, help='产品名称')
@click.option('--type', '-t', 'template_type', required=True,
              type=click.Choice(['prompt-pack', 'online-course', 'tool', 'newsletter']),
              help='产品类型')
@click.option('--description', '-d', help='产品描述')
@click.option('--target-date', help='目标上线日期 (YYYY-MM-DD)')
def create(name, template_type, description, target_date):
    """创建新产品项目"""
    try:
        project = pm.create_project(
            name=name,
            template_id=template_type,
            description=description or '',
            targetLaunchDate=target_date
        )

        if project:
            console.print(f"\n[green]✓[/green] 成功创建项目: {project['typeName']} {name}")
            console.print(f"项目 ID: {project['id']}")
            console.print(f"总任务数: {project['progress']['total']}")
            console.print("\n使用命令查看详情:")
            console.print(f"  python launcher.py show --id {project['id']}")
        else:
            console.print("[red]✗[/red] 创建项目失败")
    except Exception as e:
        console.print(f"[red]✗[/red] 错误: {e}")


@cli.command()
@click.option('--status', type=click.Choice(['all', 'in-progress', 'completed']),
              default='all', help='筛选状态')
def list(status):
    """列出所有产品项目"""
    projects = pm.list_projects() if status == 'all' else pm.list_projects(status)

    if not projects:
        console.print("[yellow]没有找到项目[/yellow]")
        console.print("\n使用以下命令创建新项目:")
        console.print("  python launcher.py create --name '我的产品' --type prompt-pack")
        return

    table = Table(title=f"📋 产品列表 ({len(projects)} 个)", box=box.ROUNDED)
    table.add_column("ID", style="cyan", no_wrap=True)
    table.add_column("名称", style="bold")
    table.add_column("类型", justify="center")
    table.add_column("进度", justify="center")
    table.add_column("状态", justify="center")
    table.add_column("更新时间", style="dim")

    for project in projects:
        progress_bar = _create_progress_bar(project['progress']['percentage'])
        status_icon = "✓" if project['status'] == 'completed' else "→"
        status_color = "green" if project['status'] == 'completed' else "yellow"

        table.add_row(
            project['id'],
            f"{project.get('typeIcon', '📋')} {project['name']}",
            project.get('typeName', project['type']),
            progress_bar,
            f"[{status_color}]{status_icon}[/{status_color}]",
            project['updatedAt'][:10]
        )

    console.print(table)


@cli.command()
@click.option('--id', 'project_id', required=True, help='项目ID')
def show(project_id):
    """查看项目详情"""
    project = pm.get_project(project_id)

    if not project:
        console.print(f"[red]✗[/red] 项目 {project_id} 不存在")
        return

    # 项目基本信息
    console.print(Panel(
        f"[bold]{project.get('typeIcon', '📋')} {project['name']}[/bold]\n"
        f"类型: {project.get('typeName', project['type'])}\n"
        f"描述: {project.get('description', '暂无描述')}\n"
        f"创建时间: {project['createdAt'][:10]}\n"
        f"更新时间: {project['updatedAt'][:10]}",
        title="项目信息",
        border_style="blue"
    ))

    # 总体进度
    progress = project['progress']
    progress_bar = _create_progress_bar(progress['percentage'], width=30)
    console.print(f"\n总进度: {progress_bar} {progress['completed']}/{progress['total']} ({progress['percentage']}%)\n")

    # 各阶段详情
    for phase in project['phases']:
        total = len(phase['tasks'])
        completed = sum(1 for t in phase['tasks'] if t.get('completed', False))
        percentage = (completed / total * 100) if total > 0 else 0

        phase_status = "✓" if percentage == 100 else f"{completed}/{total}"
        console.print(f"[bold]{phase['name']}[/bold] [{phase_status}]")

        for task in phase['tasks']:
            checkbox = "☑" if task.get('completed') else "☐"
            task_style = "dim strike" if task.get('completed') else ""
            priority = task.get('priority', '')
            priority_icon = "🔴" if priority == 'high' else ("🟡" if priority == 'medium' else "")

            console.print(f"  {checkbox} [{task_style}]{task['text']}[/{task_style}] {priority_icon}")

            if task.get('notes'):
                console.print(f"    [dim italic]备注: {task['notes']}[/dim italic]")

        console.print()


@cli.command()
@click.option('--id', 'project_id', required=True, help='项目ID')
def progress(project_id):
    """查看项目进度统计"""
    progress_info = pt.get_project_progress(project_id)

    if not progress_info:
        console.print(f"[red]✗[/red] 项目 {project_id} 不存在")
        return

    console.print(Panel(
        f"[bold]{progress_info['project']['name']}[/bold]\n"
        f"总进度: {progress_info['overall']['percentage']}% "
        f"({progress_info['overall']['completed']}/{progress_info['overall']['total']})",
        title="项目进度",
        border_style="green"
    ))

    # 阶段进度表
    table = Table(title="各阶段进度", box=box.SIMPLE)
    table.add_column("阶段", style="bold")
    table.add_column("进度", justify="center")
    table.add_column("完成率", justify="center")
    table.add_column("状态", justify="center")

    for phase in progress_info['phases']:
        progress_bar = _create_progress_bar(phase['percentage'], width=20)
        status_map = {
            'completed': '[green]已完成[/green]',
            'in-progress': '[yellow]进行中[/yellow]',
            'pending': '[dim]未开始[/dim]'
        }

        table.add_row(
            phase['name'],
            progress_bar,
            f"{phase['percentage']}%",
            status_map.get(phase['status'], phase['status'])
        )

    console.print(table)

    # 统计信息
    stats = pt.get_completion_statistics(project_id)
    if stats.get('totalCompleted', 0) > 0:
        console.print(f"\n[bold]统计信息:[/bold]")
        console.print(f"  已完成任务: {stats['totalCompleted']}")
        console.print(f"  剩余任务: {stats['remainingTasks']}")
        if stats.get('averagePerDay'):
            console.print(f"  平均完成速度: {stats['averagePerDay']} 任务/天")
        if stats.get('estimatedDaysRemaining'):
            console.print(f"  预计剩余天数: {stats['estimatedDaysRemaining']} 天")


@cli.group()
def task():
    """任务管理命令"""
    pass


@task.command('toggle')
@click.option('--project', '-p', 'project_id', required=True, help='项目ID')
@click.option('--task', '-t', 'task_id', required=True, type=int, help='任务ID')
def task_toggle(project_id, task_id):
    """切换任务完成状态"""
    project = tm.toggle_task(project_id, task_id)
    if project:
        console.print(f"[green]✓[/green] 任务状态已更新")
        console.print(f"进度: {project['progress']['percentage']}%")
    else:
        console.print("[red]✗[/red] 更新失败")


@task.command('complete')
@click.option('--project', '-p', 'project_id', required=True, help='项目ID')
@click.option('--task', '-t', 'task_id', required=True, type=int, help='任务ID')
def task_complete(project_id, task_id):
    """标记任务为完成"""
    project = tm.complete_task(project_id, task_id)
    if project:
        console.print(f"[green]✓[/green] 任务已完成")
        console.print(f"进度: {project['progress']['percentage']}%")
    else:
        console.print("[red]✗[/red] 操作失败")


@task.command('uncomplete')
@click.option('--project', '-p', 'project_id', required=True, help='项目ID')
@click.option('--task', '-t', 'task_id', required=True, type=int, help='任务ID')
def task_uncomplete(project_id, task_id):
    """取消任务完成状态"""
    project = tm.uncomplete_task(project_id, task_id)
    if project:
        console.print(f"[green]✓[/green] 任务状态已取消")
        console.print(f"进度: {project['progress']['percentage']}%")
    else:
        console.print("[red]✗[/red] 操作失败")


@task.command('add')
@click.option('--project', '-p', 'project_id', required=True, help='项目ID')
@click.option('--phase', required=True, help='阶段名称')
@click.option('--text', required=True, help='任务描述')
@click.option('--priority', type=click.Choice(['high', 'medium', 'low']), help='优先级')
def task_add(project_id, phase, text, priority):
    """添加自定义任务"""
    kwargs = {}
    if priority:
        kwargs['priority'] = priority

    project = tm.add_task(project_id, phase, text, **kwargs)
    if project:
        console.print(f"[green]✓[/green] 任务已添加")
    else:
        console.print("[red]✗[/red] 添加失败")


@cli.group()
def templates():
    """模板管理命令"""
    pass


@templates.command('list')
def templates_list():
    """列出所有模板"""
    all_templates = template_manager.list_templates()

    table = Table(title="📦 可用模板", box=box.ROUNDED)
    table.add_column("ID", style="cyan")
    table.add_column("名称", style="bold")
    table.add_column("图标", justify="center")
    table.add_column("描述")
    table.add_column("来源", justify="center")

    for template in all_templates:
        source_color = "green" if template['source'] == 'built-in' else "blue"
        table.add_row(
            template['id'],
            template['name'],
            template.get('icon', '📋'),
            template.get('description', ''),
            f"[{source_color}]{template['source']}[/{source_color}]"
        )

    console.print(table)


@templates.command('show')
@click.argument('template_id')
def templates_show(template_id):
    """查看模板详情"""
    template = template_manager.get_template(template_id)

    if not template:
        console.print(f"[red]✗[/red] 模板 {template_id} 不存在")
        return

    console.print(Panel(
        f"[bold]{template.get('icon', '📋')} {template['name']}[/bold]\n"
        f"ID: {template['id']}\n"
        f"描述: {template.get('description', '')}",
        title="模板信息",
        border_style="blue"
    ))

    total_tasks = sum(len(phase['tasks']) for phase in template['phases'])
    console.print(f"\n总任务数: {total_tasks}\n")

    for phase in template['phases']:
        console.print(f"[bold]{phase['name']}[/bold] ({len(phase['tasks'])} 个任务)")
        for task in phase['tasks']:
            console.print(f"  {task['id']}. {task['text']}")
        console.print()


@cli.command()
@click.option('--output', '-o', help='输出文件路径')
def export(output):
    """导出所有项目数据"""
    import shutil
    from datetime import datetime

    if not output:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output = f'backup_{timestamp}.json'

    try:
        shutil.copy(pm.data_file, output)
        console.print(f"[green]✓[/green] 数据已导出到: {output}")
    except Exception as e:
        console.print(f"[red]✗[/red] 导出失败: {e}")


@cli.command()
def serve():
    """启动 Web 服务器"""
    console.print("[bold green]启动 Web 服务器...[/bold green]")
    console.print("\n访问地址: http://localhost:5000\n")
    console.print("按 Ctrl+C 停止服务器\n")

    try:
        from web.app import app
        import config
        app.run(host=config.WEB_HOST, port=config.WEB_PORT, debug=config.DEBUG)
    except ImportError:
        console.print("[red]✗[/red] Flask 未安装，请运行: pip install -r requirements.txt")
    except Exception as e:
        console.print(f"[red]✗[/red] 启动失败: {e}")


def _create_progress_bar(percentage, width=15):
    """创建进度条字符串"""
    filled = int(width * percentage / 100)
    bar = '█' * filled + '░' * (width - filled)
    return f"[cyan]{bar}[/cyan] {percentage:.1f}%"


if __name__ == '__main__':
    cli()
