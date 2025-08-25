from turtle import Screen, Turtle
from random import randint

class Breakout:
    def __init__(self):
        self.screen = Screen()
        self.screen.setup(width=1000, height=800)
        self.screen.bgcolor("black")
        self.screen.tracer(0)

        self.paddle = Turtle("square")
        self.paddle.penup()
        self.paddle.color("white")
        self.paddle.shapesize(stretch_wid=1, stretch_len=6)
        self.paddle.goto(0, -370)

        self.ball = Turtle("circle")
        self.ball.penup()
        self.ball.color("white")
        self.ball.goto(0, -340)

        self.x_move = randint(-6, 6) or 4
        self.y_move = 6

        self.blocks = []
        self.block_drawer = Turtle("square")
        self.block_drawer.penup()
        self.block_drawer.color("white")
        self.block_drawer.shapesize(stretch_wid=1, stretch_len=3)
        self.create_blocks()

        self.screen.listen()
        self.screen.onkey(self.move_paddle_left, "Left")
        self.screen.onkey(self.move_paddle_right, "Right")
        self.screen.onkey(self.start_ball, "space")

        self.screen.update()
        self.screen.mainloop()

    def move_paddle_left(self):
        if self.paddle.xcor() > -450:
            self.paddle.setx(self.paddle.xcor() - 40)

    def move_paddle_right(self):
        if self.paddle.xcor() < 450:
            self.paddle.setx(self.paddle.xcor() + 40)

    def create_blocks(self):
        block_x = -460
        block_y = 0
        for row in range(8):
            for col in range(14):
                self.block_drawer.goto(block_x, block_y)
                stamp_id = self.block_drawer.stamp()
                self.blocks.append((block_x, block_y, stamp_id))
                block_x += 70
            block_y += 25
            block_x = -460

    def start_ball(self):
        self.move_ball()

    def move_ball(self):
        new_x = self.ball.xcor() + self.x_move
        new_y = self.ball.ycor() + self.y_move
        self.ball.goto(new_x, new_y)

        if self.ball.xcor() > 480 or self.ball.xcor() < -480:
            self.x_move *= -1
        if self.ball.ycor() > 380:
            self.y_move *= -1

        if self.ball.ycor() < -360 and (self.paddle.xcor() - 70 < self.ball.xcor() < self.paddle.xcor() + 70):
            self.y_move *= -1

        for block in self.blocks[:]:
            bx, by, stamp_id = block
            if (bx - 35 < self.ball.xcor() < bx + 35) and (by - 15 < self.ball.ycor() < by + 15):
                self.y_move *= -1
                self.block_drawer.clearstamp(stamp_id)
                self.blocks.remove(block)
                break

        if self.ball.ycor() < -400:
            self.screen.bye()
            return

        self.screen.update()
        self.screen.ontimer(self.move_ball, 20)


Breakout()
