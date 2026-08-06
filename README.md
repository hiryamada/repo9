# 天気予報API

## 概要

FastAPI を使用した簡単な天気予報APIです。地域名を指定すると、その地域の天気（晴れ、曇り、雨、雪、霧）と最低気温・最高気温をランダムに生成して返します。

## 実行の方法

1. 依存パッケージのインストール:
   ```bash
   pip install -r requirements.txt
   ```

2. サーバーの起動:
   ```bash
   uvicorn src.main:app --reload
   ```

3. APIのアクセス例:
   ```bash
   curl http://localhost:8000/weather/東京
   ```

   レスポンス例:
   ```json
   {
     "region": "東京",
     "weather": "晴れ",
     "min_temp": 15,
     "max_temp": 28
   }
   ```

   ブラウザで `http://localhost:8000/docs` を開くと、Swagger UI でAPIを試すこともできます。

## テストの方法

1. 依存パッケージのインストール（未実施の場合）:
   ```bash
   pip install -r requirements.txt
   ```

2. テストの実行:
   ```bash
   pytest tests/
   ```