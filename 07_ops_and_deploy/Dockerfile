FROM python:3.12-slim
WORKDIR /app
COPY 03_backend_fastapi/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
COPY 03_backend_fastapi ./app
EXPOSE 8080
CMD ["uvicorn", "app.app_main:app", "--host", "0.0.0.0", "--port", "8080"]
