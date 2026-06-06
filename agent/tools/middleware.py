from typing import Callable
from langchain_core.messages import ToolMessage
from langchain.agents.middleware import  AgentState, ModelRequest, Runtime, before_model, dynamic_prompt, wrap_tool_call
from langchain.tools.tool_node import ToolCallRequest
from langgraph.types import Command
from utils.logger_handler import logger
from utils.prompt_loader import load_report_prompts,load_system_prompts,load_rag_prompts
@wrap_tool_call
def monitor_tool(
    # 请求的数据封装
    request :ToolCallRequest,
    # 执行的函数本身
    handler : Callable[[ToolCallRequest], ToolMessage|Command]
)->ToolMessage|Command:  #工具执行的监控中间件
    logger.info(f"[tool monitor]工具调用: {request.tool_call['name']}")
    logger.info(f"[tool monitor]传入参数: {request.tool_call['args']}")

    try:
        result=handler(request)
        logger.info(f"[tool monitor]工具调用成功: {request.tool_call['name']}")

        if result.name=="fill_context_for_report":
            request.runtime.context["report"]=True

        return result
    except Exception as e:
        logger.error(f"[tool monitor]工具调用失败: {request.tool_call['name']}, 错误信息: {str(e)}")
        raise e

@before_model
def log_before_model(
    state : AgentState,  #整个agent智能体中的状态记录
    runtime : Runtime,  #整个执行过程中的上下文信息
):  #模型调用前输出日志
    logger.info(f"[log_before_model]即将调用模型，带有{len(state['messages'])}条消息")
    logger.debug(f"[log_before_model]当前状态: {type(state['messages'][-1]).__name__}|{state['messages'][-1].content.strip()}")
    return None

@dynamic_prompt  #每一次在生成提示词之前调用此函数
def report_prompt_switch(request:ModelRequest):  #报告提示切换中间件
    is_report=request.runtime.context.get("report",False)
    if is_report: #报告生成场景
        return load_report_prompts()
    return load_system_prompts()
