import customtkinter as ctk


def build_screen(parent: ctk.CTkFrame) -> None:
    title = ctk.CTkLabel(
        parent,
        text="Инвентарь",
        font=ctk.CTkFont(size=26, weight="bold"),
    )
    title.pack(pady=(30, 10))

    subtitle = ctk.CTkLabel(
        parent,
        text="Здесь будет отображаться инвентарь игрока.",
        font=ctk.CTkFont(size=16),
    )
    subtitle.pack(pady=5)