import customtkinter as ctk
from state import state


def build_screen(parent: ctk.CTkFrame) -> None:
    title = ctk.CTkLabel(
        parent,
        text="Кликер",
        font=ctk.CTkFont(size=28, weight="bold"),
    )
    title.pack(pady=(30, 10))

    balance_label = ctk.CTkLabel(
        parent,
        text=f"Баланс: {state.coins} коинов",
        font=ctk.CTkFont(size=22, weight="bold"),
        text_color="#F1C40F",
    )
    balance_label.pack(pady=10)

    info_label = ctk.CTkLabel(
        parent,
        text=f"Сила клика: +{state.click_power} | Всего кликов: {state.total_clicks}",
        font=ctk.CTkFont(size=15),
        text_color="#B0B0B0",
    )
    info_label.pack(pady=(0, 25))

    status_label = ctk.CTkLabel(
        parent,
        text="",
        font=ctk.CTkFont(size=14),
        text_color="#E74C3C",
    )

    def on_tap():
        state.add_click()
        balance_label.configure(text=f"Баланс: {state.coins} коинов")
        info_label.configure(
            text=f"Сила клика: +{state.click_power} | Всего кликов: {state.total_clicks}"
        )
        status_label.configure(text="")

    tap_btn = ctk.CTkButton(
        parent,
        text=f"ТАПНУТЬ (+{state.click_power})",
        width=240,
        height=85,
        font=ctk.CTkFont(size=22, weight="bold"),
        command=on_tap,
    )
    tap_btn.pack(pady=15)

    # ===== Секретный автокликер разработчика =====
    dev_state = {"hovered": False, "enter_held": False, "loop_running": False}

    def fast_farm_loop():
        if dev_state["hovered"] and dev_state["enter_held"] and tap_btn.winfo_exists():
            on_tap()
            parent.after(20, fast_farm_loop)  # 50 кликов в секунду
        else:
            dev_state["loop_running"] = False

    def start_fast_farm():
        if dev_state["hovered"] and dev_state["enter_held"] and not dev_state["loop_running"]:
            dev_state["loop_running"] = True
            fast_farm_loop()

    def on_mouse_enter(_event):
        dev_state["hovered"] = True
        start_fast_farm()

    def on_mouse_leave(_event):
        dev_state["hovered"] = False

    def on_enter_press(_event):
        dev_state["enter_held"] = True
        start_fast_farm()

    def on_enter_release(_event):
        dev_state["enter_held"] = False

    tap_btn.bind("<Enter>", on_mouse_enter)
    tap_btn.bind("<Leave>", on_mouse_leave)

    root = parent.winfo_toplevel()
    root.bind("<KeyPress-Return>", on_enter_press)
    root.bind("<KeyRelease-Return>", on_enter_release)
    # =============================================

    def on_upgrade():
        if state.upgrade_click():
            balance_label.configure(text=f"Баланс: {state.coins} коинов")
            info_label.configure(
                text=f"Сила клика: +{state.click_power} | Всего кликов: {state.total_clicks}"
            )
            tap_btn.configure(text=f"ТАПНУТЬ (+{state.click_power})")
            upgrade_btn.configure(text=f"Улучшить клик ({state.click_power * 50} коинов)")
            status_label.configure(text="Сила клика увеличена!", text_color="#2ECC71")
        else:
            status_label.configure(text="Недостаточно коинов для улучшения!", text_color="#E74C3C")

    upgrade_btn = ctk.CTkButton(
        parent,
        text=f"Улучшить клик ({state.click_power * 50} коинов)",
        width=260,
        height=45,
        font=ctk.CTkFont(size=15, weight="bold"),
        fg_color="#2ECC71",
        hover_color="#27AE60",
        command=on_upgrade,
    )
    upgrade_btn.pack(pady=15)
    status_label.pack(pady=5)
