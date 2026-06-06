"""
为整个项目提供统一的绝对路径
"""

import os
def get_project_root()->str:
    """
    获取项目根目录的绝对路径
    :return : 字符串根目录
    """
    # 当前文件绝对路径
    current_file_path = os.path.abspath(__file__)
    # 获取工程的根目录，先获取文件所在文件夹的路径，再获取上一级目录的路径
    project_root = os.path.dirname(os.path.dirname(current_file_path))
    return project_root


def get_abs_path(relative_path:str)->str:
    """
    传递相对路径获得绝对路径
    :param relative_path: 相对于项目根目录的路径
    :return: 绝对路径
    """
    project_root = get_project_root()
    abs_path = os.path.join(project_root, relative_path)
    return abs_path

if __name__ == "__main__":
    print(get_project_root())
    print(get_abs_path("Agent项目实例/Agent项目/utils/path_tool.py"))