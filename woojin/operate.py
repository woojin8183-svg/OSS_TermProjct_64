import tkinter as tk
from tkinter import simpledialog

import gui


def main() -> None:
    root = tk.Tk()
    root.withdraw()

    seed = simpledialog.askinteger(
        "Seed Money Setup",
        "Enter your initial seed money (default: 1000):",
        initialvalue=1000,
        minvalue=100,
        parent=root,
    )
    root.destroy()

    gui.run_gui(initial_money=seed if seed else 1000)


if __name__ == "__main__":
    main()