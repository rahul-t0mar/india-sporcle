import turtle
import pandas
import tkinter as tk

screen = turtle.Screen()
screen.title("States of India Game")

# Maximize the turtle window
root = screen.getcanvas().winfo_toplevel()
try:
    root.state("zoomed")          # Works on Windows
except tk.TclError:
    root.attributes("-zoomed", True)   # Works on Linux

image = "Map_of_India.gif"
turtle.addshape(image)
turtle.shape(image)

data = pandas.read_csv("states.csv")
state_list = data.state.to_list()
guessed_state = []
unguessed_state = []


def ask_state(title, prompt):
    """Custom input box positioned on the left side of the screen."""
    result = {"value": None}

    win = tk.Toplevel(root)
    win.title(title)
    win.geometry("300x100+50+300")
    win.attributes("-topmost", True)

    tk.Label(win, text=prompt).pack(pady=5)
    entry = tk.Entry(win, width=30)
    entry.pack(pady=5)
    entry.focus_set()

    def submit(event=None):
        result["value"] = entry.get()
        win.destroy()

    entry.bind("<Return>", submit)
    tk.Button(win, text="OK", command=submit).pack()

    win.grab_set()
    win.wait_window()
    return result["value"]


while len(guessed_state) <= 28:
    answer_state = ask_state(
        title=f"{len(guessed_state)}/28 States Correct",
        prompt="Guess another state:"
    )

    if answer_state is None:
        continue

    answer_state = answer_state.title()

    if answer_state == "Exit":
        unguessed_state = [state for state in state_list if state not in guessed_state]
        new_data = pandas.DataFrame(unguessed_state)
        new_data.to_csv("States to learn.csv")
        break

    if answer_state in state_list:
        guessed_state.append(answer_state)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        t.color("black")
        data_state = data[data.state == answer_state]
        t.goto(data_state.x.item(), data_state.y.item())
        t.write(data_state.state.item())import turtle
import pandas
import tkinter as tk

screen = turtle.Screen()
screen.title("States of India Game")

# Maximize the turtle window
root = screen.getcanvas().winfo_toplevel()
try:
    root.state("zoomed")          # Works on Windows
except tk.TclError:
    root.attributes("-zoomed", True)   # Works on Linux

image = "Map_of_India.gif"
turtle.addshape(image)
turtle.shape(image)

data = pandas.read_csv("states.csv")
state_list = data.state.to_list()
guessed_state = []
unguessed_state = []


def ask_state(title, prompt):
    """Custom input box positioned on the left side of the screen."""
    result = {"value": None}

    win = tk.Toplevel(root)
    win.title(title)
    win.geometry("300x100+50+300")
    win.attributes("-topmost", True)

    tk.Label(win, text=prompt).pack(pady=5)
    entry = tk.Entry(win, width=30)
    entry.pack(pady=5)
    entry.focus_set()

    def submit(event=None):
        result["value"] = entry.get()
        win.destroy()

    entry.bind("<Return>", submit)
    tk.Button(win, text="OK", command=submit).pack()

    win.grab_set()
    win.wait_window()
    return result["value"]


while len(guessed_state) <= 28:
    answer_state = ask_state(
        title=f"{len(guessed_state)}/28 States Correct",
        prompt="Guess another state:"
    )

    if answer_state is None:
        continue

    answer_state = answer_state.title()

    if answer_state == "Exit":
        unguessed_state = [state for state in state_list if state not in guessed_state]
        new_data = pandas.DataFrame(unguessed_state)
        new_data.to_csv("States to learn.csv")
        break

    if answer_state in state_list:
        guessed_state.append(answer_state)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        t.color("black")
        data_state = data[data.state == answer_state]
        t.goto(data_state.x.item(), data_state.y.item())
        t.write(data_state.state.item())import turtle
import pandas
import tkinter as tk

screen = turtle.Screen()
screen.title("States of India Game")

# Maximize the turtle window
root = screen.getcanvas().winfo_toplevel()
try:
    root.state("zoomed")          # Works on Windows
except tk.TclError:
    root.attributes("-zoomed", True)   # Works on Linux

image = "Map_of_India.gif"
turtle.addshape(image)
turtle.shape(image)

data = pandas.read_csv("states.csv")
state_list = data.state.to_list()
guessed_state = []
unguessed_state = []


def ask_state(title, prompt):
    """Custom input box positioned on the left side of the screen."""
    result = {"value": None}

    win = tk.Toplevel(root)
    win.title(title)
    win.geometry("300x100+50+300")
    win.attributes("-topmost", True)

    tk.Label(win, text=prompt).pack(pady=5)
    entry = tk.Entry(win, width=30)
    entry.pack(pady=5)
    entry.focus_set()

    def submit(event=None):
        result["value"] = entry.get()
        win.destroy()

    entry.bind("<Return>", submit)
    tk.Button(win, text="OK", command=submit).pack()

    win.grab_set()
    win.wait_window()
    return result["value"]


while len(guessed_state) <= 28:
    answer_state = ask_state(
        title=f"{len(guessed_state)}/28 States Correct",
        prompt="Guess another state:"
    )

    if answer_state is None:
        continue

    answer_state = answer_state.title()

    if answer_state == "Exit":
        unguessed_state = [state for state in state_list if state not in guessed_state]
        new_data = pandas.DataFrame(unguessed_state)
        new_data.to_csv("States to learn.csv")
        break

    if answer_state in state_list:
        guessed_state.append(answer_state)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        t.color("black")
        data_state = data[data.state == answer_state]
        t.goto(data_state.x.item(), data_state.y.item())
        t.write(data_state.state.item())import turtle
import pandas
import tkinter as tk

screen = turtle.Screen()
screen.title("States of India Game")

# Maximize the turtle window
root = screen.getcanvas().winfo_toplevel()
try:
    root.state("zoomed")          # Works on Windows
except tk.TclError:
    root.attributes("-zoomed", True)   # Works on Linux

image = "Map_of_India.gif"
turtle.addshape(image)
turtle.shape(image)

data = pandas.read_csv("states.csv")
state_list = data.state.to_list()
guessed_state = []
unguessed_state = []


def ask_state(title, prompt):
    """Custom input box positioned on the left side of the screen."""
    result = {"value": None}

    win = tk.Toplevel(root)
    win.title(title)
    win.geometry("300x100+50+300")
    win.attributes("-topmost", True)

    tk.Label(win, text=prompt).pack(pady=5)
    entry = tk.Entry(win, width=30)
    entry.pack(pady=5)
    entry.focus_set()

    def submit(event=None):
        result["value"] = entry.get()
        win.destroy()

    entry.bind("<Return>", submit)
    tk.Button(win, text="OK", command=submit).pack()

    win.grab_set()
    win.wait_window()
    return result["value"]


while len(guessed_state) <= 28:
    answer_state = ask_state(
        title=f"{len(guessed_state)}/28 States Correct",
        prompt="Guess another state:"
    )

    if answer_state is None:
        continue

    answer_state = answer_state.title()

    if answer_state == "Exit":
        unguessed_state = [state for state in state_list if state not in guessed_state]
        new_data = pandas.DataFrame(unguessed_state)
        new_data.to_csv("States to learn.csv")
        break

    if answer_state in state_list:
        guessed_state.append(answer_state)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        t.color("black")
        data_state = data[data.state == answer_state]
        t.goto(data_state.x.item(), data_state.y.item())
        t.write(data_state.state.item())
