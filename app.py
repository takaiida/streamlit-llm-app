from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

st.title("専門家への相談アプリ")
st.write("***あなたの悩みに最適な専門家が回答します***")
st.write(
    "相談内容を入力し、専門家の種類を選択して「実行」を押してください。"
)

selected_item = st.radio(
    "専門家の種類を選択してください。",
    ["子育て関連", "料理関連", "キャリア関連"]
)

st.divider()

input_message = st.text_input("相談内容を入力してください。")


def consult_expert(input_text: str, expert_type: str) -> str:
    system_messages = {
        "子育て関連": "あなたは子育ての専門家です。親御さんに寄り添い、優しく具体的な助言をしてください。",
        "料理関連": "あなたは料理の専門家です。初心者にも分かりやすく、実践的な料理アドバイスをしてください。",
        "キャリア関連": "あなたはキャリアの専門家です。現実的で実行可能なキャリアアドバイスをしてください。"
    }

    system_prompt = system_messages.get(expert_type, "あなたは専門家です。")

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0
    )

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=input_text)
    ]

    response = llm.invoke(messages)
    return response.content


if st.button("実行"):
    st.divider()
    if input_message:
        with st.spinner("専門家が考えています…"):
            answer = consult_expert(input_message, selected_item)
        st.success("専門家からの回答")
        st.write(answer)
    else:
        st.error("相談内容を入力してください。")
