from dotenv import load_dotenv
load_dotenv(override=True)

import os
from utils.file_handler import txt_loader ,pdf_loader
from idna import encode
from utils.path_tool import get_abs_path
from utils.config_handler import chroma_conf
from langchain_chroma import Chroma
from model.factory import embed_model
from langchain_text_splitters import RecursiveCharacterTextSplitter
from utils.file_handler import listdir_with_allowed_type,get_file_md5_hex
from utils.logger_handler import logger
from langchain_core.documents import Document
class VectorStoreService:
    def __init__(self):
        self.vector_store=Chroma(
            collection_name=chroma_conf["collection_name"],
            embedding_function=embed_model,
            persist_directory=chroma_conf["persist_directory"],
        )
        self.spliter=RecursiveCharacterTextSplitter(
            chunk_size=chroma_conf["chunk_size"] ,
            chunk_overlap=chroma_conf["chunk_overlap"],
            separators=chroma_conf["separators"],
            length_function=len,
        )

    def get_retriever(self):
        return self.vector_store.as_retriever(search_kwargs={"k": chroma_conf["k"]})
    
    def load_document(self):
        """
        从数据文件夹中读取文件，转化为向量存入向量数据库
        要计算文件的MD5进行去重
        """
        # 检查md5是否已处理过
        def check_md5_hex(md5_for_check:str):
            if not os.path.exists(get_abs_path(chroma_conf["md5_hex_store"])):
                # 创建文件
                open(get_abs_path(chroma_conf["md5_hex_store"]),"w",encoding="utf-8").close()
                return False   #md5没处理过
            
            with open(get_abs_path(chroma_conf["md5_hex_store"]),"r",encoding="utf-8") as f:
                for line in f.readlines():
                    line=line.strip()
                    if line==md5_for_check:
                        return True   #md5已处理过
                return False   #md5未处理过 
            
        
        # 保存md5到文件
        def save_md5_hex(md5_for_check:str):
            with open(get_abs_path(chroma_conf["md5_hex_store"]),"a",encoding="utf-8") as f:
                f.write(md5_for_check+"\n")

        
        def get_file_documents(read_path:str):
            if read_path.endswith(".txt"):
                return txt_loader(read_path)
            
            if read_path.endswith(".pdf"):
                return pdf_loader(read_path)
            
            return []
        
        allowed_file_paths : list[str]=listdir_with_allowed_type(
            get_abs_path(chroma_conf["data_path"]),
            tuple(chroma_conf["allow_knowledge_file_type"])
        )

        for path in allowed_file_paths:
            #获取文件md5
            md5_hex=get_file_md5_hex(path)

            #检查md5是否已处理过
            if check_md5_hex(md5_hex):
                logger.info(f"[加载知识库]文件{path}已处理过，跳过")
                continue
            try:
                documents : list[Document]=get_file_documents(path)

                if not documents:
                    logger.warning(f"[加载知识库]文件{path}为空，跳过")
                    continue

                split_document: list[Document]=self.spliter.split_documents(documents)

                if not split_document:
                    logger.warning(f"[加载知识库]文件{path}分片后为空，跳过")
                    continue
# 将内容存入向量库中
                self.vector_store.add_documents(split_document)
                # 记录已处理的md5到文件
                save_md5_hex(md5_hex)
                logger.info(f"[加载知识库]文件{path}已处理，已存入向量库")

            except Exception as e:
                # esc_info=True 会打印异常的详细信息
                # esc_info=False 不会打印异常的详细信息
                logger.error(f"[加载知识库]文件{path}加载失败，异常信息：{str(e)}",exc_info=True)
                continue

if __name__ == "__main__":
    vs=VectorStoreService()
    vs.load_document()

    retriever=vs.get_retriever()
    res=retriever.invoke("迷路")
    for r in res:
        print(r.page_content)
        print("-"*20)