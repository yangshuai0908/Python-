import streamlit as st
import os
from openai import OpenAI

st.set_page_config(
    page_title="AI 智能伴侣",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={},
)
# logo
st.logo("./resource/logo.png")

# 大标题
st.title("AI 智能伴侣")

# 系统提示词
system_prompt = "你是ai助理 叫牛来 用简洁的语言来回答用户的问题"

client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com",
)

# 初始化聊天信息
if "messages" not in st.session_state:
    st.session_state.messages = []

# 展示聊天消息
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

    # if message["role"] == "user":
    #     st.chat_message("user").write(message["content"])
    # elif message["role"] == "assistant":
    #     st.chat_message("assistant").write(message["content"])

# 聊天消息的输入框
prompt = st.chat_input("请输入你要问的问题：")
if prompt:
    # 用户输入的问题
    st.chat_message("user").write(prompt)

    # 保存用户输入的问题
    st.session_state.messages.append({"role": "user", "content": prompt})

    # 调用大模型返回的结果
    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=[
            {
                "role": "system",
                "content": system_prompt,
            },
            *st.session_state.messages,
        ],
        stream=True,  # True 为开启流式输出
    )

    # 大模型返回的结果(非流式输出的解析方式)
    # st.chat_message("assistant").write(response.choices[0].message.content)

    # 大模型返回的结果(流式输出的解析方式)
    full_response = ""
    with st.chat_message("assistant"):
        response_message = st.empty()
        for chunk in response:
            if chunk.choices and chunk.choices[0].delta.content is not None:
                content = chunk.choices[0].delta.content
                full_response += content
                response_message.write(full_response)

    # 保存大模型返回的结果（流式输出时，用遍历拼接好的 full_response）
    st.session_state.messages.append({
        "role": "assistant",
        "content": full_response,
    })
