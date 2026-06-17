# Create_Prompt

[cite_start]簡単な指示を入力するだけで、構造化された高品質なGemini用プロンプトを自動生成するStreamlitアプリケーションです [cite: 13]。

[cite_start]ユーザーの曖昧な指示から意図を最大限に引き出し、Geminiが最も理解しやすい「深層指示（Structured Prompting）」の形式へと最適化します [cite: 16]。

## ✨ 特徴

- [cite_start]**モデルの一覧を動的取得**: Gemini APIから利用可能なモデルを自動取得し、画面上で動的に切り替えることができます [cite: 13, 14]。
- [cite_start]**高度なメタプロンプト**: 生成されるプロンプトには、Role（役割）、Context（背景・目的）、Task（具体的な指示）、Constraints（制約・条件）、Output Format（出力形式）の5大要素が自動的に組み込まれます [cite: 16]。
- [cite_start]**ワンクリックコピー**: 生成されたプロンプトは、Streamlitの `st.code` 機能により、画面上の枠からワンクリックで簡単にクリップボードへコピー可能です [cite: 18]。

## 🛠️ 必要条件

- Python 3.8 以上
- [cite_start]Gemini API キー [cite: 13]

## 🚀 セットアップ

1. **リポジトリのクローン**
```bash
git clone [https://github.com/SAK-SAN/Create_Prompt.git](https://github.com/SAK-SAN/Create_Prompt.git)
cd Create_Prompt
```
2. **依存ライブラリのインストール**
```bash
pip install -r requirements.txt
```
## 🔑 環境変数の設定

[cite_start]アプリケーションを実行するには、GeminiのAPIキーが必要です [cite: 13][cite_start]。環境に合わせて以下のいずれかの方法で設定してください [cite: 13]。

### ローカル環境の場合
[cite_start]プロジェクトのルートディレクトリに `.env` ファイルを作成し、以下のようにAPIキーを記述します [cite: 13]。
```text
GEMINI_API_KEY=your_gemini_api_key_here
```
### Streamlit Cloud の場合
[cite_start]デプロイ先管理画面の **Secrets** に、以下のように登録してください [cite: 13]。
```text
GEMINI_API_KEY = "your_gemini_api_key_here"
```
## 🏃‍♂️ 起動方法

以下のコマンドを実行して、ローカルサーバーを起動します。
```bash
streamlit run app.py
```
起動後、ブラウザで `http://localhost:8501` に自動アクセスされます。

## 📁 ディレクトリ構成
```text
Create_Prompt/
├── .gitignore           # 不要なファイルや環境変数の除外設定
├── app.py               # アプリケーションのメインソースコード
└── requirements.txt     # 依存パッケージ（streamlit, requests）
```
