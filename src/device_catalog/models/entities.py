import uuid
from dataclasses import dataclass
from typing import Self


@dataclass(frozen=True, slots=True)
class Device:
    id: str
    name: str
    category: str
    serial_number: str
    is_active: bool = True

    @classmethod
    def create(
        cls,
        name: str,
        category: str,
        serial_number: str,
        is_active: bool = True,
    ) -> Self:
        device_id = uuid.uuid4().hex
        return cls(device_id, name, category, serial_number, is_active)
