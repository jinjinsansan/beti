# Beti Community LINE Bot

BetiコミュニティのAIアシスタントLINE BOTです。  
会員からの問い合わせにClaude AIが親切丁寧に対応します。

## 構成

```
beti/
├── app/
│   ├── main.py          # FastAPIサーバー（エントリーポイント）
│   ├── config.py         # 環境変数の読み込み
│   ├── line_handler.py   # LINE Webhook処理
│   └── agent.py          # Claude AIエージェント
├── knowledge/
│   └── faq.txt           # ナレッジベース（FAQ・情報）
├── deploy/
│   ├── setup.sh          # VPSセットアップスクリプト
│   ├── beti-bot.service  # systemdサービスファイル
│   └── nginx.conf        # nginx設定
├── .env.example          # 環境変数テンプレート
├── requirements.txt      # Python依存関係
└── README.md
```

## セットアップ手順

### 1. 事前準備

- **LINE Developers** でMessaging APIチャネルを作成
  - https://developers.line.biz/
  - チャネルシークレットとチャネルアクセストークンを取得
- **Anthropic** でAPIキーを取得
  - https://console.anthropic.com/

### 2. ローカル開発

```bash
# 仮想環境作成
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 依存関係インストール
pip install -r requirements.txt

# 環境変数設定
cp .env.example .env
# .env を編集してAPIキーを設定

# サーバー起動
python -m app.main
```

### 3. Xserver VPSデプロイ

```bash
# サーバーにファイルをアップロード
scp -r ./* user@your-server:/opt/beti/

# サーバーでセットアップ実行
ssh user@your-server
sudo bash /opt/beti/deploy/setup.sh
```

### 4. LINE Webhook設定

1. LINE Developers Console でWebhook URLを設定:  
   `https://your-domain.com/callback`
2. Webhookの利用を「オン」に設定
3. 応答メッセージを「オフ」に設定

## ナレッジベースの更新

`knowledge/` ディレクトリ内の `.txt` ファイルを編集・追加することで、  
AIの回答に使われる情報を更新できます。

```bash
# ファイル編集後、サービスを再起動
sudo systemctl restart beti-bot
```

## 運用コマンド

```bash
# ステータス確認
sudo systemctl status beti-bot

# ログ確認
sudo journalctl -u beti-bot -f

# 再起動
sudo systemctl restart beti-bot
```
