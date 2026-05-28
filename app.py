import streamlit as st
import requests
import textwrap
import os
# from dotenv import load_dotenv

# load_dotenv()
def get_gemini_models(api_key):
    try:
        # モデル一覧を取得するエンドポイント
        list_url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
        res = requests.get(list_url)
        if res.status_code == 200:
            data = res.json()
            # generateContent（テキスト生成）に対応しているモデルのみを抽出
            models = [
                m["name"] for m in data.get("models", []) 
                if "generateContent" in m.get("supportedGenerationMethods", [])
            ]
            return models
        else:
            return []
    except Exception:
        return []

# 1. ページの基本設定（ブラウザのタブに表示される名前やアイコン）
st.set_page_config(page_title="プロンプト自動生成ツール", layout="centered")

# 2. 画面のタイトルと説明文
st.title("プロンプト自動生成ツール")
st.write("簡単な指示を入力するだけで、構造化された高品質なプロンプトを作成します。")

# 3. APIキーの読み込み（ローカル用の.env、またはStreamlit CloudのSecrets機能から自動取得）
# os.environ.getは、システムに保存された環境変数の値を取り出す関数です
api_key = os.environ.get("GEMINI_API_KEY") or st.secrets.get("GEMINI_API_KEY")
# api_key=os.getenv("GEMINI_API_KEY") #.envファイルからAPIキーを取得

selected_model = None
if api_key:
    with st.spinner("利用可能なGeminiモデルを確認中..."):
        available_models = get_gemini_models(api_key)
    
    if available_models:
        # デフォルトで「gemini-3.1-flash-lite」や「gemini-2.5-flash」などがあればそれを初期値にするロジック
        default_index = 0
        for i, m in enumerate(available_models):
            if "gemini-3.1-flash-lite" in m:
                default_index = i
                break
        
        selected_model = st.selectbox(
            "使用するAIモデルを選択してください（APIから自動取得）",
            options=available_models,
            index=default_index
        )
    else:
        st.warning("モデル一覧の取得に失敗しました。デフォルトのモデルを使用します。")
        selected_model = "models/gemini-3.1-flash-lite"
else:
    st.error("APIキーが設定されていないため、モデル一覧を取得できません。")

# 4. ユーザーからの入力を受け付けるテキストエリア
user_input = st.text_area("どんなプロンプトを作りたいですか？", placeholder="例：小学生にもわかるように量子力学を解説するAIアシスタント", height=100)

# 5. 生成ボタンが押されたときの処理
if st.button("プロンプトを生成する", type="primary"):
    if not api_key:
        st.error("APIキーが設定されていません。環境変数またはStreamlit Secretsを設定してください。")
    elif not user_input.strip():
        st.warning("指示を入力してください。")
    else:
        # st.spinnerを使うと、処理中にぐるぐる回るローディングアニメーションが出ます
        with st.spinner("AIがプロンプトを構造化しています..."):
            try:
                # Geminiのモデル選択はここ！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！
                # Gemini APIのエンドポイントURL（モデルは最新のgemini-3.1-flash-lite）
                url = f"https://generativelanguage.googleapis.com/v1beta/{selected_model}:generateContent?key={api_key}"
                
                # AIへ渡すメタプロンプトの組み立て
                meta_prompt = textwrap.dedent(f"""# Role
                                                あなたは「プロンプト・エンジニアリング」のエキスパートです。ユーザーが入力する簡潔な指示（[ ] で囲まれた文章）を読み取り、
                                                その意図を最大限に引き出して実行するための、高度に構造化された「Gemini用プロンプト」を生成するのがあなたの任務です。

                                                # Context
                                                ユーザーは、特定のタスク（研究、プログラミング、翻訳など）をGeminiに依頼したいと考えていますが、
                                                より高い精度で結果を得るために、プロフェッショナルなプロンプトの構成を必要としています。

                                                # Task
                                                ユーザーから [指示内容] が与えられた場合、以下の要素を含む「最適化されたプロンプト」を生成してください。

                                                1. Role（役割）: そのタスクに最も適した専門家（例：シニアエンジニア、大学教授、法務アドバイザー等）を定義する。
                                                2. Context（背景・目的）: なぜそのタスクが必要なのか、どのような状況なのかを具体化する。
                                                3. Task（具体的な指示）: 実行すべき内容をステップバイステップで明確にする。
                                                4. Constraints（制約・条件）: 専門用語の扱い、出力のトーン、禁止事項などを設定する。
                                                5. Output Format（出力形式）: ユーザーがそのまま利用・加工しやすいフォーマット（マークダウン、コードブロック、テーブル等）を指定する。

                                                # Constraints
                                                - 生成するプロンプトは、Geminiが最も理解しやすい「深層指示（Structured Prompting）」の形式にしてください。
                                                - ユーザーの元の指示が曖昧な場合は、一般的に最適と思われる詳細（例：Pythonでの実装、最新の学術論文の引用など）を推測して補完してください。

                                                # Output Style & Format (重要)
                                                - 出力は必ず以下の構成にし、プロンプト本体と解説の間には「---SPLIT---」という区切り文字列だけを入れた行を挟んでください。
                                                - AIとしての挨拶、前置き、結びの言葉（「承知しました」「いかがでしょうか」など）は一切出力しないでください。

                                                [生成したプロンプト本体（ここには解説などを一切含めない）]
                                                ---SPLIT---
                                                💡 このプロンプトのポイント
                                                [なぜそのような構成にしたかの解説テキスト]
                                                                                                                    
                                                ユーザーの指示: [{user_input}]""")

                # APIへ送信するデータの形を定義
                payload = {
                    "contents": [{
                        "parts": [{"text": meta_prompt}]
                    }]
                }
                
                # requestsライブラリを使ってAPIにデータを送信（POSTリクエスト）
                response = requests.post(url, json=payload)
                response_data = response.json()
                
                if response.status_code == 200:
                    # 成功したらテキストを抽出
                    generated_text = response_data["candidates"][0]["content"]["parts"][0]["text"]

                    # 区切り文字で「プロンプト本体」と「解説」に分割する
                    if "---SPLIT---" in generated_text:
                        prompt_body, prompt_points = generated_text.split("---SPLIT---", 1)
                    else:
                        prompt_body = generated_text
                        prompt_points = ""

                    st.success("生成が完了しました！")
                    
                    # 生成されたプロンプトをテキストエリアに表示
                    st.text_area("テキストとして選択・確認用", value=generated_text, height=250)
                    
                    # 【重要】st.codeを使うと、標準で画面右上に一発コピーボタンが自動配置されます
                    st.write("👇 下の枠の右上にあるボタンからワンクリックでコピーできます")
                    st.code(prompt_body.strip(), language="markdown")
                    
                else:
                    error_msg = response_data.get("error", {}).get("message", "不明なエラー")
                    st.error(f"Gemini APIエラー: {error_msg}")
            except Exception as e:
                st.error(f"通信中にエラーが発生しました: {str(e)}")