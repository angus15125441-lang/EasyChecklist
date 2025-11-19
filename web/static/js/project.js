// 项目详情页 JavaScript

const API_BASE = '/api';

// 从 URL 获取项目 ID
function getProjectId() {
    const pathParts = window.location.pathname.split('/');
    return pathParts[pathParts.length - 1];
}

// 加载项目详情
async function loadProjectDetail() {
    const projectId = getProjectId();
    const container = document.getElementById('project-detail-container');

    container.innerHTML = `
        <div class="loading">
            <div class="spinner"></div>
            <p>加载中...</p>
        </div>
    `;

    try {
        const response = await fetch(`${API_BASE}/projects/${projectId}`);
        const result = await response.json();

        if (result.success) {
            renderProjectDetail(result.data);
            // 同时加载统计信息
            loadStatistics(projectId);
        } else {
            container.innerHTML = `
                <div class="empty-state">
                    <h2>😔 项目不存在</h2>
                    <p>${result.message}</p>
                    <a href="/" class="btn btn-primary">返回首页</a>
                </div>
            `;
        }
    } catch (error) {
        console.error('加载项目失败:', error);
        container.innerHTML = `
            <div class="empty-state">
                <h2>😔 加载失败</h2>
                <p>请刷新页面重试</p>
            </div>
        `;
    }
}

// 渲染项目详情
function renderProjectDetail(project) {
    const container = document.getElementById('project-detail-container');

    const progress = project.progress;

    let html = `
        <a href="/" class="back-button">← 返回项目列表</a>

        <div class="project-info">
            <div style="display: flex; align-items: center; gap: 1rem; margin-bottom: 1rem;">
                <div style="font-size: 3rem;">${project.typeIcon || '📋'}</div>
                <div style="flex: 1;">
                    <h1 style="margin-bottom: 0.5rem;">${project.name}</h1>
                    <p style="color: var(--text-muted);">${project.description || '暂无描述'}</p>
                </div>
            </div>

            <div class="project-meta">
                <div class="meta-item">
                    <span class="meta-label">产品类型</span>
                    <span class="meta-value">${project.typeName || project.type}</span>
                </div>
                <div class="meta-item">
                    <span class="meta-label">创建时间</span>
                    <span class="meta-value">${formatDate(project.createdAt)}</span>
                </div>
                <div class="meta-item">
                    <span class="meta-label">更新时间</span>
                    <span class="meta-value">${formatDate(project.updatedAt)}</span>
                </div>
                <div class="meta-item">
                    <span class="meta-label">目标上线</span>
                    <span class="meta-value">${formatDate(project.targetLaunchDate)}</span>
                </div>
            </div>

            <div style="margin-top: 1.5rem;">
                <h3 style="margin-bottom: 0.75rem;">总体进度</h3>
                <div class="progress-bar" style="height: 36px;">
                    <div class="progress-fill" style="width: ${progress.percentage}%"></div>
                    <div class="progress-text" style="line-height: 36px; font-size: 1rem;">
                        ${progress.completed} / ${progress.total} (${progress.percentage.toFixed(1)}%)
                    </div>
                </div>
            </div>

            <div id="statistics-container" style="margin-top: 1.5rem;">
                <!-- 统计信息将在这里加载 -->
            </div>
        </div>

        <div class="phases-container">
    `;

    // 渲染各阶段
    project.phases.forEach((phase, index) => {
        const phaseTotal = phase.tasks.length;
        const phaseCompleted = phase.tasks.filter(t => t.completed).length;
        const phasePercentage = phaseTotal > 0 ? (phaseCompleted / phaseTotal * 100).toFixed(1) : 0;
        const isCompleted = phaseCompleted === phaseTotal;

        html += `
            <div class="phase ${index === 0 ? 'expanded' : ''}" data-phase-name="${phase.name}">
                <div class="phase-header" onclick="togglePhase(this)">
                    <div class="phase-title">
                        <span>${isCompleted ? '✓' : '▶'}</span>
                        <span>${phase.name}</span>
                    </div>
                    <div class="phase-progress">
                        ${phaseCompleted} / ${phaseTotal} (${phasePercentage}%)
                    </div>
                </div>
                <div class="phase-tasks">
        `;

        // 渲染任务
        phase.tasks.forEach(task => {
            html += renderTask(task, project.id);
        });

        // 添加自定义任务按钮
        html += `
                    <div style="margin-top: 1rem; padding-top: 1rem; border-top: 1px solid var(--border-color);">
                        <button class="btn" onclick="addCustomTask('${phase.name}')">
                            ➕ 添加自定义任务
                        </button>
                    </div>
                </div>
            </div>
        `;
    });

    html += '</div>';

    container.innerHTML = html;
}

