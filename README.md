# replaydb-api-python

Python-gRPC-Client für [replaydb](https://github.com/replay-db/replaydb) —
generiert mit `grpcio-tools` aus [`proto/replaydb.proto`](proto/replaydb.proto).

## Installation

```sh
pip install replaydb-api
```

## Verwendung

```python
import json
import uuid
import grpc
from replaydb import replaydb_pb2, replaydb_pb2_grpc

channel = grpc.insecure_channel("localhost:50051")
stub = replaydb_pb2_grpc.ReplayDBStub(channel)

# Events an einen Stream anfügen
response = stub.Append(replaydb_pb2.AppendRequest(appends=[
    replaydb_pb2.StreamAppend(
        stream="user-123",
        expected_kind=replaydb_pb2.ExpectedVersionKind.ANY,
        events=[
            replaydb_pb2.NewEvent(
                event_id=uuid.uuid4().bytes,
                event_type="user.registered.v1",
                payload=json.dumps({"name": "Ada"}).encode(),
            ),
        ],
    ),
]))
print("committet bis global_seq", response.last_global_seq)

# Stream lesen (server-streaming)
for page in stub.ReadStream(replaydb_pb2.ReadStreamRequest(stream="user-123")):
    for ev in page.events:
        print(ev.stream_version, ev.event_type)
```

## Umfang

Das Paket exportiert `ReplayDBStub` (via `replaydb_pb2_grpc`) sowie alle
Message-Typen der replaydb-gRPC-API: Event-Store (Append/ReadStream/ReadAll),
das bidirektionale Subscribe-Protokoll, Named Subscriptions mit Checkpoints,
WASM-Projektionen, Read-Model-Query, Snapshots und Admin (ServerStats,
Backup/Restore, ListStreams).

## Regenerieren

Die Stubs werden beim Release des Hauptrepos automatisch neu generiert, wenn
sich `replaydb.proto` geändert hat (Workflow `SDK-Sync` im
[Hauptrepo](https://github.com/replay-db/replaydb)). Die Generator-Logik liegt
zentral im Hauptrepo (`scripts/generate-sdks.sh`), nicht in diesem Repo.
Manuell aus einem Hauptrepo-Checkout:

```sh
pip install grpcio-tools
bash scripts/generate-sdks.sh generate python <pfad-zu-diesem-checkout>
```

## Versionierung

Dieses Paket folgt der API-Version des Servers (0.1.0).
