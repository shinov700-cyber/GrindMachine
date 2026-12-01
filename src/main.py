import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Grind Machine")
app.geometry("1100x700")
app.resizable(False, False)

# ===== Боковая панель =====
sidebar = ctk.CTkFrame(app, width=200, corner_radius=0)
sidebar.pack(side="left", fill="y")

# Название игры в сайдбаре
logo_label = ctk.CTkLabel(
    sidebar, 
    text="Grind Machine", 
    font=ctk.CTkFont(size=20, weight="bold")
)
logo_label.pack(pady=25, padx=10)

# Кнопки навигации
btn_chests = ctk.CTkButton(sidebar, text="Сундуки", width=160, height=40)
btn_chests.pack(pady=8, padx=20)

btn_inventory = ctk.CTkButton(sidebar, text="Инвентарь", width=160, height=40)
btn_inventory.pack(pady=8, padx=20)

btn_clicker = ctk.CTkButton(sidebar, text="Кликер", width=160, height=40)
btn_clicker.pack(pady=8, padx=20)

btn_upgrader = ctk.CTkButton(sidebar, text="Апгрейдер", width=160, height=40)
btn_upgrader.pack(pady=8, padx=20)

btn_collection = ctk.CTkButton(sidebar, text="Коллекция", width=160, height=40)
btn_collection.pack(pady=8, padx=20)

btn_profile = ctk.CTkButton(sidebar, text="Профиль", width=160, height=40)
btn_profile.pack(pady=8, padx=20)

# ===== Основная область =====
main_frame = ctk.CTkFrame(app, corner_radius=0)
main_frame.pack(side="right", fill="both", expand=True)

# Временный текст
welcome_label = ctk.CTkLabel(
    main_frame, 
    text="Добро пожаловать в Grind Machine!\nВыберите раздел слева",
    font=ctk.CTkFont(size=22),
    justify="center"
)
welcome_label.pack(expand=True)

app.mainloop()