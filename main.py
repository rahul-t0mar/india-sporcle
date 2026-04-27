import turtle
import pandas


screen = turtle.Screen()
screen.title("States of India Game")
image = "Map_of_India.gif"
turtle.addshape(image)
turtle.shape(image)


data = pandas.read_csv("states.csv")
state_list = data.state.to_list()
guessed_state = []
unguessed_state = []

while len(guessed_state) <= 28:
    answer_state = screen.textinput(title=f"{len(guessed_state)}/28 States Correct",
                                    prompt="Guess another state:").title()
    if answer_state == "Exit":
        unguessed_state = [state for state in state_list if state not in guessed_state]
        # for states in state_list:
        #     if states not in guessed_state:   #changing it using list comprehension
        #         unguessed_state.append(states)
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

