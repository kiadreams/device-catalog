from collections.abc import Callable
from dataclasses import replace

from device_catalog.core.observable import Observable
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
        # Attributes of device
        self._name = Observable("" if device is None else device.name)
        self._category = Observable("" if device is None else device.category)
        self._serial_number = Observable("" if device is None else device.serial_number)
        self._is_active = Observable(True if device is None else device.is_active)

    @property
    def name(self) -> Observable[str]:
        return self._name

    @property
    def category(self) -> Observable[str]:
        return self._category

    @property
    def serial_number(self) -> Observable[str]:
        return self._serial_number

    @property
    def is_active(self) -> Observable[bool]:
        return self._is_active

    def validate(self) -> dict[str, str]:
        errors: dict[str, str] = {}
        if not self._name.value.strip():
            errors["name"] = "Имя не может быть пустым"
        if not self._category.value.strip():
            errors["category"] = "Категория должна быть указана"
        if not self._serial_number.value.strip():
            errors["serial_number"] = "Серийный номер должен быть указан"
        return errors

    def _normalized_values(self) -> tuple[str, str, str]:
        name = self._name.value.strip()
        category = self._category.value.strip()
        serial_number = self._serial_number.value.strip()
        return name, category, serial_number

    def save(self) -> bool:
        errors = self.validate()
        if errors:
            return False
        name, category, serial_number = self._normalized_values()
        if self._device is None:
            new_device = Device.create(
                name,
                category,
                serial_number,
                self._is_active.value,
            )
            self._repository.add(new_device)
        else:
            device = replace(
                self._device,
                name=name,
                category=category,
                serial_number=serial_number,
                is_active=self._is_active.value,
            )
            self._repository.update(device)
        if self._on_saved is not None:
            self._on_saved()
        return True
