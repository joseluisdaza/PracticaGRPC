FROM python:3.11-slim

WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Generate gRPC code from proto file
RUN python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. twitter.proto

# Expose the gRPC port
EXPOSE 50051

# Run the server
CMD ["python", "server.py"]
