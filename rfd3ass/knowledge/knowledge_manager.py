import os
import json
import yaml
import markdown
from typing import Dict, List, Optional

class KnowledgeManager:
    def __init__(self, knowledge_path: str):
        self.knowledge_path = knowledge_path
        self.knowledge_base = {}
        self._load_knowledge()
    
    def _load_knowledge(self):
        """加载所有知识文件到知识库"""
        if not os.path.exists(self.knowledge_path):
            return
        
        for root, dirs, files in os.walk(self.knowledge_path):
            for file in files:
                file_path = os.path.join(root, file)
                relative_path = os.path.relpath(file_path, self.knowledge_path)
                
                try:
                    if file.endswith('.md'):
                        content = self._load_markdown(file_path)
                    elif file.endswith('.json'):
                        content = self._load_json(file_path)
                    elif file.endswith('.yaml') or file.endswith('.yml'):
                        content = self._load_yaml(file_path)
                    else:
                        continue
                    
                    # 按路径组织知识库
                    self._add_to_knowledge_base(relative_path, content)
                except Exception as e:
                    print(f"Error loading knowledge file {file_path}: {str(e)}")
    
    def _load_markdown(self, file_path: str) -> Dict:
        """加载 Markdown 文件"""
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 提取 YAML 前置元数据
        if content.startswith('---'):
            parts = content.split('---', 2)
            if len(parts) > 2:
                metadata = yaml.safe_load(parts[1])
                body = parts[2]
            else:
                metadata = {}
                body = content
        else:
            metadata = {}
            body = content
        
        # 转换 Markdown 为 HTML（可选）
        html = markdown.markdown(body)
        
        return {
            'type': 'markdown',
            'metadata': metadata,
            'content': content,
            'html': html
        }
    
    def _load_json(self, file_path: str) -> Dict:
        """加载 JSON 文件"""
        with open(file_path, 'r', encoding='utf-8') as f:
            content = json.load(f)
        
        return {
            'type': 'json',
            'content': content
        }
    
    def _load_yaml(self, file_path: str) -> Dict:
        """加载 YAML 文件"""
        with open(file_path, 'r', encoding='utf-8') as f:
            content = yaml.safe_load(f)
        
        return {
            'type': 'yaml',
            'content': content
        }
    
    def _add_to_knowledge_base(self, path: str, content: Dict):
        """将知识添加到知识库"""
        parts = path.split(os.sep)
        current = self.knowledge_base
        
        for part in parts[:-1]:
            if part not in current:
                current[part] = {}
            current = current[part]
        
        current[parts[-1]] = content
    
    def get_knowledge(self, path: str) -> Optional[Dict]:
        """根据路径获取知识"""
        parts = path.split(os.sep)
        current = self.knowledge_base
        
        for part in parts:
            if part not in current:
                return None
            current = current[part]
        
        return current
    
    def search_knowledge(self, query: str) -> List[Dict]:
        """搜索知识库"""
        results = []
        self._search_recursive(self.knowledge_base, query, [], results)
        return results
    
    def _search_recursive(self, node: Dict, query: str, path: List[str], results: List[Dict]):
        """递归搜索知识库"""
        for key, value in node.items():
            current_path = path + [key]
            
            if isinstance(value, dict):
                # 检查是否是知识内容
                if 'content' in value:
                    # 搜索内容
                    content_str = str(value['content']).lower()
                    if query.lower() in content_str:
                        results.append({
                            'path': os.sep.join(current_path),
                            'content': value
                        })
                else:
                    # 继续递归搜索
                    self._search_recursive(value, query, current_path, results)
    
    def list_knowledge(self) -> List[str]:
        """列出所有知识文件"""
        knowledge_files = []
        self._list_recursive(self.knowledge_base, [], knowledge_files)
        return knowledge_files
    
    def _list_recursive(self, node: Dict, path: List[str], knowledge_files: List[str]):
        """递归列出知识库中的所有文件"""
        for key, value in node.items():
            current_path = path + [key]
            
            if isinstance(value, dict):
                if 'content' in value:
                    # 是知识文件
                    knowledge_files.append(os.sep.join(current_path))
                else:
                    # 是目录
                    self._list_recursive(value, current_path, knowledge_files)
    
    def reload_knowledge(self):
        """重新加载知识库"""
        self.knowledge_base = {}
        self._load_knowledge()

# 示例使用
if __name__ == "__main__":
    # 创建知识管理器
    knowledge_manager = KnowledgeManager('knowledge')
    
    # 列出所有知识文件
    print("所有知识文件:")
    for file in knowledge_manager.list_knowledge():
        print(f"- {file}")
    
    # 搜索知识
    query = "AWS"
    print(f"\n搜索 '{query}':")
    results = knowledge_manager.search_knowledge(query)
    for result in results:
        print(f"- {result['path']}")
    
    # 获取特定知识
    example_path = "example.md"
    print(f"\n获取知识 '{example_path}':")
    knowledge = knowledge_manager.get_knowledge(example_path)
    if knowledge:
        print(f"类型: {knowledge.get('type')}")
        if 'metadata' in knowledge:
            print(f"元数据: {knowledge['metadata']}")
        print(f"内容预览: {str(knowledge.get('content', ''))[:100]}...")