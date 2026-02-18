import tkinter

#window

window = tkinter.Tk()
window.title("Python Tkinter")
window.minsize(width=300,height=300)

#label

my_label = tkinter.Label(text="this is a label",font=("Arial",20, "italic"))
#my_label.config(bg="black",fg="white")
#my_label.pack(side="top")
#my_label.place(x=0,y=0)
my_label.grid(row=0,column=0)

def click_button():
    user_input = my_entry.get()
    print(user_input)

#button

my_button = tkinter.Button(text="this is a button", command=click_button)
#my_button.pack(side="top")
#my_button.place(x=150-45,y=150-13)
#my_button.update()
#print(my_button.winfo_height())
#print(my_button.winfo_width())
my_button.grid(row=1,column=1)

#entry

my_entry = tkinter.Entry(width=20)
#my_entry.pack(side="top")
#my_entry.place(x=180,y=200)
my_entry.grid(row=2,column=2)

window.mainloop()
