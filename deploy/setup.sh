#!/bin/bash
# Xserver VPS セットアップスクリプト
# 使い方: sudo bash setup.sh

set -e

APP_DIR="/opt/beti"

echo "=== Beti LINE Bot セットアップ ==="

# システム更新
apt update && apt upgrade -y

# 必要パッケージ
apt install -y python3 python3-venv python3-pip nginx certbot python3-certbot-nginx

# アプリディレクトリ作成
mkdir -p $APP_DIR
echo "プロジェクトファイルを $APP_DIR にコピーしてください"
echo "例: scp -r ./* user@your-server:$APP_DIR/"

# Python仮想環境
cd $APP_DIR
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# .env ファイル作成
if [ ! -f "$APP_DIR/.env" ]; then
    cp .env.example .env
    echo ""
    echo ">>> .env ファイルを編集してAPIキーを設定してください <<<"
    echo ">>> nano $APP_DIR/.env <<<"
    echo ""
fi

# systemd サービス登録
cp deploy/beti-bot.service /etc/systemd/system/
systemctl daemon-reload
systemctl enable beti-bot
systemctl start beti-bot

# nginx設定
cp deploy/nginx.conf /etc/nginx/sites-available/beti
ln -sf /etc/nginx/sites-available/beti /etc/nginx/sites-enabled/
nginx -t && systemctl reload nginx

echo ""
echo "=== セットアップ完了 ==="
echo "1. .env ファイルを編集: nano $APP_DIR/.env"
echo "2. nginx設定のドメインを変更: nano /etc/nginx/sites-available/beti"
echo "3. SSL証明書取得: sudo certbot --nginx -d your-domain.com"
echo "4. LINE DevelopersでWebhook URLを設定: https://your-domain.com/callback"
echo "5. サービス再起動: sudo systemctl restart beti-bot"
