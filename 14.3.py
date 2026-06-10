
import tkinter as tk
from tkinter import messagebox

class Restaurant:
    def __init__(self, name, cuisine):
        self.restaurant_name = name
        self.cuisine_type = cuisine

class IceCreamStand(Restaurant):
    def __init__(self, name, cuisine, flavors=None):
        super().__init__(name, cuisine)
        self.flavors = flavors if flavors is not None else []

    def add_flavor(self, flavor):
        if flavor and flavor not in self.flavors:
            self.flavors.append(flavor)
            return True
        return False

    def remove_flavor(self, flavor):
        if flavor in self.flavors:
            self.flavors.remove(flavor)
            return True
        return False

    def has_flavor(self, flavor):
        return flavor in self.flavors

    def get_flavors(self):
        return self.flavors.copy()

class IceApp:
    def __init__(self, root, shop):
        self.shop = shop
        self.root = root
        self.root.title("Кафе-мороженое")
        self.root.geometry("500x450")
        self.root.configure(bg="#f0f0ff")

        tk.Label(root, text="Кафе-мороженое", font=("Arial", 18, "bold"),
                 bg="#f0f0ff", fg="#aa44aa").pack(pady=10)

        tk.Label(root, text="Сорта мороженого:", font=("Arial", 12),
                 bg="#f0f0ff").pack()
        self.listbox = tk.Listbox(root, height=6, font=("Arial", 10))
        self.listbox.pack(pady=5, padx=20, fill=tk.BOTH)
        self.update_listbox()

        frame = tk.Frame(root, bg="#f0f0ff")
        frame.pack(pady=10)

        self.entry = tk.Entry(frame, width=25, font=("Arial", 10))
        self.entry.pack(side=tk.LEFT, padx=5)

        tk.Button(frame, text="Добавить", command=self.add_flavor,
                  bg="#88ff88", font=("Arial", 10)).pack(side=tk.LEFT, padx=5)
        tk.Button(frame, text="Удалить", command=self.remove_flavor,
                  bg="#ff8888", font=("Arial", 10)).pack(side=tk.LEFT, padx=5)

        frame2 = tk.Frame(root, bg="#f0f0ff")
        frame2.pack(pady=10)

        self.check_entry = tk.Entry(frame2, width=25, font=("Arial", 10))
        self.check_entry.pack(side=tk.LEFT, padx=5)

        tk.Button(frame2, text="Проверить", command=self.check_flavor,
                  bg="#ffff88", font=("Arial", 10)).pack(side=tk.LEFT, padx=5)

        tk.Button(root, text="Информация о ресторане", command=self.show_info,
                  bg="#aaaaff", font=("Arial", 11), width=25).pack(pady=15)

        tk.Button(root, text="Выход", command=root.quit,
                  bg="#cccccc", font=("Arial", 10), width=15).pack()

    def update_listbox(self):
        self.listbox.delete(0, tk.END)
        for flavor in self.shop.get_flavors():
            self.listbox.insert(tk.END, flavor)

    def add_flavor(self):
        flavor = self.entry.get().strip()
        if flavor:
            if self.shop.add_flavor(flavor):
                self.update_listbox()
                messagebox.showinfo("Успех", f"Сорт '{flavor}' добавлен")
                self.entry.delete(0, tk.END)
            else:
                messagebox.showwarning("Ошибка", "Такой сорт уже есть")
        else:
            messagebox.showwarning("Ошибка", "Введите название")

    def remove_flavor(self):
        selected = self.listbox.curselection()
        if selected:
            flavor = self.listbox.get(selected[0])
            self.shop.remove_flavor(flavor)
            self.update_listbox()
            messagebox.showinfo("Успех", f"Сорт '{flavor}' удалён")
        else:
            messagebox.showwarning("Ошибка", "Выберите сорт для удаления")

    def check_flavor(self):
        flavor = self.check_entry.get().strip()
        if flavor:
            if self.shop.has_flavor(flavor):
                messagebox.showinfo("Результат", f"Сорт '{flavor}' есть в наличии")
            else:
                messagebox.showinfo("Результат", f"Сорта '{flavor}' нет")
            self.check_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Ошибка", "Введите название")

    def show_info(self):
        info = f"Ресторан: {self.shop.restaurant_name}\nКухня: {self.shop.cuisine_type}"
        messagebox.showinfo("Информация", info)

if __name__ == "__main__":
    shop = IceCreamStand("Мороженое", "Десертная", ["Ванильное", "Шоколадное", "Клубничное"])
    root = tk.Tk()
    app = IceApp(root, shop)
    root.mainloop()
