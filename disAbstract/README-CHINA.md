disAbstract

image

image
disAbstract 是一个轻量级 Python 工具，能够解析并展开嵌套函数的代码结构，支持指定 "解抽象" 的层级，让嵌套函数的逻辑直观暴露出来。
核心功能
📊 分析函数的嵌套层级，自动计算最大可展开层数
🔍 按指定层级展开嵌套函数，将嵌套调用替换为实际函数体
🎨 自动格式化展开后的代码，保持语法正确和可读性
⚡ 基于 AST 解析，不执行代码，安全可靠
安装方法
方式 1：本地安装（推荐）
克隆 / 下载项目代码到本地
进入项目根目录，执行：
bash
运行
# 升级pip（可选）
pip install --upgrade pip -i https://mirrors.aliyun.com/pypi/simple/

# 安装依赖
pip install astor>=0.8.1 black>=23.0.0 setuptools>=60.0.0 -i https://mirrors.aliyun.com/pypi/simple/

# 安装disAbstract
pip install .
方式 2：从 wheel 包安装
bash
运行
# 先构建wheel包
python setup.py bdist_wheel

# 安装生成的wheel包（版本号以实际生成的为准）
pip install dist/disAbstract-0.1.0-py3-none-any.whl
快速使用
基础示例
python
运行
from disAbstract import unfold_function, get_function_nested_level

# 定义一个嵌套函数
def outer_func(x):
    def inner1(y):
        def inner2(z):
            return x + y + z
        return inner2(x)
    return inner1(x)

# 1. 获取函数最大嵌套层级
max_level = get_function_nested_level(outer_func)
print(f"函数最大嵌套层级：{max_level}")  # 输出：2

# 2. 展开第一层嵌套
unfolded_level1 = unfold_function(outer_func, level=1)
print("\n=== 展开层级1 ===")
print(unfolded_level1)

# 3. 展开第二层嵌套（最大层级）
unfolded_level2 = unfold_function(outer_func, level=2)
print("\n=== 展开层级2 ===")
print(unfolded_level2)
输出结果
plaintext
函数最大嵌套层级：2

=== 展开层级1 ===
def outer_func(x):
    def inner2(z):
        return x + x + z
    return inner2(x)

=== 展开层级2 ===
def outer_func(x):
    return x + x + x
API 文档
1. unfold_function(func, level=1)
展开嵌套函数到指定层级
参数	类型	说明
func	function	目标函数对象
level	int	展开层级（≥1，且≤函数最大嵌套层级）
返回值：str - 展开后的格式化代码字符串
异常：
ValueError：层级小于 1 或超过函数最大嵌套层数
2. get_function_nested_level(func)
获取函数的最大嵌套层级
参数	类型	说明
func	function	目标函数对象
返回值：int - 函数的最大嵌套层级（顶层函数为 0，嵌套第一层为 1）
注意事项
支持 Python 3.8+ 版本
目前仅支持普通函数，暂不支持类方法 / 静态方法的嵌套展开
展开过程会保留函数核心逻辑，但会移除嵌套函数的独立定义（替换为内联逻辑）
闭包变量会被自动保留，确保展开后代码逻辑与原函数一致
常见问题
Q1：展开层级报错 "Max nested level is X, cannot unfold to level Y"
A1：指定的展开层级超过了函数实际的嵌套层数，可先通过 get_function_nested_level 获取最大层级后再指定。
Q2：安装时提示权限不足
A2：Linux/Mac 系统可添加 --user 参数：pip install --user .；Windows 需以管理员身份运行命令行。
Q3：下载依赖包速度慢
A3：使用国内镜像源安装依赖：
bash
运行
pip install astor black setuptools -i https://mirrors.aliyun.com/pypi/simple/
扩展方向
 支持类方法 / 静态方法的嵌套展开
 保留函数注释和文档字符串
 命令行工具支持（disabstract --level 2 myfunc.py）
 可视化函数嵌套结构（生成树形图）
许可证
本项目采用 MIT 许可证 - 详见 LICENSE 文件
贡献指南
欢迎提交 Issue/PR 改进功能：
Fork 本仓库
创建特性分支（git checkout -b feature/xxx）
提交代码（git commit -m 'add xxx feature'）
推送分支（git push origin feature/xxx）
提交 Pull Request

注意！
此代码安装包引用使用的是.venv独立环境，所以不会影响到其他的安装包