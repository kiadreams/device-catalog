from typing import Protocol
from device_catalog.models.entities import Device


class IDeviceRepository(Protocol):
    def get_all(self) -> list[Device]: ...

    def get_by_id(self, device_id: str) -> Device | None: ...

    def add(self, device: Device) -> None: ...

    def update(self, device: Device) -> None: ...

    def delete(self, device_id: str) -> None: ...


class InMemoryDeviceRepository:
    def __init__(self, initial_devices: list[Device] | None = None) -> None:
        self._storage: dict[str, Device] = {}
        if initial_devices:
            for device in initial_devices:
                self._storage[device.id] = device

    def get_all(self) -> list[Device]:
        return list(self._storage.values())

    def get_by_id(self, device_id: str) -> Device | None:
        return self._storage.get(device_id)

    def add(self, device: Device) -> None:
        if device.id in self._storage:
            raise ValueError(f"Device with id {device.id} already exists")
        self._storage[device.id] = device

    def update(self, device: Device) -> None:
        if device.id not in self._storage:
            raise KeyError(f"Device with id {device.id} does not exist")
        self._storage[device.id] = device

    def delete(self, device_id: str) -> None:
        if device_id in self._storage:
            del self._storage[device_id]
