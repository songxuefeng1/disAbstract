import ast
import astor

def get_function_nested_level(func) -> int:
    """获取函数的最大嵌套层级"""
    class LevelCounter(ast.NodeVisitor):
        def __init__(self):
            self.current_level = 0
            self.max_level = 0

        def visit_FunctionDef(self, node):
            self.current_level += 1
            self.max_level = max(self.max_level, self.current_level)
            self.generic_visit(node)
            self.current_level -= 1

    func_ast = ast.parse(astor.to_source(func))
    counter = LevelCounter()
    counter.visit(func_ast)
    return counter.max_level - 1  # 顶层函数不计入嵌套层级