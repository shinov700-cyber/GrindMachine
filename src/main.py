from state import state
import customtkinter as ctk

from screens import (
    build_chests_screen,
    build_clicker_screen,
    build_collection_screen,
    build_inventory_screen,
)

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Grind Machine")
app.geometry("1100x700")
app.resizable(True, True)
app.minsize(1100, 700)


# ===== Боковая панель =====
sidebar = ctk.CTkFrame(app, width=200, corner_radius=0)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

logo_label = ctk.CTkLabel(
    sidebar,
    text="Grind Machine",
    font=ctk.CTkFont(size=20, weight="bold"),
)
logo_label.pack(pady=25, padx=10)

# ===== Основная область =====
main_frame = ctk.CTkFrame(app, corner_radius=0)
main_frame.pack(side="right", fill="both", expand=True)

screens = {
    "chests": ("Сундуки", build_chests_screen),
    "inventory": ("Инвентарь", build_inventory_screen),
    "clicker": ("Кликер", build_clicker_screen),
    "collection": ("Коллекция", build_collection_screen),
}

nav_buttons: dict[str, ctk.CTkButton] = {}
default_fg_color = ctk.ThemeManager.theme["CTkButton"]["fg_color"]
active_fg_color = ("#1f538d", "#1f538d")


def clear_main_frame() -> None:
    for widget in main_frame.winfo_children():
        widget.destroy()


def open_screen(key: str) -> None:
    clear_main_frame()

    for btn_key, button in nav_buttons.items():
        button.configure(fg_color=active_fg_color if btn_key == key else default_fg_color)

    _, builder = screens[key]
    builder(main_frame)


for key, (label_text, _) in screens.items():
    btn = ctk.CTkButton(
        sidebar,
        text=label_text,
        width=160,
        height=40,
        command=lambda k=key: open_screen(k),
    )
    btn.pack(pady=8, padx=20)
    nav_buttons[key] = btn

# Стартовый экран при запуске
open_screen("clicker")



def game_clock():
    state.tick_cooldowns()
    app.after(1000, game_clock)

app.after(1000, game_clock)

app.mainloop()