from turtle import Turtle,Screen
import pandas

screen = Screen()
turtle = Turtle()
screen.title("US-State guess game")

data = pandas.read_csv("50_states.csv")

image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)
correct_ans = 0

states = data["state"].tolist()
answered_states = []

while correct_ans < len(states):
    user_input = screen.textinput(title=f"Guess : {correct_ans}/50", prompt="What's another state name you Know??").title()
    if user_input == "Exit":
        break
    if user_input in states:
        correct_ans += 1
        answered_states.append(user_input)
        state_data = data[data["state"] == user_input]
        t = Turtle()
        t.hideturtle()
        t.penup()
        t.goto(int(state_data.x), int(state_data.y))
        t.write(user_input)

# create a csv file to learn new states
learned = []
for state in states:
    if state in answered_states:
        continue
    else:
        learned.append(state)

df = pandas.DataFrame(learned)
df.to_csv("Homework.csv")


