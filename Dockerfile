FROM python:3.15-slim
WORKDIR /srv
COPY app ./app
EXPOSE 8000
CMD ["python", "-m", "app.main"]
