import customtkinter as ctk
from state import MAX_INVENTORY, RARITIES, get_item_by_id, state, sort_items_by_rarity


def build_screen(parent: ctk.CTkFrame) -> None:
    selected_indices = set()
    checkbox_vars = {}

    header = ctk.CTkFrame(parent, fg_color="transparent")
    header.pack(fill="x", padx=25, pady=(15, 5))

    title_label = ctk.CTkLabel(
        header,
        text=f"Инвентарь ({len(state.inventory)}/{MAX_INVENTORY})",
        font=ctk.CTkFont(size=26, weight="bold"),
    )
    title_label.pack(side="left")

    balance_label = ctk.CTkLabel(
        header,
        text=f"Баланс: {state.coins} коинов",
        font=ctk.CTkFont(size=18, weight="bold"),
        text_color="#F1C40F",
    )
    balance_label.pack(side="right")

    controls = ctk.CTkFrame(parent, fg_color="transparent")
    controls.pack(fill="x", padx=25, pady=(5, 10))

    status_label = ctk.CTkLabel(
        controls,
        text="Выдели предметы для продажи или продавай по одному",
        font=ctk.CTkFont(size=14),
        text_color="#B0B0B0",
    )
    status_label.pack(side="left")

    sell_selected_btn = ctk.CTkButton(
        controls,
        text="Продать выбранное (0)",
        width=220,
        height=36,
        font=ctk.CTkFont(size=14, weight="bold"),
        fg_color="#555555",
        state="disabled",
    )
    sell_selected_btn.pack(side="right", padx=(8, 0))

    select_all_btn = ctk.CTkButton(
        controls,
        text="Выделить всё",
        width=140,
        height=36,
        font=ctk.CTkFont(size=14, weight="bold"),
        fg_color="#2980B9",
        hover_color="#1F618D",
    )
    select_all_btn.pack(side="right")

    grid_frame = ctk.CTkScrollableFrame(parent, fg_color="transparent")
    grid_frame.pack(fill="both", expand=True, padx=20, pady=5)
    grid_frame.grid_columnconfigure((0, 1, 2, 3), weight=1, uniform="inv")

    def update_sell_button():
        total_sum = 0
        for idx in selected_indices:
            if 0 <= idx < len(state.inventory):
                item = get_item_by_id(state.inventory[idx])
                if item:
                    total_sum += item["price"]

        if selected_indices:
            sell_selected_btn.configure(
                text=f"Продать ({len(selected_indices)}) +{total_sum}",
                state="normal",
                fg_color="#27AE60",
                hover_color="#1E8449",
            )
        else:
            sell_selected_btn.configure(
                text="Продать выбранное (0)",
                state="disabled",
                fg_color="#555555",
            )

        all_selected = len(state.inventory) > 0 and len(selected_indices) == len(state.inventory)
        select_all_btn.configure(text="Снять выделение" if all_selected else "Выделить всё")

    def render_items():
        selected_indices.clear()
        checkbox_vars.clear()
        for w in grid_frame.winfo_children():
            w.destroy()

        title_label.configure(text=f"Инвентарь ({len(state.inventory)}/{MAX_INVENTORY})")
        balance_label.configure(text=f"Баланс: {state.coins} коинов")
        update_sell_button()

        if not state.inventory:
            ctk.CTkLabel(
                grid_frame,
                text="Инвентарь пока пуст.\nОткрой сундуки и отправь предметы сюда!",
                font=ctk.CTkFont(size=16),
                text_color="#888888",
                justify="center",
            ).grid(row=0, column=0, columnspan=4, pady=80)
            return

        sorted_inventory = sort_items_by_rarity(state.inventory)

        for idx, item_id in enumerate(sorted_inventory):
            item = get_item_by_id(item_id)
            if not item:
                continue

            r_info = RARITIES[item["rarity"]]
            row = idx // 4
            col = idx % 4

            card = ctk.CTkFrame(
                grid_frame,
                border_width=2,
                border_color=r_info["color"],
                corner_radius=10,
            )
            card.grid(row=row, column=col, padx=6, pady=6, sticky="nsew")

            var = ctk.BooleanVar(value=False)
            checkbox_vars[idx] = var

            def on_toggle(i=idx, v=var):
                if v.get():
                    selected_indices.add(i)
                else:
                    selected_indices.discard(i)
                update_sell_button()

            chk = ctk.CTkCheckBox(
                card,
                text="",
                width=20,
                variable=var,
                command=on_toggle,
            )
            chk.pack(anchor="ne", padx=8, pady=(8, 0))

            ctk.CTkLabel(
                card,
                text=item["name"],
                font=ctk.CTkFont(size=14, weight="bold"),
                wraplength=160,
            ).pack(pady=(2, 2))

            ctk.CTkLabel(
                card,
                text=r_info["name"],
                font=ctk.CTkFont(size=12, weight="bold"),
                text_color=r_info["color"],
            ).pack(pady=1)

            def sell_single(i=idx, name=item["name"]):
                # Нужно найти реальный индекс в state.inventory
                real_index = state.inventory.index(item_id)
                earned = state.sell_inventory_indices([real_index])
                status_label.configure(
                    text=f"Продано: {name} (+{earned} коинов)",
                    text_color="#2ECC71",
                )
                render_items()

            def add_to_collection(i=idx, item_id=item_id, name=item["name"]):
                if item_id in state.collection:
                    status_label.configure(
                        text=f"{name} уже есть в коллекции",
                        text_color="#E67E22",
                    )
                    return

                real_index = state.inventory.index(item_id)
                state.inventory.pop(real_index)
                state.add_item_to_collection(item_id)
                status_label.configure(
                    text=f"{name} добавлен в коллекцию!",
                    text_color="#9B59B6",
                )
                render_items()

            buttons_frame = ctk.CTkFrame(card, fg_color="transparent")
            buttons_frame.pack(fill="x", padx=8, pady=(4, 10))

            already_in_collection = item_id in state.collection

            ctk.CTkButton(
                buttons_frame,
                text="В коллекцию" if not already_in_collection else "Уже в коллекции",
                height=28,
                font=ctk.CTkFont(size=12, weight="bold"),
                fg_color="#8E44AD" if not already_in_collection else "#555555",
                hover_color="#6C3483" if not already_in_collection else "#555555",
                state="normal" if not already_in_collection else "disabled",
                command=add_to_collection,
            ).pack(side="left", expand=True, fill="x", padx=(0, 4))

            ctk.CTkButton(
                buttons_frame,
                text=f"+{item['price']}",
                height=28,
                width=70,
                font=ctk.CTkFont(size=12, weight="bold"),
                fg_color="#27AE60",
                hover_color="#1E8449",
                command=sell_single,
            ).pack(side="right")

    def on_select_all():
        if not state.inventory:
            return
        if len(selected_indices) == len(state.inventory):
            selected_indices.clear()
            for v in checkbox_vars.values():
                v.set(False)
        else:
            for idx, v in checkbox_vars.items():
                selected_indices.add(idx)
                v.set(True)
        update_sell_button()

    def on_sell_selected():
        if not selected_indices:
            return

        # Переводим индексы из отсортированного списка в реальные
        sorted_inv = sort_items_by_rarity(state.inventory)
        real_indices = []
        for i in selected_indices:
            if 0 <= i < len(sorted_inv):
                item_id = sorted_inv[i]
                real_indices.append(state.inventory.index(item_id))

        count = len(real_indices)
        earned = state.sell_inventory_indices(real_indices)
        status_label.configure(
            text=f"Продано предметов: {count} (+{earned} коинов)!",
            text_color="#2ECC71",
        )
        render_items()

    select_all_btn.configure(command=on_select_all)
    sell_selected_btn.configure(command=on_sell_selected)

    render_items()
