FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1 MODBUS_BIND=0.0.0.0 MODBUS_PORT=502
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY testbed/ ./testbed/
CMD ["python", "testbed/first_server.py"]