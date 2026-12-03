import json
import os
import random
import sys

RARITY_ORDER = {
    "chromatic": 0,
    "legendary": 1,
    "mythic": 2,
    "epic": 3,
    "super_rare": 4,
    "rare": 5,
    "common": 6,
}


def sort_items_by_rarity(item_ids: list[int]) -> list[int]:
    def key(item_id):
        item = get_item_by_id(item_id)
        if not item:
            return 99
        return RARITY_ORDER.get(item["rarity"], 99)

    return sorted(item_ids, key=key)


def get_save_path():
    if getattr(sys, "frozen", False):
        # Запущено как .exe — сохраняем рядом с exe
        base_path = os.path.dirname(sys.executable)
    else:
        # Запущено как скрипт — сохраняем в корне проекта
        base_path = os.path.dirname(os.path.abspath(__file__))
        base_path = os.path.dirname(base_path)
    return os.path.join(base_path, "save_data.json")


SAVE_FILE = get_save_path()
MAX_INVENTORY = 200

RARITIES = {
    "common": {"name": "Обычный", "color": "#B0B0B0", "chance": 45.0},
    "rare": {"name": "Редкий", "color": "#4A90E2", "chance": 25.0},
    "super_rare": {"name": "Сверхредкий", "color": "#2ECC71", "chance": 15.0},
    "epic": {"name": "Эпический", "color": "#9B59B6", "chance": 8.0},
    "mythic": {"name": "Мифический", "color": "#E74C3C", "chance": 4.5},
    "legendary": {"name": "Легендарный", "color": "#F1C40F", "chance": 2.0},
    "chromatic": {"name": "Хроматический", "color": "#FF007F", "chance": 0.5},
}

CASES = [
    # Бесплатные (Terraria-стиль)
    {"id": "wooden", "name": "Деревянный сундук", "type": "free", "cooldown": 300, "subtitle": "Бесплатный (Terraria)", "color": "#3498DB"},
    {"id": "golden", "name": "Золотой сундук", "type": "free", "cooldown": 600, "subtitle": "Бесплатный (Terraria)", "color": "#3498DB"},
    {"id": "sky", "name": "Небесный сундук", "type": "free", "cooldown": 900, "subtitle": "Бесплатный (Terraria)", "color": "#3498DB"},
    {"id": "hell", "name": "Адский сундук", "type": "free", "cooldown": 1200, "subtitle": "Бесплатный (Terraria)", "color": "#3498DB"},
    {"id": "jungle", "name": "Джунглевый сундук", "type": "free", "cooldown": 1500, "subtitle": "Бесплатный (Terraria)", "color": "#2ECC71"},
    {"id": "biome", "name": "Биомный сундук", "type": "free", "cooldown": 1800, "subtitle": "Бесплатный (Terraria)", "color": "#1ABC9C"},
    # Платные праздничные
    {"id": "new_year", "name": "Новогодний сундук", "type": "paid", "price": 500, "subtitle": "Праздничный", "color": "#E67E22"},
    {"id": "birthday", "name": "Деньрожденьческий сундук", "type": "paid", "price": 750, "subtitle": "Праздничный", "color": "#E67E22"},
    {"id": "halloween", "name": "Хеллоуинский сундук", "type": "paid", "price": 1000, "subtitle": "Праздничный", "color": "#E67E22"},
    # Платные тематические
    {"id": "cyberpunk", "name": "Киберпанк-сундук", "type": "paid", "price": 1500, "subtitle": "Тематический", "color": "#00F0FF"},
    {"id": "space", "name": "Космический сундук", "type": "paid", "price": 2500, "subtitle": "Тематический", "color": "#9B59B6"},
    {"id": "dragon", "name": "Драконий сундук", "type": "paid", "price": 5000, "subtitle": "Легендарный", "color": "#E74C3C"},
]

