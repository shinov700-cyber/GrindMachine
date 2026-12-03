import customtkinter as ctk
from state import RARITIES, get_item_by_id, state, sort_items_by_rarity, ITEMS


def build_screen(parent: ctk.CTkFrame) -> None:
    header = ctk.CTkFrame(parent, fg_color="transparent")
    header.pack(fill="x", padx=25, pady=(15, 5))

    total_items = len(ITEMS)

    title_label = ctk.CTkLabel(
        header,
        text=f"Коллекция ({len(state.collection)}/{total_items})",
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

    if not state.collection:
        empty_label = ctk.CTkLabel(
            parent,
            text="Коллекция пока пуста\n\nОткрывай сундуки и сохраняй предметы,\nчтобы заполнять свою коллекцию.",
            font=ctk.CTkFont(size=16),
            text_color="#B0B0B0",
            justify="center",
        )
        empty_label.pack(expand=True)
        return

    grid_frame = ctk.CTkScrollableFrame(parent, fg_color="transparent")
    grid_frame.pack(fill="both", expand=True, padx=20, pady=10)
    grid_frame.grid_columnconfigure((0, 1, 2, 3), weight=1, uniform="col")

    sorted_collection = sort_items_by_rarity(state.collection)

    for index, item_id in enumerate(sorted_collection):
        item = get_item_by_id(item_id)
        if not item:
            continue

        rarity = RARITIES.get(item["rarity"], RARITIES["common"])
        row = index // 4
        col = index % 4

        card = ctk.CTkFrame(
            grid_frame,
            border_width=2,
            border_color=rarity["color"],
            corner_radius=12,
            width=200,
            height=130,
        )
        card.grid(row=row, column=col, padx=8, pady=8, sticky="nsew")
        card.grid_propagate(False)

        name_label = ctk.CTkLabel(
            card,
            text=item["name"],
            font=ctk.CTkFont(size=14, weight="bold"),
            wraplength=180,
        )
        name_label.pack(pady=(18, 6), padx=8)

        rarity_label = ctk.CTkLabel(
            card,
            text=rarity["name"],
            font=ctk.CTkFont(size=13),
            text_color=rarity["color"],
        )
        rarity_label.pack(pady=2)

        price_label = ctk.CTkLabel(
            card,
            text=f"{item['price']} коинов",
            font=ctk.CTkFont(size=12),
            text_color="#F1C40F",
        )
        price_label.pack(pady=(4, 10))