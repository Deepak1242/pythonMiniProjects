import json
from tkinter import *
from tkinter import messagebox
from json import *
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

nr_letters = random.randint(8, 10)
nr_symbols = random.randint(2, 4)
nr_numbers = random.randint(2, 4)

password_list = []

for char in range(nr_letters):
  password_list.append(random.choice(letters))

for char in range(nr_symbols):
  password_list += random.choice(symbols)

for char in range(nr_numbers):
  password_list += random.choice(numbers)

random.shuffle(password_list)

password = ""
for char in password_list:
  password += char


def generate():

    global password
    text_fields3.insert(0.1,password)


def find_password():
    website = text_fields1.get(1.0,END)[:-1]
    try:
        with open("user_info.json") as file:
            data = json.load(file)
    except FileNotFoundError:
        messagebox.showinfo(title="Error", message="No Data Found")
    else:
        if website in data:
           email = data[website]["email"]
           password = data[website]["passwords"]
           messagebox.showinfo(title=website,message=f"Email:{email}\n Password: {password}")
        else:
            messagebox.showinfo(title=website, message=f"No such Entry is present in Database for {website}!!")
# ---------------------------- SAVE PASSWORD ------------------------------- #
def clicked():
    website = text_fields1.get(1.0,END)[:-1]
    email = text_fields2.get(1.0,END)[:-1]
    passwords = text_fields3.get(1.0,END)[:-1]

    new_data = {
        website: {
            "email": email,
            "passwords": passwords
        }
    }
    if website == "" and passwords == "":
        messagebox.showerror(title="Error", message="Enter the required Fields")
    else:

        confirm = messagebox.askokcancel(title=website , message= f"These are the Detailed Entered: \nEmail : {email}" f"\nPassword : {passwords} \n is it ok to save")

        if confirm:
            with open("user_info.json",mode='r') as user_info:
                # user_info.write(f"{website} || {email} || {passwords}\n")

                try:
                    user_data = json.load(user_info)

                    # append old file with new feature
                    user_data.update(new_data)
                except JSONDecodeError:
                    with open("user_info.json",mode='w')as user_info:
                        json.dump(new_data,user_info,indent=4)
                else:    # finally write the file
                    with open("user_info.json", mode='w') as user_info:
                        json.dump(user_data,user_info,indent=4)

                        text_fields1.delete(1.0,END)
                        text_fields3.delete(1.0,END)
# ---------------------------- UI SETUP ------------------------------- #


window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = Canvas(height=200, width=200)
logo_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100,image=logo_img)
canvas.grid(row = 0 ,column = 1)

label1 = Label(text="Website : ")
label1.grid(row = 1, column = 0)
label2 = Label(text="Email/Username : ")
label2.grid(row = 2, column = 0)
label3 = Label(text="password : ")
label3.grid(row = 3, column = 0)

button1 = Button(text="Generate Password",command=generate)
button1.grid(row = 3, column = 2)
button3 = Button(text="Search",width=13,command=find_password)
button3.grid(row = 1, column = 2)
button2 = Button(text="Add",width=36,command=clicked)
button2.grid(row = 4, column = 1, columnspan = 2 )

text_fields1 = Text(height=1, width=27)
text_fields1.focus()
text_fields1.grid(row = 1, column = 1,)
text_fields2 = Text(height=1, width=50)
text_fields2.insert(1.0,"bhagatdeepak1242@gmail.com")
text_fields2.grid(row = 2, column = 1,columnspan = 2)
text_fields3 = Text(height=1, width=28)
text_fields3.grid(row = 3, column = 1)


window.mainloop()



