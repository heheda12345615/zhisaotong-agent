"""

"""

import yaml
from utils.path_tool import get_abs_path

def load_rag_config(config_path: str=get_abs_path("config/rag.yaml"),encoding:str="utf-8"):
    """
    加载RAG配置文件
    :param config_path: 配置文件路径
    :return: 配置字典
    """
    with open(config_path, "r", encoding=encoding) as f:
        config = yaml.load(f, Loader=yaml.FullLoader)
    return config


def load_chroma_config(config_path: str=get_abs_path("config/chroma.yaml"),encoding:str="utf-8"):
    """
    加载Chroma配置文件
    :param config_path: 配置文件路径
    :return: 配置字典
    """
    with open(config_path, "r", encoding=encoding) as f:
        config = yaml.load(f, Loader=yaml.FullLoader)
    return config


def load_prompts_config(config_path: str=get_abs_path("config/prompts.yaml"),encoding:str="utf-8"):
    """
    加载提示词配置文件
    :param config_path: 配置文件路径
    :return: 配置字典
    """
    with open(config_path, "r", encoding=encoding) as f:
        config = yaml.load(f, Loader=yaml.FullLoader)
    return config

def load_agent_config(config_path: str=get_abs_path("config/agent.yaml"),encoding:str="utf-8"):
    """
    加载Agent配置文件
    :param config_path: 配置文件路径
    :return: 配置字典
    """
    with open(config_path, "r", encoding=encoding) as f:
        config = yaml.load(f, Loader=yaml.FullLoader)
    return config


rag_conf = load_rag_config()
chroma_conf = load_chroma_config()
prompts_conf = load_prompts_config()
agent_conf = load_agent_config()

if __name__ == "__main__":
    print("RAG配置：", rag_conf)
    print("Chroma配置：", chroma_conf)
    print("提示词配置：", prompts_conf)
    
    
