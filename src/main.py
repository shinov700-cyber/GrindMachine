import customtkinter as ctk

# Настройки внешнего вида
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Создаём главное окно
app = ctk.CTk()
app.title("Grind Machine")
app.geometry("1000x700")
app.resizable(False, False)

# Заголовок
title_label = ctk.CTkLabel(
    app, 
    text="Grind Machine", 
    font=ctk.CTkFont(size=32, weight="bold")
)
title_label.pack(pady=40)

# Запускаем приложение
app.mainloop()