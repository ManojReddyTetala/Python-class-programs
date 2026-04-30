import tkinter
speed(100)
bgcolor("black")
colors = ["violet" , "indigo" , "blue" , "green" , "orange" , "red" ,"yellow"]
hideturtle()
for i in range(122) :
  goto(0,0)
  color(colors[i%7])
  forward(130)
  left(5)
  circle(30)
  forward(360)
  right(180)
done()
