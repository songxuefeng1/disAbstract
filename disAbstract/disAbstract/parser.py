import ast
import astor
from typing import Dict, List, Optional

class NestedFunctionUnfolder(ast.NodeTransformer):
    def __init__(self, target_level: int = 1):
        self.current_level = 0  # 当前展开层级
        self.target_level = target_level  # 目标展开层级
        self.nested_functions: Dict[str, ast.FunctionDef] = {}  # 存储提取的嵌套函数
        self.max_nested_level = 0  # 函数最大嵌套层级

    def visit_FunctionDef(self, node: ast.FunctionDef) -> ast.FunctionDef:
        """递归访问函数定义，提取并展开嵌套函数"""
        # 计算当前函数的嵌套层级
        self.current_level += 1
        self.max_nested_level = max(self.max_nested_level, self.current_level)

        # 提取嵌套函数（如果未到目标层级）
        if self.current_level <= self.target_level:
            # 先遍历函数内部，提取更深层的嵌套函数
            self.generic_visit(node)
            
            # 将当前嵌套函数存入字典（用于替换调用）
            if self.current_level > 1:  # 跳过顶层函数
                self.nested_functions[node.name] = node
        else:
            # 超过目标层级，保留原函数调用
            pass

        self.current_level -= 1
        return node

    def replace_nested_calls(self, node: ast.AST) -> ast.AST:
        """替换嵌套函数调用为函数体"""
        class CallReplacer(ast.NodeTransformer):
            def __init__(self, nested_funcs: Dict[str, ast.FunctionDef]):
                self.nested_funcs = nested_funcs

            def visit_Call(self, call_node: ast.Call) -> Optional[ast.AST]:
                """将嵌套函数调用替换为函数体"""
                if isinstance(call_node.func, ast.Name) and call_node.func.id in self.nested_funcs:
                    # 获取嵌套函数的函数体
                    func_body = self.nested_funcs[call_node.func.id].body
                    # 替换调用为函数体（复制AST节点避免引用问题）
                    return ast.copy_location(ast.Module(body=func_body), call_node)
                return self.generic_visit(call_node)

        replacer = CallReplacer(self.nested_functions)
        return replacer.visit(node)

def unfold_function(func, level: int = 1) -> str:
    """
    展开嵌套函数到指定层级
    
    Args:
        func: 目标函数对象
        level: 展开层级（1为展开第一层嵌套，最大不超过函数实际嵌套层数）
    
    Returns:
        展开后的函数代码字符串
    
    Raises:
        ValueError: 层级小于1或超过最大嵌套层数
    """
    # 生成函数的AST
    func_ast = ast.parse(astor.to_source(func))
    func_def = func_ast.body[0]  # 获取FunctionDef节点

    # 第一步：分析函数最大嵌套层级
    analyzer = NestedFunctionUnfolder(target_level=float('inf'))
    analyzer.visit(func_def)
    max_level = analyzer.max_nested_level - 1  # 顶层函数为0级，嵌套第一层为1级

    # 校验层级参数
    if level < 1:
        raise ValueError("Level must be at least 1")
    if level > max_level:
        raise ValueError(f"Max nested level is {max_level}, cannot unfold to level {level}")

    # 第二步：展开指定层级的嵌套函数
    unfolder = NestedFunctionUnfolder(target_level=level)
    unfolded_ast = unfolder.visit(func_def)
    unfolded_ast = unfolder.replace_nested_calls(unfolded_ast)

    # 格式化代码
    from black import format_str, FileMode
    code = astor.to_source(unfolded_ast)
    formatted_code = format_str(code, mode=FileMode())

    return formatted_code