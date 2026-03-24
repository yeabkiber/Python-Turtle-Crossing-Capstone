import time
from turtle import Screen
from tim import Tim
from movingturtles import MovingTurtles
from score import Score
# import random


COLORS = ['red','blue','green','purple','orange','gray']
all_turtles = []
SPEED = 0.5


# Screen related settings
screen = Screen()
screen.setup(width= 600, height= 600)
screen.title('The Turtle Crossing Game')
screen.tracer(0)

# Creating the one and the only turtle which only moves forward
tim = Tim()


# Let's display our current level
score = Score()
score.write_on_screen()

# Creating the moving turtles
# for _ in range(20):
#     moving_turtles = MovingTurtles((random.randint(-280,600),random.randint(-240,240)))
#     moving_turtles.color(COLORS[random.randint(0,5)])
#     all_turtles.append(moving_turtles)

car = MovingTurtles()

# Let the screen listen
screen.listen()
screen.onkey(fun=tim.up,key='Up')


# The condition in order to play the game or else to stop the game so when the turtle collides let's end the game!
game_is_on = True

while game_is_on:
    time.sleep(SPEED)
    screen.update()
    car.create_car()
    car.move_car()
    # for _ in all_turtles:
    #     _.forward(20)

    for i in car.all_cars:
        if tim.distance(i) < 25:
            score.game_over()
            print('Game Over')
            game_is_on = False

    if tim.ycor() > 270:
        tim.goto(0,-280)
        score.score += 1
        score.write_on_screen()
        SPEED *= 0.5

    # for i in range(20):
    #     if all_turtles[i].xcor() < -350:
    #         all_turtles[i].goto(random.randint(320,600),random.randint(-240,240))





screen.exitonclick()