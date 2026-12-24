from collections.abc import Callable
from typing import Protocol

import customtkinter as ctk

from device_catalog.models.entities import Device
from device_catalog.models.repository import IDeviceRepository
from device_catalog.viewmodels.editor_viewmodel import EditorViewModel
from device_catalog.views.editor_window import EditorWindow


class IRouter(Protocol):
    def open_device_editor(
        self,
        device: Device | None = None,
        on_saved: Callable[[], None] | None = None,
    ) -> None: ...


class WindowRouter:
    def __init__(self, root: ctk.CTk, repository: IDeviceRepository) -> None:
        self._editor_window = None
        self._editor_view_model = None
        self._root = root
        self._repository = repository

    def open_device_editor(
        self,
        device: Device | None = None,
        on_saved: Callable[[], None] | None = None,
    ) -> None:
        self._editor_view_model = EditorViewModel(self._repository, device, on_saved)
        self._editor_window = EditorWindow(self._root, self._editor_view_model)
        self._editor_window.transient(self._root)
        self._editor_window.after(100, self._editor_window.grab_set)
        self._editor_window.focus_set()

