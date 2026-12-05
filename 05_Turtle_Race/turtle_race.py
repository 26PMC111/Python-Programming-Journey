from turtle import Turtle,Screen
import random
race_on = False
screen = Screen()
screen.setup(width=500 , height=400)
user_bet = screen.textinput(title="Guess a winner",prompt="Choose a color(red/orange/yellow/blue/green/purple):")
colors = ["red", "orange", "yellow", "blue", "green", "purple"]
y_positions = [0,60,120,180,-60,-120]
all_turtles = []
for i in range(0,6):
    tim = Turtle(shape="turtle")
    tim.penup()
    tim.color(colors[i])
    tim.goto(x = -240 , y = y_positions[i])
    all_turtles.append(tim)

if user_bet:
    race_on= True

while race_on:
    for j in all_turtles:
        if j.xcor() >230:
            race_on = False
            winning_color = j.pencolor()
            if winning_color == user_bet:
                print(f"You Won.The {winning_color} turtle is the winner")
            else:
                print(f"You lose.The {winning_color} turtle is the winner")
        speed = random.randint(0,10)
        j.forward(speed)

screen.exitonclick()