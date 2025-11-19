// 主应用 JavaScript - 首页

// API 基础 URL
const API_BASE = '/api';

// 工具函数
function formatDate(dateString) {
    if (!dateString) return '未设置';
    const date = new Date(dateString);
    return date.toLocaleDateString('zh-CN');
}

function formatDateTime(dateString) {
    if (!dateString) return '未知';
    const date = new Date(dateString);
    return date.toLocaleString('zh-CN');
}

function showLoading(container) {
    container.innerHTML = `
        <div class="loading">
            <div class="spinner"></div>
            <p>加载中...</p>
        </div>
    `;
}

function showError(container, message) {
    container.innerHTML = `
        <div class="empty-state">
            <h2>😔 出错了</h2>
            <p>${message}</p>
        </div>
    `;
}

function showEmpty(container) {
    container.innerHTML = `
        <div class="empty-state">
            <h2>📋 还没有项目</h2>
            <p>点击右上角的"新建产品"按钮创建第一个项目吧！</p>
        </div>
    `;
}

// 加载所有项目
async function loadProjects(status = 'all') {
    const container = document.getElementById('projects-container');
    showLoading(container);

    try {
        const params = status !== 'all' ? `?status=${status}` : '';
        const response = await fetch(`${API_BASE}/projects${params}`);
        const result = await response.json();

        if (result.success && result.data.length > 0) {
            renderProjects(result.data);
        } else {
            showEmpty(container);
        }
    } catch (error) {
        console.error('加载项目失败:', error);
        showError(container, '加载项目失败，请刷新页面重试');
    }
}

// 渲染项目列表
function renderProjects(projects) {
    const container = document.getElementById('projects-container');
    container.innerHTML = '';
    container.className = 'projects-grid';

    projects.forEach(project => {
        const card = createProjectCard(project);
        container.appendChild(card);
    });
}

// 创建项目卡片
function createProjectCard(project) {
    const card = document.createElement('div');
    card.className = 'project-card';
    card.dataset.projectId = project.id;
    card.dataset.status = project.status;

    const progress = project.progress;
    const statusText = project.status === 'completed' ? '已完成' : '进行中';
    const statusColor = project.status === 'completed' ? 'var(--success-color)' : 'var(--warning-color)';

    card.innerHTML = `
        <div class="project-header">
            <div class="project-icon">${project.typeIcon || '📋'}</div>
            <div class="project-title">${project.name}</div>
        </div>

        <div class="progress-container">
            <div class="progress-bar">
                <div class="progress-fill" style="width: ${progress.percentage}%"></div>
                <div class="progress-text">${progress.percentage.toFixed(1)}%</div>
            </div>
        </div>

        <div class="project-stats">
            <span>${progress.completed} / ${progress.total} 已完成</span>
            <span style="color: ${statusColor}">${statusText}</span>
        </div>

        <div class="project-stats">
            <span>更新: ${formatDate(project.updatedAt)}</span>
            <span>${project.typeName || project.type}</span>
        </div>

        <div class="project-actions">
            <button class="btn btn-primary" onclick="viewProject('${project.id}')">
                查看详情
            </button>
            <button class="btn" onclick="editProject('${project.id}', event)">
                ✏️ 编辑
            </button>
            <button class="btn btn-danger" onclick="deleteProject('${project.id}', event)">
                🗑️ 删除
            </button>
        </div>
    `;

    // 点击卡片查看详情（除了按钮）
    card.addEventListener('click', (e) => {
        if (!e.target.closest('.project-actions')) {
            viewProject(project.id);
        }
    });

    return card;
}

// 查看项目详情
function viewProject(projectId) {
    window.location.href = `/project/${projectId}`;
}

// 编辑项目
function editProject(projectId, event) {
    event.stopPropagation();
    // TODO: 实现编辑功能
    alert('编辑功能开发中...');
}

// 删除项目
async function deleteProject(projectId, event) {
    event.stopPropagation();

    if (!confirm('确定要删除这个项目吗？此操作不可恢复！')) {
        return;
    }

    try {
        const response = await fetch(`${API_BASE}/projects/${projectId}`, {
            method: 'DELETE'
        });

        const result = await response.json();

        if (result.success) {
            // 重新加载项目列表
            const activeFilter = document.querySelector('.filter-btn.active');
            const status = activeFilter ? activeFilter.dataset.filter : 'all';
            loadProjects(status);
        } else {
            alert('删除失败: ' + result.message);
        }
    } catch (error) {
        console.error('删除项目失败:', error);
        alert('删除失败，请重试');
    }
}

// 筛选项目
function filterProjects(status) {
    // 更新按钮状态
    document.querySelectorAll('.filter-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    event.target.classList.add('active');

    // 加载筛选后的项目
    loadProjects(status);
}

// 打开新建项目对话框
function openNewProjectDialog() {
    const dialog = document.getElementById('new-project-dialog');
    dialog.showModal();
    loadTemplates();
}

// 关闭对话框
function closeDialog(dialogId) {
    const dialog = document.getElementById(dialogId);
    dialog.close();
}

// 加载模板列表
async function loadTemplates() {
    const select = document.getElementById('project-type');

    try {
        const response = await fetch(`${API_BASE}/templates`);
        const result = await response.json();

        if (result.success) {
            select.innerHTML = '<option value="">请选择产品类型</option>';
            result.data.forEach(template => {
                const option = document.createElement('option');
                option.value = template.id;
                option.textContent = `${template.icon} ${template.name}`;
                option.dataset.description = template.description;
                select.appendChild(option);
            });
        }
    } catch (error) {
        console.error('加载模板失败:', error);
    }
}

// 处理表单提交
async function handleCreateProject(event) {
    event.preventDefault();

    const formData = new FormData(event.target);
    const data = {
        name: formData.get('name'),
        type: formData.get('type'),
        description: formData.get('description'),
        targetLaunchDate: formData.get('targetLaunchDate')
    };

    if (!data.name || !data.type) {
        alert('请填写必填项');
        return;
    }

    try {
        const response = await fetch(`${API_BASE}/projects`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (result.success) {
            closeDialog('new-project-dialog');
            event.target.reset();
            // 跳转到项目详情页
            viewProject(result.data.id);
        } else {
            alert('创建失败: ' + result.message);
        }
    } catch (error) {
        console.error('创建项目失败:', error);
        alert('创建失败，请重试');
    }
}

// 页面加载完成后初始化
document.addEventListener('DOMContentLoaded', () => {
    // 加载所有项目
    loadProjects();

    // 设置筛选按钮
    document.querySelectorAll('.filter-btn').forEach(btn => {
        btn.addEventListener('click', () => {
            filterProjects(btn.dataset.filter);
        });
    });

    // 设置表单提交
    const form = document.getElementById('new-project-form');
    if (form) {
        form.addEventListener('submit', handleCreateProject);
    }
});
