import os
from openai import OpenAI

# 创建与ai大模型交互的客户端对象 (DEEPSEEK_API_KEY 环境变量的名字  值就是DeepSeek的api key)
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com",
)

response = client.chat.completions.create(
    model="deepseek-flash",
    messages=[
        {"role": "system", "content": "你是ai助理 叫牛来 用简洁的语言来回答用户的问题"},
        {"role": "user", "content": "你是谁能干甚"},
    ],
    stream=False, #True 为开启流式输出
    # reasoning_effort="high",
    # extra_body={"thinking": {"type": "enabled"}},
)

# 输出大模型返回的结果
print(response.choices[0].message.content)