ITEMS = [
    # Деревянный сундук
    {"id": 1, "name": "Медный кинжал", "rarity": "common", "price": 20, "case_id": "wooden"},
    {"id": 2, "name": "Деревянный бумеранг", "rarity": "common", "price": 25, "case_id": "wooden"},
    {"id": 3, "name": "Зелье лечения", "rarity": "rare", "price": 60, "case_id": "wooden"},
    {"id": 4, "name": "Когти лазания", "rarity": "super_rare", "price": 120, "case_id": "wooden"},
    # Золотой сундук
    {"id": 5, "name": "Золотой слиток", "rarity": "common", "price": 40, "case_id": "golden"},
    {"id": 6, "name": "Зачарованный бумеранг", "rarity": "rare", "price": 90, "case_id": "golden"},
    {"id": 7, "name": "Световой диск", "rarity": "super_rare", "price": 180, "case_id": "golden"},
    {"id": 8, "name": "Облако в бутылке", "rarity": "epic", "price": 350, "case_id": "golden"},
    # Небесный сундук
    {"id": 9, "name": "Перо гарпии", "rarity": "rare", "price": 110, "case_id": "sky"},
    {"id": 10, "name": "Счастливая подкова", "rarity": "super_rare", "price": 240, "case_id": "sky"},
    {"id": 11, "name": "Звёздная ярость", "rarity": "epic", "price": 450, "case_id": "sky"},
    {"id": 12, "name": "Крылья ангела", "rarity": "mythic", "price": 850, "case_id": "sky"},
    # Адский сундук
    {"id": 13, "name": "Обсидиановый череп", "rarity": "super_rare", "price": 300, "case_id": "hell"},
    {"id": 14, "name": "Огненный цветок", "rarity": "epic", "price": 550, "case_id": "hell"},
    {"id": 15, "name": "Клинок ночи", "rarity": "mythic", "price": 1100, "case_id": "hell"},
    {"id": 16, "name": "Терра-меч", "rarity": "legendary", "price": 2500, "case_id": "hell"},
    # Джунглевый сундук
    {"id": 32, "name": "Жало шершня", "rarity": "rare", "price": 140, "case_id": "jungle"},
    {"id": 33, "name": "Шипастый чакрам", "rarity": "super_rare", "price": 340, "case_id": "jungle"},
    {"id": 34, "name": "Травяной клинок", "rarity": "epic", "price": 680, "case_id": "jungle"},
    {"id": 35, "name": "Посох пигмеев", "rarity": "mythic", "price": 1350, "case_id": "jungle"},
    # Биомный сундук
    {"id": 36, "name": "Проклятое пламя", "rarity": "super_rare", "price": 420, "case_id": "biome"},
    {"id": 37, "name": "Теневой посох", "rarity": "epic", "price": 820, "case_id": "biome"},
    {"id": 38, "name": "Вампирские ножи", "rarity": "mythic", "price": 1650, "case_id": "biome"},
    {"id": 39, "name": "Бич Исказителя", "rarity": "legendary", "price": 3400, "case_id": "biome"},
    # Новогодний сундук
    {"id": 17, "name": "Мандаринка", "rarity": "common", "price": 80, "case_id": "new_year"},
    {"id": 18, "name": "Елочная игрушка", "rarity": "rare", "price": 220, "case_id": "new_year"},
    {"id": 19, "name": "Ледяной клинок", "rarity": "epic", "price": 650, "case_id": "new_year"},
    {"id": 20, "name": "Сани Санты", "rarity": "legendary", "price": 1800, "case_id": "new_year"},
    {"id": 21, "name": "Посох Деда Мороза", "rarity": "chromatic", "price": 5000, "case_id": "new_year"},
    # Деньрожденьческий сундук
    {"id": 22, "name": "Праздничный колпак", "rarity": "common", "price": 120, "case_id": "birthday"},
    {"id": 23, "name": "Хлопушка удачи", "rarity": "rare", "price": 320, "case_id": "birthday"},
    {"id": 24, "name": "Подарочная коробка", "rarity": "mythic", "price": 1400, "case_id": "birthday"},
    {"id": 25, "name": "Корона именинника", "rarity": "legendary", "price": 2400, "case_id": "birthday"},
    {"id": 26, "name": "Торт Бесконечности", "rarity": "chromatic", "price": 7500, "case_id": "birthday"},
    # Хеллоуинский сундук
    {"id": 27, "name": "Тыквенная конфета", "rarity": "common", "price": 160, "case_id": "halloween"},
    {"id": 28, "name": "Светильник Джека", "rarity": "super_rare", "price": 450, "case_id": "halloween"},
    {"id": 29, "name": "Плащ вампира", "rarity": "mythic", "price": 1700, "case_id": "halloween"},
    {"id": 30, "name": "Метла ведьмы", "rarity": "legendary", "price": 3200, "case_id": "halloween"},
    {"id": 31, "name": "Коса Всадника", "rarity": "chromatic", "price": 10000, "case_id": "halloween"},
    # Киберпанк-сундук
    {"id": 40, "name": "Старый чип памяти", "rarity": "common", "price": 250, "case_id": "cyberpunk"},
    {"id": 41, "name": "Неоновый визор", "rarity": "rare", "price": 600, "case_id": "cyberpunk"},
    {"id": 42, "name": "Имплант Сандевистан", "rarity": "mythic", "price": 2400, "case_id": "cyberpunk"},
    {"id": 43, "name": "Крылья Кибер-ангела", "rarity": "legendary", "price": 4800, "case_id": "cyberpunk"},
    {"id": 44, "name": "Нейро-катана Арасаки", "rarity": "chromatic", "price": 15000, "case_id": "cyberpunk"},
    # Космический сундук
    {"id": 45, "name": "Лунный камень", "rarity": "common", "price": 400, "case_id": "space"},
    {"id": 46, "name": "Плазменный бластер", "rarity": "super_rare", "price": 1100, "case_id": "space"},
    {"id": 47, "name": "Скафандр Гагарина", "rarity": "epic", "price": 2500, "case_id": "space"},
    {"id": 48, "name": "Звёздный крейсер", "rarity": "legendary", "price": 7500, "case_id": "space"},
    {"id": 49, "name": "Сингулярность в банке", "rarity": "chromatic", "price": 25000, "case_id": "space"},
    # Драконий сундук
    {"id": 50, "name": "Чешуя виверны", "rarity": "rare", "price": 900, "case_id": "dragon"},
    {"id": 51, "name": "Драконий клык", "rarity": "super_rare", "price": 2200, "case_id": "dragon"},
    {"id": 52, "name": "Огненное дыхание", "rarity": "mythic", "price": 5500, "case_id": "dragon"},
    {"id": 53, "name": "Яйцо золотого дракона", "rarity": "legendary", "price": 14000, "case_id": "dragon"},
    {"id": 54, "name": "Сердце Древнего Дракона", "rarity": "chromatic", "price": 50000, "case_id": "dragon"},
]


