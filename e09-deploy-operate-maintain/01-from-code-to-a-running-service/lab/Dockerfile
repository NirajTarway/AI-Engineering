FROM python:3.13-slim
WORKDIR /app
COPY service.py serve.py fakellm.py ./
# inside a container the service must listen on all interfaces
ENV HOST=0.0.0.0 PORT=8080
# not the administrator; the settings and the key arrive when the container starts
USER 10001
EXPOSE 8080
CMD ["python", "serve.py"]
