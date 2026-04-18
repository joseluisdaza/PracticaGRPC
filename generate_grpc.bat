@echo off
REM Script to generate gRPC code from proto file (Windows)

echo Generating gRPC code from twitter.proto...

python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. twitter.proto

echo.
echo Generated files:
echo   - twitter_pb2.py
echo   - twitter_pb2_grpc.py
echo.
echo You can now run the server with: python server.py
