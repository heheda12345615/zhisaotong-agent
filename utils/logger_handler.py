from datetime import datetime
import logging
from unittest.mock import DEFAULT
from utils.path_tool import get_abs_path
import os
# 日志保存的根目录
LOG_ROOT = get_abs_path("logs")

# 确保日志目录存在
os.makedirs(LOG_ROOT, exist_ok=True)

# 日志的格式配置
DEFAULT_LOG_FORMAT = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s"
)

def get_logger(
        name:str="agent", 
        console_level=logging.INFO,
        file_level=logging.DEBUG,
        log_file:str=None, 
)->logging.Logger:
    """
    获取一个配置好的日志记录器
    :param name: 日志记录器的名称
    :param log_file: 可选的日志文件路径，如果提供则日志会被写入该文件
    :param console_level: 控制台日志级别，默认为INFO
    :param file_level: 文件日志级别，默认为DEBUG
    :return: 配置好的日志记录器实例
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)  # 设置日志记录器的最低级别为DEBUG，这样所有级别的日志都会被处理

    # 如果已经有处理器了，就不重复添加了
    if logger.hasHandlers():
        return logger
   
#    控制台Handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(console_level)
    console_handler.setFormatter(DEFAULT_LOG_FORMAT)
    logger.addHandler(console_handler)

    # 文件Handler
    if not log_file:
        log_file = os.path.join(LOG_ROOT, f"{name}_{datetime.now().strftime('%Y-%m-%d')}.log")
    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setLevel(file_level)
    file_handler.setFormatter(DEFAULT_LOG_FORMAT)
    logger.addHandler(file_handler)

    return logger

# 快捷获取日志管理器
logger = get_logger()


if __name__ == "__main__":
    logger.debug("这是一个调试日志")
    logger.info("这是一个信息日志")
    logger.warning("这是一个警告日志")
    logger.error("这是一个错误日志")
    logger.critical("这是一个严重错误日志")