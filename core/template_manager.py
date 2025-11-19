"""
模板管理器
"""
import json
from pathlib import Path
from typing import Dict, List, Optional
import config


class TemplateManager:
    """管理产品模板"""

    def __init__(self):
        self.templates_dir = config.TEMPLATES_DIR
        self.custom_templates_dir = config.CUSTOM_TEMPLATES_DIR

    def list_templates(self) -> List[Dict]:
        """列出所有可用模板"""
        templates = []

        # 加载内置模板
        for template_file in self.templates_dir.glob('*.json'):
            try:
                with open(template_file, 'r', encoding='utf-8') as f:
                    template = json.load(f)
                    template['source'] = 'built-in'
                    templates.append(template)
            except Exception as e:
                print(f"加载模板失败 {template_file}: {e}")

        # 加载自定义模板
        for template_file in self.custom_templates_dir.glob('*.json'):
            try:
                with open(template_file, 'r', encoding='utf-8') as f:
                    template = json.load(f)
                    template['source'] = 'custom'
                    templates.append(template)
            except Exception as e:
                print(f"加载自定义模板失败 {template_file}: {e}")

        return templates

    def get_template(self, template_id: str) -> Optional[Dict]:
        """获取指定模板"""
        # 先检查内置模板
        template_path = self.templates_dir / f'{template_id}.json'
        if template_path.exists():
            with open(template_path, 'r', encoding='utf-8') as f:
                return json.load(f)

        # 检查自定义模板
        template_path = self.custom_templates_dir / f'{template_id}.json'
        if template_path.exists():
            with open(template_path, 'r', encoding='utf-8') as f:
                return json.load(f)

        return None

    def create_custom_template(self, template_data: Dict, filename: str) -> bool:
        """创建自定义模板"""
        try:
            template_path = self.custom_templates_dir / f'{filename}.json'
            with open(template_path, 'w', encoding='utf-8') as f:
                json.dump(template_data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"创建自定义模板失败: {e}")
            return False

    def delete_custom_template(self, template_id: str) -> bool:
        """删除自定义模板（不能删除内置模板）"""
        template_path = self.custom_templates_dir / f'{template_id}.json'
        if template_path.exists():
            template_path.unlink()
            return True
        return False

    def export_template(self, template_id: str, output_path: Path) -> bool:
        """导出模板"""
        template = self.get_template(template_id)
        if template:
            try:
                with open(output_path, 'w', encoding='utf-8') as f:
                    json.dump(template, f, ensure_ascii=False, indent=2)
                return True
            except Exception as e:
                print(f"导出模板失败: {e}")
        return False
