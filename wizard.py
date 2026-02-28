from tkinter import *
from tkinter import ttk

class StartWizard:
    root = Tk()
    frm = ttk.Frame(root,padding=30)
    frm.grid()
    ttk.Label(frm, text="Welcome! QWAEngine lets'start ").grid(column=0, row=0)
    ttk.Button(frm, text="Open", command=root.destroy).grid(column=1, row=0)
    root.mainloop()