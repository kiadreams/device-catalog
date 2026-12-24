import customtkinter as ctk


class EditorWindow(ctk.CTkToplevel):
    def __init__(self, root, editor_view_model):
        super().__init__(self, root)
        self._editor_view_model = editor_view_model
