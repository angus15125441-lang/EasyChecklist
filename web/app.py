"""
Flask Web 应用 - 数字产品发布管家
"""
from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_cors import CORS
from pathlib import Path
import sys

# 添加项目根目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from core.project_manager import ProjectManager
from core.task_manager import TaskManager
from core.progress_tracker import ProgressTracker
from core.template_manager import TemplateManager

app = Flask(__name__)
CORS(app)

# 初始化管理器
pm = ProjectManager()
tm = TaskManager(pm)
pt = ProgressTracker(pm)
template_manager = TemplateManager()


# ============ 页面路由 ============

@app.route('/')
def index():
    """首页 - 项目列表"""
    return render_template('index.html')


@app.route('/project/<project_id>')
def project_detail(project_id):
    """项目详情页"""
    return render_template('project_detail.html', project_id=project_id)


@app.route('/new-project')
def new_project():
    """新建项目页"""
    return render_template('new_project.html')


# ============ API 路由 ============

@app.route('/api/projects', methods=['GET', 'POST'])
def api_projects():
    """获取所有项目 / 创建新项目"""
    if request.method == 'GET':
        status = request.args.get('status')
        projects = pm.list_projects(status) if status and status != 'all' else pm.list_projects()
        return jsonify({
            'success': True,
            'data': projects,
            'count': len(projects)
        })

    elif request.method == 'POST':
        try:
            data = request.json
            project = pm.create_project(
                name=data['name'],
                template_id=data['type'],
                description=data.get('description', ''),
                targetLaunchDate=data.get('targetLaunchDate'),
                metadata=data.get('metadata', {})
            )

            if project:
                return jsonify({
                    'success': True,
                    'data': project,
                    'message': '项目创建成功'
                }), 201
            else:
                return jsonify({
                    'success': False,
                    'message': '创建项目失败'
                }), 400

        except Exception as e:
            return jsonify({
                'success': False,
                'message': str(e)
            }), 400


@app.route('/api/projects/<project_id>', methods=['GET', 'PUT', 'DELETE'])
def api_project(project_id):
    """获取/更新/删除单个项目"""
    if request.method == 'GET':
        project = pm.get_project(project_id)
        if project:
            return jsonify({
                'success': True,
                'data': project
            })
        else:
            return jsonify({
                'success': False,
                'message': '项目不存在'
            }), 404

    elif request.method == 'PUT':
        try:
            updates = request.json
            project = pm.update_project(project_id, updates)
            if project:
                return jsonify({
                    'success': True,
                    'data': project,
                    'message': '项目更新成功'
                })
            else:
                return jsonify({
                    'success': False,
                    'message': '项目不存在'
                }), 404
        except Exception as e:
            return jsonify({
                'success': False,
                'message': str(e)
            }), 400

    elif request.method == 'DELETE':
        success = pm.delete_project(project_id)
        if success:
            return jsonify({
                'success': True,
                'message': '项目已删除'
            }), 200
        else:
            return jsonify({
                'success': False,
                'message': '项目不存在'
            }), 404


@app.route('/api/projects/<project_id>/progress', methods=['GET'])
def api_project_progress(project_id):
    """获取项目进度详情"""
    progress = pt.get_project_progress(project_id)
    if progress:
        return jsonify({
            'success': True,
            'data': progress
        })
    else:
        return jsonify({
            'success': False,
            'message': '项目不存在'
        }), 404


@app.route('/api/projects/<project_id>/statistics', methods=['GET'])
def api_project_statistics(project_id):
    """获取项目统计信息"""
    stats = pt.get_completion_statistics(project_id)
    if stats:
        return jsonify({
            'success': True,
            'data': stats
        })
    else:
        return jsonify({
            'success': False,
            'message': '项目不存在'
        }), 404


@app.route('/api/projects/<project_id>/tasks/<int:task_id>/toggle', methods=['POST'])
def api_toggle_task(project_id, task_id):
    """切换任务状态"""
    project = tm.toggle_task(project_id, task_id)
    if project:
        return jsonify({
            'success': True,
            'data': project,
            'message': '任务状态已更新'
        })
    else:
        return jsonify({
            'success': False,
            'message': '操作失败'
        }), 400


@app.route('/api/projects/<project_id>/tasks', methods=['POST'])
def api_add_task(project_id):
    """添加自定义任务"""
    try:
        data = request.json
        project = tm.add_task(
            project_id,
            data['phase'],
            data['text'],
            priority=data.get('priority'),
            dueDate=data.get('dueDate'),
            notes=data.get('notes')
        )

        if project:
            return jsonify({
                'success': True,
                'data': project,
                'message': '任务已添加'
            }), 201
        else:
            return jsonify({
                'success': False,
                'message': '添加失败'
            }), 400

    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 400


@app.route('/api/projects/<project_id>/tasks/<int:task_id>', methods=['PUT', 'DELETE'])
def api_manage_task(project_id, task_id):
    """更新或删除任务"""
    if request.method == 'PUT':
        try:
            updates = request.json
            project = tm.update_task(project_id, task_id, updates)
            if project:
                return jsonify({
                    'success': True,
                    'data': project,
                    'message': '任务已更新'
                })
            else:
                return jsonify({
                    'success': False,
                    'message': '操作失败'
                }), 400
        except Exception as e:
            return jsonify({
                'success': False,
                'message': str(e)
            }), 400

    elif request.method == 'DELETE':
        project = tm.delete_task(project_id, task_id)
        if project:
            return jsonify({
                'success': True,
                'data': project,
                'message': '任务已删除'
            })
        else:
            return jsonify({
                'success': False,
                'message': '操作失败'
            }), 400


@app.route('/api/templates', methods=['GET'])
def api_templates():
    """获取所有模板"""
    templates = template_manager.list_templates()
    return jsonify({
        'success': True,
        'data': templates,
        'count': len(templates)
    })


@app.route('/api/templates/<template_id>', methods=['GET'])
def api_template(template_id):
    """获取单个模板详情"""
    template = template_manager.get_template(template_id)
    if template:
        return jsonify({
            'success': True,
            'data': template
        })
    else:
        return jsonify({
            'success': False,
            'message': '模板不存在'
        }), 404


@app.route('/api/summary', methods=['GET'])
def api_summary():
    """获取所有项目摘要"""
    summary = pt.get_all_projects_summary()
    return jsonify({
        'success': True,
        'data': summary
    })


# ============ 错误处理 ============

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'success': False,
        'message': '资源不存在'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'success': False,
        'message': '服务器内部错误'
    }), 500


# ============ 静态文件服务 ============

@app.route('/favicon.ico')
def favicon():
    return '', 204


if __name__ == '__main__':
    import config
    app.run(host=config.WEB_HOST, port=config.WEB_PORT, debug=config.DEBUG)
