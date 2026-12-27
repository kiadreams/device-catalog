from device_catalog.core.observable import Observable
from device_catalog.core.router import IRouter
from device_catalog.models.entities import Device
from device_catalog.models.repository import IDeviceRepository


class MainViewModel:
    def __init__(self, repository: IDeviceRepository, router: IRouter) -> None:
        self._repository = repository
        self._router = router
        self._devices: Observable[list[Device]] = Observable(repository.get_all())
        self._search_query: Observable[str] = Observable("")
        self._callback_query = self.filter_devices
        self._search_query.subscribe(self._callback_query)

    @property
    def devices(self) -> Observable[list[Device]]:
        return self._devices

    @property
    def search_query(self) -> Observable[str]:
        return self._search_query

    def load_devices(self) -> None:
        self.filter_devices(self._search_query.value)

    def filter_devices(self, query_name: str) -> None:
        query_name_lower = query_name.lower()
        all_devices = self._repository.get_all()
        if query_name_lower:
            filtered_devices = [d for d in all_devices if
                query_name_lower in d.name.lower()]
        else:
            filtered_devices = all_devices
        self._devices.value = filtered_devices

    def dispose(self) -> None:
        self._search_query.unsubscribe(self._callback_query)

    def delete_device(self, device_id: str) -> None:
        self._repository.delete(device_id)
        self.filter_devices(self._search_query.value)

    def create_device(self) -> None:
        self._router.open_device_editor(
            on_saved=lambda: self.filter_devices(self._search_query.value),
        )

    def edit_device(self, device_id: str) -> None:
        device = self._repository.get_by_id(device_id)
        if device is not None:
            self._router.open_device_editor(
                device,
                on_saved=lambda: self.filter_devices(self._search_query.value),
            )
