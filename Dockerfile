FROM python:3.11-slim
WORKDIR /app
COPY pyproject.toml .
RUN pip install --no-cache-dir .
COPY . .
EXPOSE 8000 8501
CMD ["uvicorn", "smartcity.main:app", "--host", "0.0.0.0", "--port", "8000"]
