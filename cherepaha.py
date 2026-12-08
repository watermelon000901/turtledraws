from turtle import *
hideturtle()
# n = 1
speed(0)
# bgcolor('black')
# colors = ['red','green','white']
# for i in range(300):
#     pencolor(colors[i%3])
#     forward(n)
#     left(59)
#     n += 1
n2 = 20
bgcolor('black')
colors = ['red','green','white']
def flower(n):
    for i in range(2):
        circle(n2,120)
        left(60)

for i in range(12):
    for n in range(5):
        pencolor(colors[i%3])
        flower(n2)
        n2 += 10
    right(30)
    n2 = 20












exitonclick()
