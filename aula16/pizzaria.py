import tkinter as tk

class App(tk. Tk):
    def __init__(self):
        super().__init__()
        self.title("Pizzaria do Bairro")
        self.geometry("300x120")

app = App()
app.mainloop()