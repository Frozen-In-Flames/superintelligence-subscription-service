FROM python:3.12-slim
WORKDIR /app
COPY service ./service
EXPOSE 8080
CMD ["python3","-m","service.server"]
