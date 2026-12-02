import json
import os

SAVE_FILE = "save_data.json"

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
    {"id": "wooden", "name": "Деревянный сундук", "type": "free", "cooldown": 300},
    {"id": "golden", "name": "Золотой сундук", "type": "free", "cooldown": 600},
    {"id": "sky", "name": "Небесный сундук", "type": "free", "cooldown": 900},
    {"id": "hell", "name": "Адский сундук", "type": "free", "cooldown": 1200},
    {"id": "new_year", "name": "Новогодний сундук", "type": "paid", "price": 500},
    {"id": "birthday", "name": "Деньрожденьческий сундук", "type": "paid", "price": 750},
    {"id": "halloween", "name": "Хеллоуинский сундук", "type": "paid", "price": 1000},
]

ITEMS = [
    {"id": 1, "name": "Медный кинжал", "rarity": "common", "price": 20, "case_id": "wooden"},
    {"id": 2, "name": "Зелье лечения", "rarity": "rare", "price": 60, "case_id": "wooden"},
    {"id": 3, "name": "Световой диск", "rarity": "super_rare", "price": 150, "case_id": "golden"},
    {"id": 4, "name": "Звёздная ярость", "rarity": "epic", "price": 400, "case_id": "sky"},
    {"id": 5, "name": "Клинок ночи", "rarity": "mythic", "price": 900, "case_id": "hell"},
    {"id": 6, "name": "Терра-меч", "rarity": "legendary", "price": 2000, "case_id": "hell"},
    {"id": 7, "name": "Мандаринка", "rarity": "common", "price": 50, "case_id": "new_year"},
    {"id": 8, "name": "Посох Деда Мороза", "rarity": "chromatic", "price": 5000, "case_id": "new_year"},
    {"id": 9, "name": "Праздничный колпак", "rarity": "common", "price": 70, "case_id": "birthday"},
    {"id": 10, "name": "Торт Бесконечности", "rarity": "chromatic", "price": 7500, "case_id": "birthday"},
    {"id": 11, "name": "Тыквенная конфета", "rarity": "common", "price": 100, "case_id": "halloween"},
    {"id": 12, "name": "Коса Всадника", "rarity": "chromatic", "price": 10000, "case_id": "halloween"},
]


class GameState:
    def __init__(self):
        self.coins = 1000
        self.click_power = 1
        self.total_clicks = 0
        self.inventory = []
        self.collection = []
        self.cooldowns = {}
        self.load()

    def save(self):
        data = {
            "coins": self.coins,
            "click_power": self.click_power,
            "total_clicks": self.total_clicks,
            "inventory": self.inventory,
            "collection": self.collection,
            "cooldowns": self.cooldowns,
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
                self.inventory = data.get("inventory", [])
                self.collection = data.get("collection", [])
                self.cooldowns = data.get("cooldowns", {})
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


state = GameState()

import json
import os

SAVE_FILE = "save_data.json"

CASES = [
    {"id": "wooden", "name": "Деревянный сундук", "type": "free", "cooldown": 300},
    {"id": "golden", "name": "Золотой сундук", "type": "free", "cooldown": 600},
    {"id": "sky", "name": "Небесный сундук", "type": "free", "cooldown": 900},
    {"id": "hell", "name": "Адский сундук", "type": "free", "cooldown": 1200},
    {"id": "new_year", "name": "Новогодний сундук", "type": "paid", "price": 500},
    {"id": "birthday", "name": "Деньрожденьческий сундук", "type": "paid", "price": 750},
    {"id": "halloween", "name": "Хеллоуинский сундук", "type": "paid", "price": 1000},
]


class GameState:
    def __init__(self):
        self.coins = 1000
        self.click_power = 1
        self.total_clicks = 0
        self.chests_opened = 0
        self.inventory = []
        self.collection = []
        self.remaining_cooldowns = {"wooden": 0, "golden": 0, "sky": 0, "hell": 0}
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

    def try_open_case(self, case_id: str):
        case = next((c for c in CASES if c["id"] == case_id), None)
        if not case:
            return False, "Сундук не найден"

        if case["type"] == "free":
            if self.remaining_cooldowns.get(case_id, 0) > 0:
                return False, "Сундук ещё перезаряжается"
            self.remaining_cooldowns[case_id] = case["cooldown"]
        else:
            if self.coins < case["price"]:
                return False, "Недостаточно коинов"
            self.coins -= case["price"]

        self.chests_opened += 1
        self.save()
        return True, f"Открыт: {case['name']}!"


state = GameState()