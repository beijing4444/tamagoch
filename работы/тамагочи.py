import time
import threading
import tkinter as tk
from PIL import ImageTk, Image
import customtkinter as ctk
from tkinter import messagebox


class Основа(tk.Tk):
    def __init__(self):
        super().__init__()
        self.geometry("1000x1000")
        self.title("TAMAGOCHI")
        self.iconbitmap()

        self.еда = 0
        self.настроение = 50
        self.энергия = 100
        self.здоровье = 100
        self.running = True

        tk.Frame(bg="lightgray", width=600, height=450).place(x=20, y=50)

        # self.image_path = "happy.jpg"
        # self.image = Image.open(self.image_path)
        #
        # self.image_label = tk.Label(tk.Frame, image=self.photo_image)
        # self.image_label.pack()

        tk.Frame( bg="lightgray", width=200, height=450).place(x=780, y=50)
        # frame1.place(x=780, y=50)
        self.хп = tk.Canvas(bg="red", width=955, height=30)
        self.хп.place(x=20, y=520)
        tk.Canvas(bg="green", width=955, height=30).place(x=20, y=560)
        # canvas.place(x=20, y=560)

        tk.Button( text="еда", width=40, height=5).place(x=20, y=600)
        #button1.place(x=20, y=600)

        tk.Button(text="вода", width=40, height=5).place(x=355, y=600)

        tk.Button(text="энергия", width=40, height=5).place(x=685, y=600)

        tk.Button(text="отдых", width=40, height=5).place(x=685, y=700)

        tk.Button(text="игра", width=40, height=5).place(x=20, y=700)





        self.энерг = tk.Canvas(bg="yellow", width=100, height=30).place(x=20, y=100)

            # threading.Thread(target=self.обнов, daemon=True).start()
            self.энерг_text = self.энерг.create_text(
                20, 15,
                text=f"Здоровье: {self.здоровье}",
                fill="white",
                font=("Arial", 14, "bold")
            )

        def энерг(self):
            self.энерг.itemconfig(
                self.энерг_text,
                text=f"Здоровье: {self.энергия}"
            )

        def обнов(self):
            while self.running:
                time.sleep(0.5)

                self.энергия -= 5

                # безопасное обновление UI
                self.after(0, self.энергия)

                if self.энергия <= 0:
                    self.after(0, lambda: messagebox.showinfo(
                        "время отдохнуть!!!!", "ваш тамагочи устал"
                    ))
                    self.running = False
                    break

    #     threading.Thread(target=self.update_loop, daemon=True).start()
    #     self.хп_text = self.хп.create_text(
    #         477, 15,
    #         text=f"Здоровье: {self.здоровье}",
    #         fill="white",
    #         font=("Arial", 14, "bold")
    #     )
    #
    #
    # def обновить_хп(self):
    #     self.хп.itemconfig(
    #         self.хп_text,
    #         text=f"Здоровье: {self.здоровье}"
    #     )
    #
    # def update_loop(self):
    #     while self.running:
    #         time.sleep(0.5)
    #
    #         self.здоровье -=5
    #
    #         # безопасное обновление UI
    #         self.after(0, self.обновить_хп)
    #
    #         if self.здоровье <= 0:
    #             self.after(0, lambda: messagebox.showinfo(
    #                 "Игра окончена", "Питомец умер 😢"
    #             ))
    #             self.running = False
    #             break
    #

if __name__ == "__main__":
    app = Основа()
    app.mainloop()
