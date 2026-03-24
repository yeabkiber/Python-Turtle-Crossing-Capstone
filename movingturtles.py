import random
from turtle import Turtle

MOVING_DISTANCE = 10
COLORS = ['red','blue','green','purple','orange','gray']

class MovingTurtles(Turtle):
    def __init__(self):
        super().__init__()
        # self.shapesize(stretch_len= 2)
        # self.setheading(180)
        # self.penup()
        # self.goto(position)
        # self.speed(10)
        # self.move_forward()
        self.all_cars = []
        self.hideturtle()

    def create_car(self):
        random_choice = random.randint(1,6)
        if random_choice == 1:
            new_car = Turtle('square')
            new_car.color(random.choice(COLORS))
            new_car.shapesize(stretch_len= 2)
            new_car.setheading(180)
            new_car.penup()
            random_y = random.randint(-240,240)
            new_car.goto(300,random_y)
            self.all_cars.append(new_car)

    def move_car(self):
        for car in self.all_cars:
            car.forward(MOVING_DISTANCE)





    # def move_forward(self):
    #     for i in range(100):
    #         self.forward(10)
