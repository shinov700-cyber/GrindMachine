import random
import customtkinter as ctk
from state import CASES, ITEMS, RARITIES, state
import os
from PIL import Image


def get_chest_image(case_id: str, size: int = 56):
    path = os.path.join("assets", "chests", f"{case_id}.png")
    if os.path.exists(path):
        img = Image.open(path)
        return ctk.CTkImage(light_image=img, dark_image=img, size=(size, size))
    return None


def format_time(seconds: int) -> str:
    mins = seconds // 60
    secs = seconds % 60
    return f"{mins:02d}:{secs:02d}"


def build_screen(parent: ctk.CTkFrame) -> None:
    is_rolling = {"active": False}
    selected_case = {"id": None}
    pending_drop = {"item": None}

    def render_case_detail(case_id: str):
        if is_rolling["active"]:
            return
        selected_case["id"] = case_id
        pending_drop["item"] = None

        for widget in parent.winfo_children():
            widget.destroy()

        case = next(c for c in CASES if c["id"] == case_id)
        case_pool = [i for i in ITEMS if i["case_id"] == case_id]

        header = ctk.CTkFrame(parent, fg_color="transparent")
        header.pack(fill="x", padx=25, pady=(15, 5))

        ctk.CTkButton(
            header,
            text="← Назад к сундукам",
            width=160,
            height=34,
            fg_color="#34495E",
            hover_color="#2C3E50",
            command=lambda: render_cases_list() if not is_rolling["active"] and not pending_drop["item"] else None,
        ).pack(side="left")

        balance_label = ctk.CTkLabel(
            header,
            text=f"Баланс: {state.coins} коинов",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="#F1C40F",
        )
        balance_label.pack(side="right")

        border_col = case.get("color", "#3498DB")
        hero_card = ctk.CTkFrame(
            parent,
            border_width=2,
            border_color=border_col,
            corner_radius=14,
        )
        hero_card.pack(fill="x", padx=25, pady=10)

        c_img = get_chest_image(case_id, size=68)
        icon_label = ctk.CTkLabel(
            hero_card,
            text="" if c_img else ("📦" if case["type"] == "free" else "🎁"),
            image=c_img,
            font=ctk.CTkFont(size=36),
        )

        icon_label.pack(pady=(12, 2))

        title_label = ctk.CTkLabel(
            hero_card,
            text=case["name"],
            font=ctk.CTkFont(size=22, weight="bold"),
        )
        title_label.pack(pady=(0, 4))

        status_label = ctk.CTkLabel(
            hero_card,
            text="Готов к открытию",
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color="#B0B0B0",
        )
        status_label.pack(pady=(2, 10))

        # Контейнер, в котором меняются кнопка «Открыть» и кнопки выбора дропа
        action_area = ctk.CTkFrame(hero_card, fg_color="transparent")
        action_area.pack(fill="x", padx=20, pady=(0, 14))

        def reset_hero_to_case():
            pending_drop["item"] = None
            hero_card.configure(border_color=border_col)
            icon_label.configure(text=icon_text)
            title_label.configure(text=case["name"], text_color="white")
            show_open_button()

        def show_drop_actions(dropped_item: dict):
            pending_drop["item"] = dropped_item
            r_info = RARITIES[dropped_item["rarity"]]

            hero_card.configure(border_color=r_info["color"])
            icon_label.configure(text="✨")
            title_label.configure(text=dropped_item["name"], text_color=r_info["color"])
            status_label.configure(
                text=f"{r_info['name']} • Цена: {dropped_item['price']} коинов",
                text_color="#F1C40F",
            )

            for w in action_area.winfo_children():
                w.destroy()

            btns_row = ctk.CTkFrame(action_area, fg_color="transparent")
            btns_row.pack()

            def on_sell():
                state.sell_item_direct(dropped_item["id"])
                balance_label.configure(text=f"Баланс: {state.coins} коинов")
                status_label.configure(
                    text=f"Продано за {dropped_item['price']} коинов!",
                    text_color="#2ECC71",
                )
                reset_hero_to_case()

            def on_collection():
                if state.add_item_to_collection(dropped_item["id"]):
                    status_label.configure(
                        text=f"Добавлено в коллекцию: {dropped_item['name']}!",
                        text_color="#9B59B6",
                    )
                    reset_hero_to_case()

            def on_inventory():
                if state.keep_item_in_inventory(dropped_item["id"]):
                    status_label.configure(
                        text=f"Отправлено в инвентарь ({len(state.inventory)}/200)",
                        text_color="#4A90E2",
                    )
                else:
                    state.sell_item_direct(dropped_item["id"])
                    balance_label.configure(text=f"Баланс: {state.coins} коинов")
                    status_label.configure(
                        text=f"Инвентарь полон! Продано за {dropped_item['price']} коинов",
                        text_color="#E67E22",
                    )
                reset_hero_to_case()

            in_col = dropped_item["id"] in state.collection
            ctk.CTkButton(
                btns_row,
                text="Уже в коллекции" if in_col else "В коллекцию",
                width=165,
                height=38,
                fg_color="#8E44AD" if not in_col else "#555555",
                hover_color="#732D91",
                state="disabled" if in_col else "normal",
                command=on_collection,
            ).pack(side="left", padx=6)

            ctk.CTkButton(
                btns_row,
                text=f"В инвентарь ({len(state.inventory)}/200)",
                width=175,
                height=38,
                fg_color="#2980B9",
                hover_color="#1F618D",
                command=on_inventory,
            ).pack(side="left", padx=6)

            ctk.CTkButton(
                btns_row,
                text=f"Продать (+{dropped_item['price']})",
                width=165,
                height=38,
                fg_color="#27AE60",
                hover_color="#1E8449",
                command=on_sell,
            ).pack(side="left", padx=6)
        open_btn_ref = {"btn": None}

        def start_roll():
            if is_rolling["active"] or pending_drop["item"]:
                return
            dropped_item, error = state.open_case(case_id)
            if error:
                status_label.configure(text=error, text_color="#E74C3C")
                return

            balance_label.configure(text=f"Баланс: {state.coins} коинов")
            is_rolling["active"] = True

            def roll_step(step: int):
                if not parent.winfo_exists() or selected_case["id"] != case_id:
                    is_rolling["active"] = False
                    return
                if step < 10:
                    fake_item = random.choice(case_pool)
                    fake_color = RARITIES[fake_item["rarity"]]["color"]
                    status_label.configure(
                        text=f"▶  [ {fake_item['name']} ]  ◀",
                        text_color=fake_color,
                    )
                    parent.after(95, lambda: roll_step(step + 1))
                else:
                    is_rolling["active"] = False
                    show_drop_actions(dropped_item)

            roll_step(0)

        def show_open_button():
            for w in action_area.winfo_children():
                w.destroy()
            btn = ctk.CTkButton(
                action_area,
                text="Открыть",
                width=260,
                height=42,
                font=ctk.CTkFont(size=16, weight="bold"),
                command=start_roll,
            )
            btn.pack()
            open_btn_ref["btn"] = btn

        show_open_button()

        ctk.CTkLabel(
            parent,
            text="Возможный дроп из этого сундука:",
            font=ctk.CTkFont(size=16, weight="bold"),
        ).pack(anchor="w", padx=25, pady=(5, 5))

        loot_scroll = ctk.CTkScrollableFrame(parent, fg_color="transparent")
        loot_scroll.pack(fill="both", expand=True, padx=20, pady=(0, 15))
        loot_scroll.grid_columnconfigure((0, 1, 2), weight=1, uniform="loot")

        for idx, item in enumerate(case_pool):
            r_info = RARITIES[item["rarity"]]
            row = idx // 3
            col = idx % 3

            item_card = ctk.CTkFrame(
                loot_scroll,
                border_width=2,
                border_color=r_info["color"],
                corner_radius=10,
            )
            item_card.grid(row=row, column=col, padx=6, pady=6, sticky="nsew")

            ctk.CTkLabel(
                item_card,
                text=item["name"],
                font=ctk.CTkFont(size=14, weight="bold"),
            ).pack(pady=(10, 2))

            ctk.CTkLabel(
                item_card,
                text=f"{r_info['name']} ({r_info['chance']}%)",
                font=ctk.CTkFont(size=12, weight="bold"),
                text_color=r_info["color"],
            ).pack(pady=1)

            ctk.CTkLabel(
                item_card,
                text=f"Цена: {item['price']} коинов",
                font=ctk.CTkFont(size=12),
                text_color="#F1C40F",
            ).pack(pady=(1, 10))

        def refresh_detail_ui():
            if not parent.winfo_exists() or selected_case["id"] != case_id:
                return
            balance_label.configure(text=f"Баланс: {state.coins} коинов")
            btn = open_btn_ref["btn"]
            if btn and btn.winfo_exists() and not pending_drop["item"]:
                if is_rolling["active"]:
                    btn.configure(text="Открывается...", state="disabled", fg_color="#555555")
                elif case["type"] == "free":
                    rem = state.remaining_cooldowns.get(case_id, 0)
                    if rem > 0:
                        btn.configure(text=f"Перезарядка: {format_time(rem)}", state="disabled", fg_color="#555555")
                    else:
                        btn.configure(text="Открыть бесплатно", state="normal", fg_color="#2ECC71", hover_color="#27AE60")
                else:
                    price = case["price"]
                    can_afford = state.coins >= price
                    btn.configure(
                        text=f"Открыть за {price} коинов",
                        state="normal" if can_afford else "disabled",
                        fg_color="#E67E22" if can_afford else "#555555",
                        hover_color="#D35400",
                    )
            parent.after(400, refresh_detail_ui)

        refresh_detail_ui()

    def render_cases_list():
        selected_case["id"] = None
        for widget in parent.winfo_children():
            widget.destroy()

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

        ctk.CTkLabel(
            parent,
            text="Выбери сундук, чтобы посмотреть дроп и открыть его",
            font=ctk.CTkFont(size=14),
            text_color="#B0B0B0",
        ).pack(pady=(0, 8))

        grid_frame = ctk.CTkScrollableFrame(parent, fg_color="transparent")
        grid_frame.pack(fill="both", expand=True, padx=20, pady=5)
        grid_frame.grid_columnconfigure((0, 1, 2), weight=1, uniform="col")

        case_buttons = {}

        for idx, case in enumerate(CASES):
            row = idx // 3
            col = idx % 3

            border_col = case.get("color", "#3498DB")
            card = ctk.CTkFrame(
                grid_frame,
                border_width=2,
                border_color=border_col,
                corner_radius=12,
            )
            card.grid(row=row, column=col, padx=8, pady=8, sticky="nsew")

            c_img = get_chest_image(case["id"], size=48)
            icon_lbl = ctk.CTkLabel(
                card,
                text="" if c_img else ("📦" if case["type"] == "free" else "🎁"),
                image=c_img,
                font=ctk.CTkFont(size=26),
                cursor="hand2",
            )

            icon_lbl.pack(pady=(10, 2))
            icon_lbl.bind("<Button-1>", lambda _e, cid=case["id"]: render_case_detail(cid))

            name_lbl = ctk.CTkLabel(
                card,
                text=case["name"],
                font=ctk.CTkFont(size=15, weight="bold"),
                cursor="hand2",
            )
            name_lbl.pack(pady=(0, 2))
            name_lbl.bind("<Button-1>", lambda _e, cid=case["id"]: render_case_detail(cid))

            sub_text = case.get("subtitle", "Сундук")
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
                command=lambda cid=case["id"]: render_case_detail(cid),
            )
            btn.pack(fill="x", padx=12, pady=(0, 12))
            case_buttons[case["id"]] = (case, btn)

        def refresh_list_ui():
            if not parent.winfo_exists() or selected_case["id"] is not None:
                return
            balance_label.configure(text=f"Баланс: {state.coins} коинов")
            for cid, (case, btn) in case_buttons.items():
                if case["type"] == "free":
                    rem = state.remaining_cooldowns.get(cid, 0)
                    if rem > 0:
                        btn.configure(text=f"Ждать {format_time(rem)}", fg_color="#555555", hover_color="#666666")
                    else:
                        btn.configure(text="Доступен • Смотреть", fg_color="#2ECC71", hover_color="#27AE60")
                else:
                    price = case["price"]
                    can_afford = state.coins >= price
                    btn.configure(
                        text=f"{price} коинов • Смотреть",
                        fg_color="#E67E22" if can_afford else "#555555",
                        hover_color="#D35400" if can_afford else "#666666",
                    )
            parent.after(500, refresh_list_ui)

        refresh_list_ui()

    render_cases_list()
