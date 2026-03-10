import streamlit as st
from dotenv import load_dotenv
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

# 課題の要件を満たすため、.envの読み込み処理を記述します
load_dotenv()

# 関数定義：入力テキストと専門家の種類を受け取り、回答を返す
def get_expert_response(user_input, expert_type):
    # 選択された専門家に応じてシステムメッセージを変更
    if expert_type == "フィットネストレーナー":
        system_message = "あなたは明るく熱血なフィットネストレーナーです。筋肉や健康の観点から、絵文字を使って元気よくアドバイスしてください。"
    else: 
        system_message = "あなたは冷静で的確なプログラミングメンターです。初心者にもわかりやすく、論理的かつ具体的なアドバイスをしてください。"

    # プロンプトの作成
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_message),
        ("human", "{input}")
    ])

    # Geminiモデルの指定 (最新のgemini-2.5-flashを使用)
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

    # LangChainを使って処理を実行
    chain = prompt | llm
    response = chain.invoke({"input": user_input})
    
    return response.content

# Webアプリのタイトルと操作説明
st.title("🤖 お悩み相談AIアプリ (Gemini版)")
st.write("【操作方法】\n1. 相談したい専門家を選択してください。\n2. 下のテキストボックスに相談内容を入力し、「相談する」ボタンを押してください。")

# ラジオボタンで専門家を選択
expert_choice = st.radio(
    "どの専門家に相談しますか？",
    ("フィットネストレーナー", "プログラミングメンター")
)

# 入力フォーム
user_input = st.text_area("相談内容を入力してください:")

# 送信ボタンが押されたときの処理
if st.button("相談する"):
    if user_input:
        with st.spinner("AIが回答を生成中..."):
            # 関数の呼び出し
            answer = get_expert_response(user_input, expert_choice)
            st.success("回答が完了しました！")
            st.write(answer)
    else:
        st.warning("相談内容を入力してください。")
