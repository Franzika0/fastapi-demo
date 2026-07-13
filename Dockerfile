FROM python:3.12-slim

# 設定工作目錄
WORKDIR /app

# 先複製 requirements
COPY requirements.txt .

# 安裝套件
RUN pip install --no-cache-dir -r requirements.txt

# 複製程式
COPY . .

# 對外開放 8000 Port
EXPOSE 8000

# 啟動 FastAPI
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]