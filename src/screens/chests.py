import customtkinter as ctk
from state import CASES, state


def format_time(seconds: int) -> str:
    mins = seconds // 60
    secs = seconds % 60
    return f"{mins:02d}:{secs:02d}"


def build_screen(parent: ctk.CTkFrame) -> None:
    header = ctk.CTkFrame(parent, fg_color="transparent")
    header.pack(fill="x", padx=25, pady=(15, 5))

    ctk.CTkLabel(
        header,
        text="Сундуки",
        font=ctk.CTkFont(size=26, weight="bold"),
    ).pack(side="left")

    balance_label = ctk.CTkLabel(
        header,
        text=f"Баланс: {state.coins} коинов",
        font=ctk.CTkFont(size=18, weight="bold"),
        text_color="#F1C40F",
    )
    balance_label.pack(side="right")

    status_label = ctk.CTkLabel(
        parent,
        text="Нажми на сундук, чтобы открыть его",
        font=ctk.CTkFont(size=14),
        text_color="#B0B0B0",
    )
    status_label.pack(pady=(0, 8))

    grid_frame = ctk.CTkScrollableFrame(parent, fg_color="transparent")
    grid_frame.pack(fill="both", expand=True, padx=20, pady=5)
    grid_frame.grid_columnconfigure((0, 1, 2), weight=1, uniform="col")

    case_buttons = {}

    def on_case_click(case_id: str):
        ok, message = state.try_open_case(case_id)
        balance_label.configure(text=f"Баланс: {state.coins} коинов")
        status_label.configure(
            text=message,
            text_color="#2ECC71" if ok else "#E74C3C",
        )

    for idx, case in enumerate(CASES):
        row = idx // 3
        col = idx % 3

        border_col = "#3498DB" if case["type"] == "free" else "#E67E22"
        card = ctk.CTkFrame(
            grid_frame,
            border_width=2,
            border_color=border_col,
            corner_radius=12,
        )
        card.grid(row=row, column=col, padx=8, pady=8, sticky="nsew")

        icon_text = "📦" if case["type"] == "free" else "🎁"
        ctk.CTkLabel(card, text=icon_text, font=ctk.CTkFont(size=26)).pack(pady=(10, 2))

        ctk.CTkLabel(
            card,
            text=case["name"],
            font=ctk.CTkFont(size=15, weight="bold"),
        ).pack(pady=(0, 2))

        sub_text = "Бесплатный (Terraria)" if case["type"] == "free" else "Праздничный"
        ctk.CTkLabel(
            card,
            text=sub_text,
            font=ctk.CTkFont(size=12),
            text_color="#B0B0B0",
        ).pack(pady=(0, 8))

        btn = ctk.CTkButton(
            card,
            text="Открыть",
            height=32,
            font=ctk.CTkFont(size=13, weight="bold"),
            command=lambda cid=case["id"]: on_case_click(cid),
        )
        btn.pack(fill="x", padx=12, pady=(0, 12))
        case_buttons[case["id"]] = (case, btn)

    def refresh_ui():
        if not parent.winfo_exists():
            return
        balance_label.configure(text=f"Баланс: {state.coins} коинов")
        for cid, (case, btn) in case_buttons.items():
            if case["type"] == "free":
                rem = state.remaining_cooldowns.get(cid, 0)
                if rem > 0:
                    btn.configure(text=f"Ждать {format_time(rem)}", state="disabled", fg_color="#555555")
                else:
                    btn.configure(text="Открыть бесплатно", state="normal", fg_color="#2ECC71", hover_color="#27AE60")
            else:
                price = case["price"]
                can_afford = state.coins >= price
                btn.configure(
                    text=f"Открыть ({price} коинов)",
                    state="normal" if can_afford else "disabled",
                    fg_color="#E67E22" if can_afford else "#555555",
                    hover_color="#D35400",
                )
        parent.after(500, refresh_ui)

    refresh_ui()
