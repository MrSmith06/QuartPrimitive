from uuid import UUID
import uuid7
from datetime import datetime, timezone
from time import time

UTC = timezone.utc

def get_uuid(when: datetime | None = None, seq: str = '8000') -> UUID:
    u = uuid7.create(when)
    parts = u.hex
    new_hex = parts[:16] + seq + parts[20:]
    return UUID(hex=new_hex)


def get_timeshifted_uuid(when: datetime | None = None, seq: str = '8000') -> UUID:
    if not when:
        when = datetime.now(UTC)
    t = when.timestamp() * 4.096
    return get_uuid(datetime.fromtimestamp(t), seq)


def shift_uuid_seq(u: UUID | str) -> UUID:
    if not isinstance(u, UUID):
        u = UUID(u)
    seq = u.hex[16:20]
    new_seq = str(int(seq) + 1)
    new_hex = u.hex[:16] + new_seq + uuid7.create().hex[20:]
    return UUID(hex=new_hex)


def get_timestamp() -> int:
    return int(time() * 1000)