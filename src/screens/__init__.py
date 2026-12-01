from .chests import build_screen as build_chests_screen
from .inventory import build_screen as build_inventory_screen
from .clicker import build_screen as build_clicker_screen
from .collection import build_screen as build_collection_screen

__all__ = [
    "build_chests_screen",
    "build_inventory_screen",
    "build_clicker_screen",
    "build_collection_screen",
]