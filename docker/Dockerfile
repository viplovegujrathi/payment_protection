FROM python:3.11-slim
WORKDIR /app
COPY . /app
ENV PYTHONUNBUFFERED=1
RUN pip install --no-cache-dir -r requirements.txt
EXPOSE 8000
ENV PYTHONPATH=/app/src
CMD ["uvicorn", "app.api.server:app", "--host", "0.0.0.0", "--port", "8000"]