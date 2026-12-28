from collections.abc import Callable

import customtkinter as ctk

from device_catalog.models.entities import Device


class DeviceCard(ctk.CTkFrame):
    def __init__(
        self,
        master: ctk.CTk,
        device: Device,
        on_edit: Callable[[str], None],
        on_delete: Callable[[str], None],
    ) -> None:
        super().__init__(master)
        self._device = device
        self._on_edit = on_edit
        self._on_delete = on_delete
        self._lbl_name = ctk.CTkLabel(self, text=self._device.name)
        self._lbl_category = ctk.CTkLabel(self, text=self._device.category)
        self._lbl_serial_number = ctk.CTkLabel(self, text=self._device.serial_number)
        state = "Активно" if self._device.is_active else "Неактивно"
        self._lbl_state = ctk.CTkLabel(self, text=state)
        self._btn_delete = ctk.CTkButton(
            self,
            text="Удалить",
            command=self._click_to_delete,
        )
        self._btn_edit = ctk.CTkButton(
            self,
            text="Редактировать",
            command=self._click_to_edit,
        )
        self._lbl_name.pack(side="left")
        self._lbl_category.pack(side="left")
        self._lbl_serial_number.pack(side="left")
        self._lbl_state.pack(side="left")
        self._btn_edit.pack(side="left")
        self._btn_delete.pack(side="left")

    def _click_to_delete(self) -> None:
        self._on_delete(self._device.id)

    def _click_to_edit(self) -> None:
        self._on_edit(self._device.id)
