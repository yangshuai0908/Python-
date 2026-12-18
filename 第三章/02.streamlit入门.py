import streamlit as st

# 设置页面的配置项
st.set_page_config(
    page_title="streamlit 入门",
    page_icon="💗",
    # 布局
    layout="wide",
    # 控制的是侧边栏的状态
    initial_sidebar_state="expanded",
    menu_items={    },
)

# 大标题
st.title("Streamlit 入门演示")
st.header("Streamlit 一级标题")
st.subheader("Streamlit 二级标题")

# 段落文字
st.write("这是一段普通说明文字。")
st.markdown(
    """
    这是用 **多行 Markdown** 写的段落，里面可以自然加入 **加粗强调**、`行内代码` 以及换行排版，读起来会更清晰。
    """,
)
st.caption("这是一段字号较小的补充说明文字。")

# 图片
st.image("./resource/sample.jpg")

# logo
st.logo("resource/sample.jpg")

# 音频
st.audio("resource/sample.mp3")

# 视频
st.video("resource/sample.mp4")

# 表格
st.title("班级成绩表格示例")
students = [
    {"姓名": "张三", "语文": 90, "数学": 95, "英语": 88},
    {"姓名": "李四", "语文": 82, "数学": 91, "英语": 79},
]
st.subheader("交互式表格（可点表头排序）")
st.dataframe(students, use_container_width=True)

st.subheader("静态表格")
st.table(students)

# 输入框
st.title("输入框组件示例")
name = st.text_input("商品名称", placeholder="例如：机械键盘")
price = st.number_input("商品价格", min_value=0.0, step=1.0, value=99.0)
num = st.number_input("商品数量", min_value=1, step=1, value=1)
remark = st.text_area("备注信息", placeholder="选填：包装要求或配送说明", height=100)
if st.button("提交"):
    if not name.strip():
        st.warning("请先输入商品名称:")
    else:
        st.success(f"已录入：{name} | 单价：{price} | 数量：{num} | 小计：{price * num}")
        if remark:
            st.write("备注: ", remark)

# 单选框
gender = st.radio("请输入您的性别", ["男", "女", "未知"], index=0)
st.write(f"你的性别为:{gender}")
