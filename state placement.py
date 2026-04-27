'''
This following code is for the determination of location of state for csv file in the code
when you need to enter it according to your own game and choice and any country you want to
make the game for.
'''
import turtle

screen = turtle.Screen()
screen.title("States of India Game")
image = "Map_of_India.gif"
turtle.addshape(image)
turtle.shape(image)

def get_mouse_click_cor(x,y):
    print(x,y)

turtle.onscreenclick(get_mouse_click_cor)
turtle.mainloop()