// 渲染单个任务
function renderTask(task, projectId) {
    const priorityClass = task.priority ? `priority-${task.priority}` : '';
    const priorityText = {
        'high': '高优先级',
        'medium': '中优先级',
        'low': '低优先级'
    }[task.priority] || '';

    return `
        <div class="task ${task.completed ? 'completed' : ''}" data-task-id="${task.id}">
            <input
                type="checkbox"
                class="task-checkbox"
                ${task.completed ? 'checked' : ''}
                onchange="toggleTask('${projectId}', ${task.id})"
            >
            <div class="task-content">
                <div class="task-text ${task.completed ? 'completed' : ''}">
                    ${task.text}
                    ${task.custom ? '<span style="color: var(--primary-color); font-size: 0.75rem;"> (自定义)</span>' : ''}
                </div>
                ${task.priority || task.dueDate || task.completedAt ? `
                    <div class="task-meta">
                        ${task.priority ? `<span class="task-priority ${priorityClass}">${priorityText}</span>` : ''}
                        ${task.dueDate ? `<span style="color: var(--text-muted);">📅 ${formatDate(task.dueDate)}</span>` : ''}
                        ${task.completedAt ? `<span style="color: var(--success-color);">✓ ${formatDate(task.completedAt)}</span>` : ''}
                    </div>
                ` : ''}
                ${task.notes ? `<div class="task-notes">💡 ${task.notes}</div>` : ''}
            </div>
        </div>
    `;
}

// 切换阶段展开/收起
function togglePhase(header) {
    const phase = header.closest('.phase');
    phase.classList.toggle('expanded');
}

// 切换任务状态
async function toggleTask(projectId, taskId) {
    try {
        const response = await fetch(`${API_BASE}/projects/${projectId}/tasks/${taskId}/toggle`, {
            method: 'POST'
        });

        const result = await response.json();

        if (result.success) {
            // 重新加载项目详情
            await loadProjectDetail();
        } else {
            alert('更新失败: ' + result.message);
        }
    } catch (error) {
        console.error('切换任务状态失败:', error);
        alert('操作失败，请重试');
    }
}

// 添加自定义任务
function addCustomTask(phaseName) {
    const taskText = prompt(`为「${phaseName}」添加新任务:`);
    if (!taskText || !taskText.trim()) {
        return;
    }

    const projectId = getProjectId();

    fetch(`${API_BASE}/projects/${projectId}/tasks`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            phase: phaseName,
            text: taskText.trim()
        })
    })
    .then(response => response.json())
    .then(result => {
        if (result.success) {
            loadProjectDetail();
        } else {
            alert('添加失败: ' + result.message);
        }
    })
    .catch(error => {
        console.error('添加任务失败:', error);
        alert('添加失败，请重试');
    });
}

// 加载统计信息
async function loadStatistics(projectId) {
    try {
        const response = await fetch(`${API_BASE}/projects/${projectId}/statistics`);
        const result = await response.json();

        if (result.success && result.data.totalCompleted > 0) {
            renderStatistics(result.data);
        }
    } catch (error) {
        console.error('加载统计信息失败:', error);
    }
}

// 渲染统计信息
function renderStatistics(stats) {
    const container = document.getElementById('statistics-container');

    let html = '<h3 style="margin-bottom: 0.75rem;">📊 统计信息</h3>';
    html += '<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 1rem;">';

    html += `
        <div class="meta-item">
            <span class="meta-label">已完成任务</span>
            <span class="meta-value">${stats.totalCompleted}</span>
        </div>
        <div class="meta-item">
            <span class="meta-label">剩余任务</span>
            <span class="meta-value">${stats.remainingTasks}</span>
        </div>
    `;

    if (stats.averagePerDay > 0) {
        html += `
            <div class="meta-item">
                <span class="meta-label">平均速度</span>
                <span class="meta-value">${stats.averagePerDay.toFixed(1)} 任务/天</span>
            </div>
        `;
    }

    if (stats.estimatedDaysRemaining) {
        html += `
            <div class="meta-item">
                <span class="meta-label">预计剩余</span>
                <span class="meta-value">${stats.estimatedDaysRemaining} 天</span>
            </div>
        `;
    }

    html += '</div>';

    container.innerHTML = html;
}

// 工具函数
function formatDate(dateString) {
    if (!dateString) return '未设置';
    const date = new Date(dateString);
    return date.toLocaleDateString('zh-CN');
}

// 页面加载完成后初始化
document.addEventListener('DOMContentLoaded', () => {
    loadProjectDetail();
});
