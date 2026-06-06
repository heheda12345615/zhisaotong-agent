import hashlib
import os
from utils.logger_handler import logger
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader, TextLoader
# 获取文件md5值的十六进制字符串表示
def get_file_md5_hex(file_path):
    if not os.path.exists(file_path):
        logger.error(f"[md5计算]文件不存在: {file_path}")
        return 
    if not os.path.isfile(file_path):
        logger.error(f"[md5计算]路径不是文件: {file_path}")
        return
    
    md5_obj=hashlib.md5()
    chunk_size=4096  #4kB分片 避免过大爆内存
    try:
        with open(file_path,'rb') as f:  #必须二进制读取
            while chunk := f.read(chunk_size):
                md5_obj.update(chunk)
        return md5_obj.hexdigest()
    except Exception as e:
        logger.error(f"[md5计算]计算文件md5失败: {file_path}, 错误: {str(e)}")
        return None


    

# 返回文件夹内的文件列表（允许的文件后缀）
def listdir_with_allowed_type(dir_path :str, allowed_types:tuple[str]):
    files = []
    if not os.path.isdir(dir_path):
        logger.error(f"[listdir_with_allowed_type]路径不是文件夹: {dir_path}")
        return allowed_types

    for f in os.listdir(dir_path):
        if f.endswith(allowed_types):
            files.append(os.path.join(dir_path, f))
    return tuple(files)

def pdf_loader(file_path:str,password:str=None)->list[Document]:
    return PyPDFLoader(file_path,password).load()


def txt_loader(file_path:str)->list[Document] :
    return TextLoader(file_path, encoding="utf-8").load()
