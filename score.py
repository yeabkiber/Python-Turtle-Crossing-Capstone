from turtle import Turtle

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.goto(-260,260)
        self.score = 0

    def write_on_screen(self):
        self.clear()
        self.write(f'Level:{self.score}',font=('courier',20,'normal'))

    def game_over(self):
        self.goto(-100,0)
        self.write('GAME OVER! \n THANK YOU FOR PLAYING!',align='left',font=('courier', 15,'normal'))