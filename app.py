

import time

import streamlit as st
from agent.react_agent import ReactAgent

# 标题
st.title("智扫通机器人智能客服")
st.divider()

# 将智能体实例存储在session_state中，避免每次请求都创建
if "agent" not in st.session_state:
    st.session_state.agent=ReactAgent()

if "messages" not in st.session_state:
    st.session_state["messages"]=[]

for message in st.session_state["messages"]:
    st.chat_message(message["role"]).write(message["content"])

# 用户输入提示词
prompt=st.chat_input()
if prompt:
    st.chat_message("user").write(prompt)
    st.session_state["messages"].append({"role":"user","content":prompt})

    response_messsages=[]

    with st.spinner("智能客服思考中 :) "):
        res_stream=st.session_state["agent"].execute_stream(prompt)
        
        def captuer(generator,cache_list):
            for chunk in generator:
                cache_list.append(chunk)

                for char in chunk:
                    time.sleep(0.01)
                    yield char
                   

        st.chat_message("assistant").write_stream(captuer(res_stream,response_messsages))
        st.session_state["messages"].append({"role":"assistant","content":"".join(response_messsages)})
