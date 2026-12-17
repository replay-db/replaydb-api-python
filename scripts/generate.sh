#!/usr/bin/env bash
# Regeneriert src/replaydb/replaydb_pb2*.py aus proto/replaydb.proto.
# Voraussetzungen: python3 mit grpcio-tools (pip install grpcio-tools).
set -euo pipefail
cd "$(dirname "$0")/.."

# Flat generierter Import (import replaydb_pb2) auf Paket-Layout umbiegen.
python3 -m grpc_tools.protoc \
  -I proto \
  --python_out=src/replaydb \
  --pyi_out=src/replaydb \
  --grpc_python_out=src/replaydb \
  replaydb.proto

sed -i.bak 's/^import replaydb_pb2 as replaydb__pb2$/from . import replaydb_pb2 as replaydb__pb2/' \
  src/replaydb/replaydb_pb2_grpc.py && rm -f src/replaydb/replaydb_pb2_grpc.py.bak
