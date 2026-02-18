from tkinter import *

#WINDOW

window = Tk()
window.title("tkinter Python")
window.minsize(width=600,height=600)
window.config(padx=20,pady=20)

#LABEL

label = Label(text="my label")
label.config(bg="grey")
label.config(fg="black")
label.config(padx=10,pady=10)
label.pack()

def button_clicked():
    print("button clicked")
    print(text.get("1.0",END))

#BUTTON

button = Button(text="Button", command=button_clicked)
button.config(padx=10,pady=10)
button.pack()

#ENTRY

entry = Entry(width=20)
entry.pack()

#TEXT

text = Text(width=30,height=5)
text.pack()

#SCALE

def scale_selected(value):
    print(value)

scale = Scale(from_=0,to=50, command=scale_selected)
scale.pack()

#SPINBOX

def spinbox_selected():
    print(spinbox.get())

spinbox = Spinbox(from_=0,to=50,command=spinbox_selected)
spinbox.pack()

#CHECKBUTTON

def checkbutton_selected():
    print(check_state.get())

check_state = IntVar()
checkbutton = Checkbutton(text="check",variable=check_state,command=checkbutton_selected)
checkbutton.pack()

#RADIOBUTTON

def radio_selected():
    print(radio_checked_state.get())

radio_checked_state = IntVar()
radio_button1 = Radiobutton(text="1. option",value=10,variable=radio_checked_state,command=radio_selected)
radio_button1.pack()
radio_button2 = Radiobutton(text="2. option",value=20,variable=radio_checked_state,command=radio_selected)
radio_button2.pack()

#LISTBOX

def listbox_selected(event):
    print(listbox.get(listbox.curselection()))

listbox = Listbox()
name_list = ["Burak", "ABC", "123", "A1B2C3"]

for i in range(len(name_list)):
    listbox.insert(i,name_list[i])

listbox.bind("<<ListboxSelect>>",listbox_selected)

listbox.pack()

window.mainloop()