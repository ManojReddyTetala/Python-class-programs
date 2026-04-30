import tkinter as tk

def click():
  print("Button Clicked")
root = tk.Tk()
root.geometry("300x200")

button = tk.Button(root,text="click Me" , command = click )
button.pack()

root.mainloop()
