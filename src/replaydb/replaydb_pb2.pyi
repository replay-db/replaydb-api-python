from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ExpectedVersionKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ANY: _ClassVar[ExpectedVersionKind]
    NO_STREAM: _ClassVar[ExpectedVersionKind]
    EXACT: _ClassVar[ExpectedVersionKind]

class ReadDirection(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FORWARDS: _ClassVar[ReadDirection]
    BACKWARDS: _ClassVar[ReadDirection]

class AckMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AUTO: _ClassVar[AckMode]
    EXPLICIT: _ClassVar[AckMode]

class NackAction(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RETRY: _ClassVar[NackAction]
    PARK: _ClassVar[NackAction]

class DispatchStrategy(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BY_STREAM: _ClassVar[DispatchStrategy]
    ROUND_ROBIN: _ClassVar[DispatchStrategy]

class DeliveryMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RAW: _ClassVar[DeliveryMode]
    CE_JSON: _ClassVar[DeliveryMode]
    CE_PROTO: _ClassVar[DeliveryMode]

class FsyncLevel(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ALWAYS: _ClassVar[FsyncLevel]

class ProjectionStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RUNNING: _ClassVar[ProjectionStatus]
    STOPPED: _ClassVar[ProjectionStatus]
    FAILED: _ClassVar[ProjectionStatus]
ANY: ExpectedVersionKind
NO_STREAM: ExpectedVersionKind
EXACT: ExpectedVersionKind
FORWARDS: ReadDirection
BACKWARDS: ReadDirection
AUTO: AckMode
EXPLICIT: AckMode
RETRY: NackAction
PARK: NackAction
BY_STREAM: DispatchStrategy
ROUND_ROBIN: DispatchStrategy
RAW: DeliveryMode
CE_JSON: DeliveryMode
CE_PROTO: DeliveryMode
ALWAYS: FsyncLevel
RUNNING: ProjectionStatus
STOPPED: ProjectionStatus
FAILED: ProjectionStatus

class NewEvent(_message.Message):
    __slots__ = ("event_id", "event_type", "metadata", "payload")
    class MetadataEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: bytes
        def __init__(self, key: _Optional[str] = ..., value: _Optional[bytes] = ...) -> None: ...
    EVENT_ID_FIELD_NUMBER: _ClassVar[int]
    EVENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    METADATA_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    event_id: bytes
    event_type: str
    metadata: _containers.ScalarMap[str, bytes]
    payload: bytes
    def __init__(self, event_id: _Optional[bytes] = ..., event_type: _Optional[str] = ..., metadata: _Optional[_Mapping[str, bytes]] = ..., payload: _Optional[bytes] = ...) -> None: ...

class StreamAppend(_message.Message):
    __slots__ = ("stream", "expected_kind", "expected_version", "events")
    STREAM_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_KIND_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_VERSION_FIELD_NUMBER: _ClassVar[int]
    EVENTS_FIELD_NUMBER: _ClassVar[int]
    stream: str
    expected_kind: ExpectedVersionKind
    expected_version: int
    events: _containers.RepeatedCompositeFieldContainer[NewEvent]
    def __init__(self, stream: _Optional[str] = ..., expected_kind: _Optional[_Union[ExpectedVersionKind, str]] = ..., expected_version: _Optional[int] = ..., events: _Optional[_Iterable[_Union[NewEvent, _Mapping]]] = ...) -> None: ...

class AppendRequest(_message.Message):
    __slots__ = ("appends",)
    APPENDS_FIELD_NUMBER: _ClassVar[int]
    appends: _containers.RepeatedCompositeFieldContainer[StreamAppend]
    def __init__(self, appends: _Optional[_Iterable[_Union[StreamAppend, _Mapping]]] = ...) -> None: ...

class RecordedEvent(_message.Message):
    __slots__ = ("global_seq", "commit_ts", "stream", "stream_version", "event_id", "event_type", "metadata", "payload")
    class MetadataEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: bytes
        def __init__(self, key: _Optional[str] = ..., value: _Optional[bytes] = ...) -> None: ...
    GLOBAL_SEQ_FIELD_NUMBER: _ClassVar[int]
    COMMIT_TS_FIELD_NUMBER: _ClassVar[int]
    STREAM_FIELD_NUMBER: _ClassVar[int]
    STREAM_VERSION_FIELD_NUMBER: _ClassVar[int]
    EVENT_ID_FIELD_NUMBER: _ClassVar[int]
    EVENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    METADATA_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    global_seq: int
    commit_ts: int
    stream: str
    stream_version: int
    event_id: bytes
    event_type: str
    metadata: _containers.ScalarMap[str, bytes]
    payload: bytes
    def __init__(self, global_seq: _Optional[int] = ..., commit_ts: _Optional[int] = ..., stream: _Optional[str] = ..., stream_version: _Optional[int] = ..., event_id: _Optional[bytes] = ..., event_type: _Optional[str] = ..., metadata: _Optional[_Mapping[str, bytes]] = ..., payload: _Optional[bytes] = ...) -> None: ...

class AppendResponse(_message.Message):
    __slots__ = ("events", "first_global_seq", "last_global_seq", "commit_ts")
    EVENTS_FIELD_NUMBER: _ClassVar[int]
    FIRST_GLOBAL_SEQ_FIELD_NUMBER: _ClassVar[int]
    LAST_GLOBAL_SEQ_FIELD_NUMBER: _ClassVar[int]
    COMMIT_TS_FIELD_NUMBER: _ClassVar[int]
    events: _containers.RepeatedCompositeFieldContainer[RecordedEvent]
    first_global_seq: int
    last_global_seq: int
    commit_ts: int
    def __init__(self, events: _Optional[_Iterable[_Union[RecordedEvent, _Mapping]]] = ..., first_global_seq: _Optional[int] = ..., last_global_seq: _Optional[int] = ..., commit_ts: _Optional[int] = ...) -> None: ...

class ReadStreamRequest(_message.Message):
    __slots__ = ("stream", "from_version", "max", "direction")
    STREAM_FIELD_NUMBER: _ClassVar[int]
    FROM_VERSION_FIELD_NUMBER: _ClassVar[int]
    MAX_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    stream: str
    from_version: int
    max: int
    direction: ReadDirection
    def __init__(self, stream: _Optional[str] = ..., from_version: _Optional[int] = ..., max: _Optional[int] = ..., direction: _Optional[_Union[ReadDirection, str]] = ...) -> None: ...

class ReadAllRequest(_message.Message):
    __slots__ = ("from_seq", "max", "direction")
    FROM_SEQ_FIELD_NUMBER: _ClassVar[int]
    MAX_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    from_seq: int
    max: int
    direction: ReadDirection
    def __init__(self, from_seq: _Optional[int] = ..., max: _Optional[int] = ..., direction: _Optional[_Union[ReadDirection, str]] = ...) -> None: ...

class ReadResult(_message.Message):
    __slots__ = ("events",)
    EVENTS_FIELD_NUMBER: _ClassVar[int]
    events: _containers.RepeatedCompositeFieldContainer[RecordedEvent]
    def __init__(self, events: _Optional[_Iterable[_Union[RecordedEvent, _Mapping]]] = ...) -> None: ...

class SubscriptionFilter(_message.Message):
    __slots__ = ("event_types", "event_type_prefixes", "stream_prefix", "source_prefix", "subject", "time_from", "time_to")
    EVENT_TYPES_FIELD_NUMBER: _ClassVar[int]
    EVENT_TYPE_PREFIXES_FIELD_NUMBER: _ClassVar[int]
    STREAM_PREFIX_FIELD_NUMBER: _ClassVar[int]
    SOURCE_PREFIX_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_FIELD_NUMBER: _ClassVar[int]
    TIME_FROM_FIELD_NUMBER: _ClassVar[int]
    TIME_TO_FIELD_NUMBER: _ClassVar[int]
    event_types: _containers.RepeatedScalarFieldContainer[str]
    event_type_prefixes: _containers.RepeatedScalarFieldContainer[str]
    stream_prefix: str
    source_prefix: str
    subject: str
    time_from: str
    time_to: str
    def __init__(self, event_types: _Optional[_Iterable[str]] = ..., event_type_prefixes: _Optional[_Iterable[str]] = ..., stream_prefix: _Optional[str] = ..., source_prefix: _Optional[str] = ..., subject: _Optional[str] = ..., time_from: _Optional[str] = ..., time_to: _Optional[str] = ...) -> None: ...

class SubscribeStart(_message.Message):
    __slots__ = ("name", "start_seq", "ack_mode", "filter", "group", "delivery")
    NAME_FIELD_NUMBER: _ClassVar[int]
    START_SEQ_FIELD_NUMBER: _ClassVar[int]
    ACK_MODE_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    GROUP_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_FIELD_NUMBER: _ClassVar[int]
    name: str
    start_seq: int
    ack_mode: AckMode
    filter: SubscriptionFilter
    group: GroupConfig
    delivery: DeliveryMode
    def __init__(self, name: _Optional[str] = ..., start_seq: _Optional[int] = ..., ack_mode: _Optional[_Union[AckMode, str]] = ..., filter: _Optional[_Union[SubscriptionFilter, _Mapping]] = ..., group: _Optional[_Union[GroupConfig, _Mapping]] = ..., delivery: _Optional[_Union[DeliveryMode, str]] = ...) -> None: ...

class SubControl(_message.Message):
    __slots__ = ("credits", "ack", "nack")
    CREDITS_FIELD_NUMBER: _ClassVar[int]
    ACK_FIELD_NUMBER: _ClassVar[int]
    NACK_FIELD_NUMBER: _ClassVar[int]
    credits: int
    ack: int
    nack: Nack
    def __init__(self, credits: _Optional[int] = ..., ack: _Optional[int] = ..., nack: _Optional[_Union[Nack, _Mapping]] = ...) -> None: ...

class Nack(_message.Message):
    __slots__ = ("seq", "action")
    SEQ_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    seq: int
    action: NackAction
    def __init__(self, seq: _Optional[int] = ..., action: _Optional[_Union[NackAction, str]] = ...) -> None: ...

class SubscribeRequest(_message.Message):
    __slots__ = ("start", "control")
    START_FIELD_NUMBER: _ClassVar[int]
    CONTROL_FIELD_NUMBER: _ClassVar[int]
    start: SubscribeStart
    control: SubControl
    def __init__(self, start: _Optional[_Union[SubscribeStart, _Mapping]] = ..., control: _Optional[_Union[SubControl, _Mapping]] = ...) -> None: ...

class GroupConfig(_message.Message):
    __slots__ = ("enabled", "strategy", "max_deliver_count", "retry_delay_ms", "ack_timeout_ms")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    STRATEGY_FIELD_NUMBER: _ClassVar[int]
    MAX_DELIVER_COUNT_FIELD_NUMBER: _ClassVar[int]
    RETRY_DELAY_MS_FIELD_NUMBER: _ClassVar[int]
    ACK_TIMEOUT_MS_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    strategy: DispatchStrategy
    max_deliver_count: int
    retry_delay_ms: int
    ack_timeout_ms: int
    def __init__(self, enabled: _Optional[bool] = ..., strategy: _Optional[_Union[DispatchStrategy, str]] = ..., max_deliver_count: _Optional[int] = ..., retry_delay_ms: _Optional[int] = ..., ack_timeout_ms: _Optional[int] = ...) -> None: ...

class CloudEvent(_message.Message):
    __slots__ = ("id", "source", "specversion", "type", "subject", "time", "datacontenttype", "dataschema", "data", "extensions")
    class ExtensionsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: bytes
        def __init__(self, key: _Optional[str] = ..., value: _Optional[bytes] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    SPECVERSION_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_FIELD_NUMBER: _ClassVar[int]
    TIME_FIELD_NUMBER: _ClassVar[int]
    DATACONTENTTYPE_FIELD_NUMBER: _ClassVar[int]
    DATASCHEMA_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    EXTENSIONS_FIELD_NUMBER: _ClassVar[int]
    id: str
    source: str
    specversion: str
    type: str
    subject: str
    time: str
    datacontenttype: str
    dataschema: str
    data: bytes
    extensions: _containers.ScalarMap[str, bytes]
    def __init__(self, id: _Optional[str] = ..., source: _Optional[str] = ..., specversion: _Optional[str] = ..., type: _Optional[str] = ..., subject: _Optional[str] = ..., time: _Optional[str] = ..., datacontenttype: _Optional[str] = ..., dataschema: _Optional[str] = ..., data: _Optional[bytes] = ..., extensions: _Optional[_Mapping[str, bytes]] = ...) -> None: ...

class EventBatch(_message.Message):
    __slots__ = ("events", "ce_events")
    EVENTS_FIELD_NUMBER: _ClassVar[int]
    CE_EVENTS_FIELD_NUMBER: _ClassVar[int]
    events: _containers.RepeatedCompositeFieldContainer[RecordedEvent]
    ce_events: _containers.RepeatedCompositeFieldContainer[CeEvent]
    def __init__(self, events: _Optional[_Iterable[_Union[RecordedEvent, _Mapping]]] = ..., ce_events: _Optional[_Iterable[_Union[CeEvent, _Mapping]]] = ...) -> None: ...

class CeEvent(_message.Message):
    __slots__ = ("global_seq", "stream", "stream_version", "commit_ts", "proto_form", "json_form")
    GLOBAL_SEQ_FIELD_NUMBER: _ClassVar[int]
    STREAM_FIELD_NUMBER: _ClassVar[int]
    STREAM_VERSION_FIELD_NUMBER: _ClassVar[int]
    COMMIT_TS_FIELD_NUMBER: _ClassVar[int]
    PROTO_FORM_FIELD_NUMBER: _ClassVar[int]
    JSON_FORM_FIELD_NUMBER: _ClassVar[int]
    global_seq: int
    stream: str
    stream_version: int
    commit_ts: int
    proto_form: CloudEvent
    json_form: bytes
    def __init__(self, global_seq: _Optional[int] = ..., stream: _Optional[str] = ..., stream_version: _Optional[int] = ..., commit_ts: _Optional[int] = ..., proto_form: _Optional[_Union[CloudEvent, _Mapping]] = ..., json_form: _Optional[bytes] = ...) -> None: ...

class LiveMarker(_message.Message):
    __slots__ = ("at_seq",)
    AT_SEQ_FIELD_NUMBER: _ClassVar[int]
    at_seq: int
    def __init__(self, at_seq: _Optional[int] = ...) -> None: ...

class Heartbeat(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CheckpointConfirmed(_message.Message):
    __slots__ = ("checkpoint",)
    CHECKPOINT_FIELD_NUMBER: _ClassVar[int]
    checkpoint: int
    def __init__(self, checkpoint: _Optional[int] = ...) -> None: ...

class Terminated(_message.Message):
    __slots__ = ("reason", "detail")
    REASON_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    reason: str
    detail: ErrorDetail
    def __init__(self, reason: _Optional[str] = ..., detail: _Optional[_Union[ErrorDetail, _Mapping]] = ...) -> None: ...

class SubMessage(_message.Message):
    __slots__ = ("events", "live_marker", "heartbeat", "checkpoint_confirmed", "terminated")
    EVENTS_FIELD_NUMBER: _ClassVar[int]
    LIVE_MARKER_FIELD_NUMBER: _ClassVar[int]
    HEARTBEAT_FIELD_NUMBER: _ClassVar[int]
    CHECKPOINT_CONFIRMED_FIELD_NUMBER: _ClassVar[int]
    TERMINATED_FIELD_NUMBER: _ClassVar[int]
    events: EventBatch
    live_marker: LiveMarker
    heartbeat: Heartbeat
    checkpoint_confirmed: CheckpointConfirmed
    terminated: Terminated
    def __init__(self, events: _Optional[_Union[EventBatch, _Mapping]] = ..., live_marker: _Optional[_Union[LiveMarker, _Mapping]] = ..., heartbeat: _Optional[_Union[Heartbeat, _Mapping]] = ..., checkpoint_confirmed: _Optional[_Union[CheckpointConfirmed, _Mapping]] = ..., terminated: _Optional[_Union[Terminated, _Mapping]] = ...) -> None: ...

class WrongExpectedVersionDetail(_message.Message):
    __slots__ = ("stream", "expected_kind", "expected_version", "stream_exists", "actual_version")
    STREAM_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_KIND_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_VERSION_FIELD_NUMBER: _ClassVar[int]
    STREAM_EXISTS_FIELD_NUMBER: _ClassVar[int]
    ACTUAL_VERSION_FIELD_NUMBER: _ClassVar[int]
    stream: str
    expected_kind: ExpectedVersionKind
    expected_version: int
    stream_exists: bool
    actual_version: int
    def __init__(self, stream: _Optional[str] = ..., expected_kind: _Optional[_Union[ExpectedVersionKind, str]] = ..., expected_version: _Optional[int] = ..., stream_exists: _Optional[bool] = ..., actual_version: _Optional[int] = ...) -> None: ...

class UniqueViolationDetail(_message.Message):
    __slots__ = ("field", "value", "owner_stream", "owner_seq")
    FIELD_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    OWNER_STREAM_FIELD_NUMBER: _ClassVar[int]
    OWNER_SEQ_FIELD_NUMBER: _ClassVar[int]
    field: str
    value: str
    owner_stream: str
    owner_seq: int
    def __init__(self, field: _Optional[str] = ..., value: _Optional[str] = ..., owner_stream: _Optional[str] = ..., owner_seq: _Optional[int] = ...) -> None: ...

class ProjectionStatusDetail(_message.Message):
    __slots__ = ("name", "checkpoint", "status", "error")
    NAME_FIELD_NUMBER: _ClassVar[int]
    CHECKPOINT_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    name: str
    checkpoint: int
    status: ProjectionStatus
    error: str
    def __init__(self, name: _Optional[str] = ..., checkpoint: _Optional[int] = ..., status: _Optional[_Union[ProjectionStatus, str]] = ..., error: _Optional[str] = ...) -> None: ...

class AuthErrorDetail(_message.Message):
    __slots__ = ("reason",)
    REASON_FIELD_NUMBER: _ClassVar[int]
    reason: str
    def __init__(self, reason: _Optional[str] = ...) -> None: ...

class BackupErrorDetail(_message.Message):
    __slots__ = ("reason",)
    REASON_FIELD_NUMBER: _ClassVar[int]
    reason: str
    def __init__(self, reason: _Optional[str] = ...) -> None: ...

class SecretErrorDetail(_message.Message):
    __slots__ = ("reason",)
    REASON_FIELD_NUMBER: _ClassVar[int]
    reason: str
    def __init__(self, reason: _Optional[str] = ...) -> None: ...

class ErrorDetail(_message.Message):
    __slots__ = ("wrong_expected_version", "unique_violation", "projection_status", "auth_error", "backup_error", "secret_error")
    WRONG_EXPECTED_VERSION_FIELD_NUMBER: _ClassVar[int]
    UNIQUE_VIOLATION_FIELD_NUMBER: _ClassVar[int]
    PROJECTION_STATUS_FIELD_NUMBER: _ClassVar[int]
    AUTH_ERROR_FIELD_NUMBER: _ClassVar[int]
    BACKUP_ERROR_FIELD_NUMBER: _ClassVar[int]
    SECRET_ERROR_FIELD_NUMBER: _ClassVar[int]
    wrong_expected_version: WrongExpectedVersionDetail
    unique_violation: UniqueViolationDetail
    projection_status: ProjectionStatusDetail
    auth_error: AuthErrorDetail
    backup_error: BackupErrorDetail
    secret_error: SecretErrorDetail
    def __init__(self, wrong_expected_version: _Optional[_Union[WrongExpectedVersionDetail, _Mapping]] = ..., unique_violation: _Optional[_Union[UniqueViolationDetail, _Mapping]] = ..., projection_status: _Optional[_Union[ProjectionStatusDetail, _Mapping]] = ..., auth_error: _Optional[_Union[AuthErrorDetail, _Mapping]] = ..., backup_error: _Optional[_Union[BackupErrorDetail, _Mapping]] = ..., secret_error: _Optional[_Union[SecretErrorDetail, _Mapping]] = ...) -> None: ...

class PutSecretRequest(_message.Message):
    __slots__ = ("subject", "value", "secret_id")
    SUBJECT_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    SECRET_ID_FIELD_NUMBER: _ClassVar[int]
    subject: str
    value: bytes
    secret_id: bytes
    def __init__(self, subject: _Optional[str] = ..., value: _Optional[bytes] = ..., secret_id: _Optional[bytes] = ...) -> None: ...

class PutSecretResponse(_message.Message):
    __slots__ = ("secret_id", "version")
    SECRET_ID_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    secret_id: bytes
    version: int
    def __init__(self, secret_id: _Optional[bytes] = ..., version: _Optional[int] = ...) -> None: ...

class GetSecretRequest(_message.Message):
    __slots__ = ("secret_id", "version")
    SECRET_ID_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    secret_id: bytes
    version: int
    def __init__(self, secret_id: _Optional[bytes] = ..., version: _Optional[int] = ...) -> None: ...

class GetSecretResponse(_message.Message):
    __slots__ = ("value", "subject")
    VALUE_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    subject: str
    def __init__(self, value: _Optional[bytes] = ..., subject: _Optional[str] = ...) -> None: ...

class EraseSecretRequest(_message.Message):
    __slots__ = ("secret_id", "version")
    SECRET_ID_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    secret_id: bytes
    version: int
    def __init__(self, secret_id: _Optional[bytes] = ..., version: _Optional[int] = ...) -> None: ...

class EraseSecretResponse(_message.Message):
    __slots__ = ("erased",)
    ERASED_FIELD_NUMBER: _ClassVar[int]
    erased: bool
    def __init__(self, erased: _Optional[bool] = ...) -> None: ...

class EraseSubjectRequest(_message.Message):
    __slots__ = ("subject",)
    SUBJECT_FIELD_NUMBER: _ClassVar[int]
    subject: str
    def __init__(self, subject: _Optional[str] = ...) -> None: ...

class EraseSubjectResponse(_message.Message):
    __slots__ = ("erased_secrets",)
    ERASED_SECRETS_FIELD_NUMBER: _ClassVar[int]
    erased_secrets: int
    def __init__(self, erased_secrets: _Optional[int] = ...) -> None: ...

class GetStreamInfoRequest(_message.Message):
    __slots__ = ("stream",)
    STREAM_FIELD_NUMBER: _ClassVar[int]
    stream: str
    def __init__(self, stream: _Optional[str] = ...) -> None: ...

class StreamMetadata(_message.Message):
    __slots__ = ("fsync", "ce_strict", "unique_fields")
    FSYNC_FIELD_NUMBER: _ClassVar[int]
    CE_STRICT_FIELD_NUMBER: _ClassVar[int]
    UNIQUE_FIELDS_FIELD_NUMBER: _ClassVar[int]
    fsync: FsyncLevel
    ce_strict: bool
    unique_fields: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, fsync: _Optional[_Union[FsyncLevel, str]] = ..., ce_strict: _Optional[bool] = ..., unique_fields: _Optional[_Iterable[str]] = ...) -> None: ...

class StreamInfo(_message.Message):
    __slots__ = ("stream", "exists", "last_version", "last_global_seq", "metadata")
    STREAM_FIELD_NUMBER: _ClassVar[int]
    EXISTS_FIELD_NUMBER: _ClassVar[int]
    LAST_VERSION_FIELD_NUMBER: _ClassVar[int]
    LAST_GLOBAL_SEQ_FIELD_NUMBER: _ClassVar[int]
    METADATA_FIELD_NUMBER: _ClassVar[int]
    stream: str
    exists: bool
    last_version: int
    last_global_seq: int
    metadata: StreamMetadata
    def __init__(self, stream: _Optional[str] = ..., exists: _Optional[bool] = ..., last_version: _Optional[int] = ..., last_global_seq: _Optional[int] = ..., metadata: _Optional[_Union[StreamMetadata, _Mapping]] = ...) -> None: ...

class SetStreamMetadataRequest(_message.Message):
    __slots__ = ("stream", "metadata")
    STREAM_FIELD_NUMBER: _ClassVar[int]
    METADATA_FIELD_NUMBER: _ClassVar[int]
    stream: str
    metadata: StreamMetadata
    def __init__(self, stream: _Optional[str] = ..., metadata: _Optional[_Union[StreamMetadata, _Mapping]] = ...) -> None: ...

class SubscriptionConfig(_message.Message):
    __slots__ = ("name", "start_seq", "ack_mode", "filter", "group", "delivery")
    NAME_FIELD_NUMBER: _ClassVar[int]
    START_SEQ_FIELD_NUMBER: _ClassVar[int]
    ACK_MODE_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    GROUP_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_FIELD_NUMBER: _ClassVar[int]
    name: str
    start_seq: int
    ack_mode: AckMode
    filter: SubscriptionFilter
    group: GroupConfig
    delivery: DeliveryMode
    def __init__(self, name: _Optional[str] = ..., start_seq: _Optional[int] = ..., ack_mode: _Optional[_Union[AckMode, str]] = ..., filter: _Optional[_Union[SubscriptionFilter, _Mapping]] = ..., group: _Optional[_Union[GroupConfig, _Mapping]] = ..., delivery: _Optional[_Union[DeliveryMode, str]] = ...) -> None: ...

class CreateSubscriptionRequest(_message.Message):
    __slots__ = ("config",)
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    config: SubscriptionConfig
    def __init__(self, config: _Optional[_Union[SubscriptionConfig, _Mapping]] = ...) -> None: ...

class UpdateSubscriptionRequest(_message.Message):
    __slots__ = ("name", "ack_mode", "filter", "group", "delivery")
    NAME_FIELD_NUMBER: _ClassVar[int]
    ACK_MODE_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    GROUP_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_FIELD_NUMBER: _ClassVar[int]
    name: str
    ack_mode: AckMode
    filter: SubscriptionFilter
    group: GroupConfig
    delivery: DeliveryMode
    def __init__(self, name: _Optional[str] = ..., ack_mode: _Optional[_Union[AckMode, str]] = ..., filter: _Optional[_Union[SubscriptionFilter, _Mapping]] = ..., group: _Optional[_Union[GroupConfig, _Mapping]] = ..., delivery: _Optional[_Union[DeliveryMode, str]] = ...) -> None: ...

class DeleteSubscriptionRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class DeleteSubscriptionResponse(_message.Message):
    __slots__ = ("deleted",)
    DELETED_FIELD_NUMBER: _ClassVar[int]
    deleted: bool
    def __init__(self, deleted: _Optional[bool] = ...) -> None: ...

class GetSubscriptionInfoRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class SubscriptionInfo(_message.Message):
    __slots__ = ("name", "checkpoint", "start_seq", "ack_mode", "filter", "group", "delivery", "active", "members", "dlq_count")
    NAME_FIELD_NUMBER: _ClassVar[int]
    CHECKPOINT_FIELD_NUMBER: _ClassVar[int]
    START_SEQ_FIELD_NUMBER: _ClassVar[int]
    ACK_MODE_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    GROUP_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    MEMBERS_FIELD_NUMBER: _ClassVar[int]
    DLQ_COUNT_FIELD_NUMBER: _ClassVar[int]
    name: str
    checkpoint: int
    start_seq: int
    ack_mode: AckMode
    filter: SubscriptionFilter
    group: GroupConfig
    delivery: DeliveryMode
    active: bool
    members: int
    dlq_count: int
    def __init__(self, name: _Optional[str] = ..., checkpoint: _Optional[int] = ..., start_seq: _Optional[int] = ..., ack_mode: _Optional[_Union[AckMode, str]] = ..., filter: _Optional[_Union[SubscriptionFilter, _Mapping]] = ..., group: _Optional[_Union[GroupConfig, _Mapping]] = ..., delivery: _Optional[_Union[DeliveryMode, str]] = ..., active: _Optional[bool] = ..., members: _Optional[int] = ..., dlq_count: _Optional[int] = ...) -> None: ...

class ResetSubscriptionRequest(_message.Message):
    __slots__ = ("name", "position")
    NAME_FIELD_NUMBER: _ClassVar[int]
    POSITION_FIELD_NUMBER: _ClassVar[int]
    name: str
    position: int
    def __init__(self, name: _Optional[str] = ..., position: _Optional[int] = ...) -> None: ...

class ReplayDeadLettersRequest(_message.Message):
    __slots__ = ("name", "seqs")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SEQS_FIELD_NUMBER: _ClassVar[int]
    name: str
    seqs: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, name: _Optional[str] = ..., seqs: _Optional[_Iterable[int]] = ...) -> None: ...

class ResolveDeadLettersRequest(_message.Message):
    __slots__ = ("name", "seqs")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SEQS_FIELD_NUMBER: _ClassVar[int]
    name: str
    seqs: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, name: _Optional[str] = ..., seqs: _Optional[_Iterable[int]] = ...) -> None: ...

class DeadLetterOpResponse(_message.Message):
    __slots__ = ("count", "remaining")
    COUNT_FIELD_NUMBER: _ClassVar[int]
    REMAINING_FIELD_NUMBER: _ClassVar[int]
    count: int
    remaining: int
    def __init__(self, count: _Optional[int] = ..., remaining: _Optional[int] = ...) -> None: ...

class ProjectionLimits(_message.Message):
    __slots__ = ("memory_bytes", "epoch_ticks", "writes_per_event", "max_key_bytes", "max_value_bytes")
    MEMORY_BYTES_FIELD_NUMBER: _ClassVar[int]
    EPOCH_TICKS_FIELD_NUMBER: _ClassVar[int]
    WRITES_PER_EVENT_FIELD_NUMBER: _ClassVar[int]
    MAX_KEY_BYTES_FIELD_NUMBER: _ClassVar[int]
    MAX_VALUE_BYTES_FIELD_NUMBER: _ClassVar[int]
    memory_bytes: int
    epoch_ticks: int
    writes_per_event: int
    max_key_bytes: int
    max_value_bytes: int
    def __init__(self, memory_bytes: _Optional[int] = ..., epoch_ticks: _Optional[int] = ..., writes_per_event: _Optional[int] = ..., max_key_bytes: _Optional[int] = ..., max_value_bytes: _Optional[int] = ...) -> None: ...

class CreateProjectionRequest(_message.Message):
    __slots__ = ("name", "wasm_bytes", "filter", "start_seq", "limits")
    NAME_FIELD_NUMBER: _ClassVar[int]
    WASM_BYTES_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    START_SEQ_FIELD_NUMBER: _ClassVar[int]
    LIMITS_FIELD_NUMBER: _ClassVar[int]
    name: str
    wasm_bytes: bytes
    filter: SubscriptionFilter
    start_seq: int
    limits: ProjectionLimits
    def __init__(self, name: _Optional[str] = ..., wasm_bytes: _Optional[bytes] = ..., filter: _Optional[_Union[SubscriptionFilter, _Mapping]] = ..., start_seq: _Optional[int] = ..., limits: _Optional[_Union[ProjectionLimits, _Mapping]] = ...) -> None: ...

class UpdateProjectionRequest(_message.Message):
    __slots__ = ("name", "wasm_bytes", "filter", "limits")
    NAME_FIELD_NUMBER: _ClassVar[int]
    WASM_BYTES_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    LIMITS_FIELD_NUMBER: _ClassVar[int]
    name: str
    wasm_bytes: bytes
    filter: SubscriptionFilter
    limits: ProjectionLimits
    def __init__(self, name: _Optional[str] = ..., wasm_bytes: _Optional[bytes] = ..., filter: _Optional[_Union[SubscriptionFilter, _Mapping]] = ..., limits: _Optional[_Union[ProjectionLimits, _Mapping]] = ...) -> None: ...

class DeleteProjectionRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class DeleteProjectionResponse(_message.Message):
    __slots__ = ("deleted",)
    DELETED_FIELD_NUMBER: _ClassVar[int]
    deleted: bool
    def __init__(self, deleted: _Optional[bool] = ...) -> None: ...

class StartProjectionRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class StopProjectionRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class ResetProjectionRequest(_message.Message):
    __slots__ = ("name", "to_seq")
    NAME_FIELD_NUMBER: _ClassVar[int]
    TO_SEQ_FIELD_NUMBER: _ClassVar[int]
    name: str
    to_seq: int
    def __init__(self, name: _Optional[str] = ..., to_seq: _Optional[int] = ...) -> None: ...

class GetProjectionInfoRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class ProjectionInfo(_message.Message):
    __slots__ = ("name", "status", "checkpoint", "lag", "wasm_sha256", "filter", "limits", "error", "events_processed", "events_failed", "start_seq", "update_in_progress", "update_error")
    NAME_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    CHECKPOINT_FIELD_NUMBER: _ClassVar[int]
    LAG_FIELD_NUMBER: _ClassVar[int]
    WASM_SHA256_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    LIMITS_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    EVENTS_PROCESSED_FIELD_NUMBER: _ClassVar[int]
    EVENTS_FAILED_FIELD_NUMBER: _ClassVar[int]
    START_SEQ_FIELD_NUMBER: _ClassVar[int]
    UPDATE_IN_PROGRESS_FIELD_NUMBER: _ClassVar[int]
    UPDATE_ERROR_FIELD_NUMBER: _ClassVar[int]
    name: str
    status: ProjectionStatus
    checkpoint: int
    lag: int
    wasm_sha256: str
    filter: SubscriptionFilter
    limits: ProjectionLimits
    error: str
    events_processed: int
    events_failed: int
    start_seq: int
    update_in_progress: bool
    update_error: str
    def __init__(self, name: _Optional[str] = ..., status: _Optional[_Union[ProjectionStatus, str]] = ..., checkpoint: _Optional[int] = ..., lag: _Optional[int] = ..., wasm_sha256: _Optional[str] = ..., filter: _Optional[_Union[SubscriptionFilter, _Mapping]] = ..., limits: _Optional[_Union[ProjectionLimits, _Mapping]] = ..., error: _Optional[str] = ..., events_processed: _Optional[int] = ..., events_failed: _Optional[int] = ..., start_seq: _Optional[int] = ..., update_in_progress: _Optional[bool] = ..., update_error: _Optional[str] = ...) -> None: ...

class GetModelRequest(_message.Message):
    __slots__ = ("projection", "key", "min_seq")
    PROJECTION_FIELD_NUMBER: _ClassVar[int]
    KEY_FIELD_NUMBER: _ClassVar[int]
    MIN_SEQ_FIELD_NUMBER: _ClassVar[int]
    projection: str
    key: str
    min_seq: int
    def __init__(self, projection: _Optional[str] = ..., key: _Optional[str] = ..., min_seq: _Optional[int] = ...) -> None: ...

class GetModelResponse(_message.Message):
    __slots__ = ("found", "value")
    FOUND_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    found: bool
    value: bytes
    def __init__(self, found: _Optional[bool] = ..., value: _Optional[bytes] = ...) -> None: ...

class ScanModelsRequest(_message.Message):
    __slots__ = ("projection", "from_key", "limit", "min_seq")
    PROJECTION_FIELD_NUMBER: _ClassVar[int]
    FROM_KEY_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    MIN_SEQ_FIELD_NUMBER: _ClassVar[int]
    projection: str
    from_key: str
    limit: int
    min_seq: int
    def __init__(self, projection: _Optional[str] = ..., from_key: _Optional[str] = ..., limit: _Optional[int] = ..., min_seq: _Optional[int] = ...) -> None: ...

class ModelEntry(_message.Message):
    __slots__ = ("key", "value")
    KEY_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    key: str
    value: bytes
    def __init__(self, key: _Optional[str] = ..., value: _Optional[bytes] = ...) -> None: ...

class IndexQueryRequest(_message.Message):
    __slots__ = ("projection", "index", "value", "prefix", "limit", "min_seq")
    PROJECTION_FIELD_NUMBER: _ClassVar[int]
    INDEX_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    PREFIX_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    MIN_SEQ_FIELD_NUMBER: _ClassVar[int]
    projection: str
    index: str
    value: str
    prefix: bool
    limit: int
    min_seq: int
    def __init__(self, projection: _Optional[str] = ..., index: _Optional[str] = ..., value: _Optional[str] = ..., prefix: _Optional[bool] = ..., limit: _Optional[int] = ..., min_seq: _Optional[int] = ...) -> None: ...

class WaitForProjectionRequest(_message.Message):
    __slots__ = ("name", "seq", "timeout_ms")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SEQ_FIELD_NUMBER: _ClassVar[int]
    TIMEOUT_MS_FIELD_NUMBER: _ClassVar[int]
    name: str
    seq: int
    timeout_ms: int
    def __init__(self, name: _Optional[str] = ..., seq: _Optional[int] = ..., timeout_ms: _Optional[int] = ...) -> None: ...

class WaitForProjectionResponse(_message.Message):
    __slots__ = ("checkpoint",)
    CHECKPOINT_FIELD_NUMBER: _ClassVar[int]
    checkpoint: int
    def __init__(self, checkpoint: _Optional[int] = ...) -> None: ...

class SetSnapshotRequest(_message.Message):
    __slots__ = ("stream", "version", "payload")
    STREAM_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    stream: str
    version: int
    payload: bytes
    def __init__(self, stream: _Optional[str] = ..., version: _Optional[int] = ..., payload: _Optional[bytes] = ...) -> None: ...

class SetSnapshotResponse(_message.Message):
    __slots__ = ("stream", "version")
    STREAM_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    stream: str
    version: int
    def __init__(self, stream: _Optional[str] = ..., version: _Optional[int] = ...) -> None: ...

class GetSnapshotRequest(_message.Message):
    __slots__ = ("stream",)
    STREAM_FIELD_NUMBER: _ClassVar[int]
    stream: str
    def __init__(self, stream: _Optional[str] = ...) -> None: ...

class SnapshotInfo(_message.Message):
    __slots__ = ("stream", "found", "version", "payload")
    STREAM_FIELD_NUMBER: _ClassVar[int]
    FOUND_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    stream: str
    found: bool
    version: int
    payload: bytes
    def __init__(self, stream: _Optional[str] = ..., found: _Optional[bool] = ..., version: _Optional[int] = ..., payload: _Optional[bytes] = ...) -> None: ...

class DeleteSnapshotRequest(_message.Message):
    __slots__ = ("stream",)
    STREAM_FIELD_NUMBER: _ClassVar[int]
    stream: str
    def __init__(self, stream: _Optional[str] = ...) -> None: ...

class DeleteSnapshotResponse(_message.Message):
    __slots__ = ("deleted",)
    DELETED_FIELD_NUMBER: _ClassVar[int]
    deleted: bool
    def __init__(self, deleted: _Optional[bool] = ...) -> None: ...

class ServerStatsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ServerStatsResponse(_message.Message):
    __slots__ = ("last_global_seq", "index_high_water", "index_lag", "memtable_bytes", "tail_events", "log_bytes", "log_segments", "index_runs", "index_bytes", "subscriptions_active", "projections_active", "uptime_seconds")
    LAST_GLOBAL_SEQ_FIELD_NUMBER: _ClassVar[int]
    INDEX_HIGH_WATER_FIELD_NUMBER: _ClassVar[int]
    INDEX_LAG_FIELD_NUMBER: _ClassVar[int]
    MEMTABLE_BYTES_FIELD_NUMBER: _ClassVar[int]
    TAIL_EVENTS_FIELD_NUMBER: _ClassVar[int]
    LOG_BYTES_FIELD_NUMBER: _ClassVar[int]
    LOG_SEGMENTS_FIELD_NUMBER: _ClassVar[int]
    INDEX_RUNS_FIELD_NUMBER: _ClassVar[int]
    INDEX_BYTES_FIELD_NUMBER: _ClassVar[int]
    SUBSCRIPTIONS_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    PROJECTIONS_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    UPTIME_SECONDS_FIELD_NUMBER: _ClassVar[int]
    last_global_seq: int
    index_high_water: int
    index_lag: int
    memtable_bytes: int
    tail_events: int
    log_bytes: int
    log_segments: int
    index_runs: int
    index_bytes: int
    subscriptions_active: int
    projections_active: int
    uptime_seconds: int
    def __init__(self, last_global_seq: _Optional[int] = ..., index_high_water: _Optional[int] = ..., index_lag: _Optional[int] = ..., memtable_bytes: _Optional[int] = ..., tail_events: _Optional[int] = ..., log_bytes: _Optional[int] = ..., log_segments: _Optional[int] = ..., index_runs: _Optional[int] = ..., index_bytes: _Optional[int] = ..., subscriptions_active: _Optional[int] = ..., projections_active: _Optional[int] = ..., uptime_seconds: _Optional[int] = ...) -> None: ...

class ListStreamsRequest(_message.Message):
    __slots__ = ("prefix", "after", "max")
    PREFIX_FIELD_NUMBER: _ClassVar[int]
    AFTER_FIELD_NUMBER: _ClassVar[int]
    MAX_FIELD_NUMBER: _ClassVar[int]
    prefix: str
    after: str
    max: int
    def __init__(self, prefix: _Optional[str] = ..., after: _Optional[str] = ..., max: _Optional[int] = ...) -> None: ...

class ListStreamsResponse(_message.Message):
    __slots__ = ("streams",)
    STREAMS_FIELD_NUMBER: _ClassVar[int]
    streams: _containers.RepeatedCompositeFieldContainer[StreamInfo]
    def __init__(self, streams: _Optional[_Iterable[_Union[StreamInfo, _Mapping]]] = ...) -> None: ...

class BackupRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class BackupMessage(_message.Message):
    __slots__ = ("header", "chunk")
    HEADER_FIELD_NUMBER: _ClassVar[int]
    CHUNK_FIELD_NUMBER: _ClassVar[int]
    header: BackupHeader
    chunk: BackupChunk
    def __init__(self, header: _Optional[_Union[BackupHeader, _Mapping]] = ..., chunk: _Optional[_Union[BackupChunk, _Mapping]] = ...) -> None: ...

class BackupHeader(_message.Message):
    __slots__ = ("format_version", "engine_version", "next_global_seq", "last_indexed_seq", "files")
    FORMAT_VERSION_FIELD_NUMBER: _ClassVar[int]
    ENGINE_VERSION_FIELD_NUMBER: _ClassVar[int]
    NEXT_GLOBAL_SEQ_FIELD_NUMBER: _ClassVar[int]
    LAST_INDEXED_SEQ_FIELD_NUMBER: _ClassVar[int]
    FILES_FIELD_NUMBER: _ClassVar[int]
    format_version: int
    engine_version: str
    next_global_seq: int
    last_indexed_seq: int
    files: _containers.RepeatedCompositeFieldContainer[BackupFile]
    def __init__(self, format_version: _Optional[int] = ..., engine_version: _Optional[str] = ..., next_global_seq: _Optional[int] = ..., last_indexed_seq: _Optional[int] = ..., files: _Optional[_Iterable[_Union[BackupFile, _Mapping]]] = ...) -> None: ...

class BackupFile(_message.Message):
    __slots__ = ("path", "size", "sha256")
    PATH_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    SHA256_FIELD_NUMBER: _ClassVar[int]
    path: str
    size: int
    sha256: bytes
    def __init__(self, path: _Optional[str] = ..., size: _Optional[int] = ..., sha256: _Optional[bytes] = ...) -> None: ...

class BackupChunk(_message.Message):
    __slots__ = ("path", "data")
    PATH_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    path: str
    data: bytes
    def __init__(self, path: _Optional[str] = ..., data: _Optional[bytes] = ...) -> None: ...

class RestoreMessage(_message.Message):
    __slots__ = ("start", "chunk")
    START_FIELD_NUMBER: _ClassVar[int]
    CHUNK_FIELD_NUMBER: _ClassVar[int]
    start: RestoreStart
    chunk: BackupChunk
    def __init__(self, start: _Optional[_Union[RestoreStart, _Mapping]] = ..., chunk: _Optional[_Union[BackupChunk, _Mapping]] = ...) -> None: ...

class RestoreStart(_message.Message):
    __slots__ = ("target_dir", "header")
    TARGET_DIR_FIELD_NUMBER: _ClassVar[int]
    HEADER_FIELD_NUMBER: _ClassVar[int]
    target_dir: str
    header: BackupHeader
    def __init__(self, target_dir: _Optional[str] = ..., header: _Optional[_Union[BackupHeader, _Mapping]] = ...) -> None: ...

class RestoreResponse(_message.Message):
    __slots__ = ("next_global_seq", "last_indexed_seq", "ok")
    NEXT_GLOBAL_SEQ_FIELD_NUMBER: _ClassVar[int]
    LAST_INDEXED_SEQ_FIELD_NUMBER: _ClassVar[int]
    OK_FIELD_NUMBER: _ClassVar[int]
    next_global_seq: int
    last_indexed_seq: int
    ok: bool
    def __init__(self, next_global_seq: _Optional[int] = ..., last_indexed_seq: _Optional[int] = ..., ok: _Optional[bool] = ...) -> None: ...
