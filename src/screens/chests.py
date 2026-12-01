import customtkinter as ctk


def build_screen(parent: ctk.CTkFrame) -> None:
    title = ctk.CTkLabel(
        parent,
        text="Сундуки",
        font=ctk.CTkFont(size=26, weight="bold"),
    )
    title.pack(pady=(30, 10))

    subtitle = ctk.CTkLabel(
        parent,
        text="Здесь будет логика открытия и выпадения сундуков.",
        font=ctk.CTkFont(size=16),
    )
    subtitle.pack(pady=5)