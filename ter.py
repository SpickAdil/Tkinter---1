from tkinter import *

window = Tk()
window.title('Tkinter page')
window.geometry('400x400')


greeting = Label(text="Hello person", fg="blue", bg='white')
button = Button(text='Click Me', bg='black', fg='green')
entry = Entry(fg='blue', bg='green', width='60')
greeting.pack()
button.pack()
entry.pack()

frame = Frame(master=window, relief=RAISED, borderwidth=3)
frame.pack()
label =Label(master=frame, text='Sample frame')
label.pack()

textbox = Text(fg='blue', bg='white')
textbox.pack()
window.mainloop()