def get_item_by_id(item_id: int):
    for item in ITEMS:
        if item["id"] == item_id:
            return item
    return None


class GameState:
    def __init__(self):
        self.coins = 1000
        self.click_power = 1
        self.total_clicks = 0
        self.chests_opened = 0
        self.inventory = []
        self.collection = []
        self.remaining_cooldowns = {
            "wooden": 0,
            "golden": 0,
            "sky": 0,
            "hell": 0,
            "jungle": 0,
            "biome": 0,
        }
        self.load()

    def save(self):
        data = {
            "coins": self.coins,
            "click_power": self.click_power,
            "total_clicks": self.total_clicks,
            "chests_opened": self.chests_opened,
            "inventory": self.inventory,
            "collection": self.collection,
            "remaining_cooldowns": self.remaining_cooldowns,
        }
        with open(SAVE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load(self):
        if os.path.exists(SAVE_FILE):
            try:
                with open(SAVE_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                self.coins = data.get("coins", 1000)
                self.click_power = data.get("click_power", 1)
                self.total_clicks = data.get("total_clicks", 0)
                self.chests_opened = data.get("chests_opened", 0)
                self.inventory = data.get("inventory", [])
                self.collection = data.get("collection", [])
                saved_cd = data.get("remaining_cooldowns", {})
                for key in self.remaining_cooldowns:
                    self.remaining_cooldowns[key] = max(0, int(saved_cd.get(key, 0)))
            except Exception:
                pass

    def add_click(self):
        self.coins += self.click_power
        self.total_clicks += 1
        self.save()

    def upgrade_click(self):
        cost = self.click_power * 50
        if self.coins >= cost:
            self.coins -= cost
            self.click_power += 1
            self.save()
            return True
        return False

    def tick_cooldowns(self):
        changed = False
        for key, sec in self.remaining_cooldowns.items():
            if sec > 0:
                self.remaining_cooldowns[key] = sec - 1
                changed = True
        if changed:
            self.save()

    def open_case(self, case_id: str):
        case = next((c for c in CASES if c["id"] == case_id), None)
        if not case:
            return None, "Сундук не найден"

        if case["type"] == "free":
            if self.remaining_cooldowns.get(case_id, 0) > 0:
                return None, "Сундук ещё перезаряжается"
            self.remaining_cooldowns[case_id] = case["cooldown"]
        else:
            if self.coins < case["price"]:
                return None, "Недостаточно коинов"
            self.coins -= case["price"]

        case_items = [item for item in ITEMS if item["case_id"] == case_id]
        weights = [RARITIES[item["rarity"]]["chance"] for item in case_items]
        dropped_item = random.choices(case_items, weights=weights, k=1)[0]

        self.chests_opened += 1
        self.save()
        return dropped_item, None

    def keep_item_in_inventory(self, item_id: int) -> bool:
        if len(self.inventory) >= MAX_INVENTORY:
            return False
        self.inventory.append(item_id)
        self.save()
        return True

    def add_item_to_collection(self, item_id: int) -> bool:
        if item_id not in self.collection:
            self.collection.append(item_id)
            self.save()
            return True
        return False

    def sell_item_direct(self, item_id: int):
        item = get_item_by_id(item_id)
        if item:
            self.coins += item["price"]
            self.save()

    def sell_inventory_indices(self, indices: list[int]) -> int:
        earned = 0
        for idx in sorted(set(indices), reverse=True):
            if 0 <= idx < len(self.inventory):
                item_id = self.inventory.pop(idx)
                item = get_item_by_id(item_id)
                if item:
                    earned += item["price"]
        if earned > 0:
            self.coins += earned
            self.save()
        return earned


state = GameState()