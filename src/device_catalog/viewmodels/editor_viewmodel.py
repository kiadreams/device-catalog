from collections.abc import Callable

from device_catalog.models.entities import Device
from device_catalog.models.repository import IDeviceRepository


class EditorViewModel:
    def __init__(
        self,
        repository: IDeviceRepository,
        device: Device | None = None,
        on_saved: Callable[[], None] | None = None,
    ) -> None:
        self._repository = repository
        self._device = device
        self._on_saved = on_saved
