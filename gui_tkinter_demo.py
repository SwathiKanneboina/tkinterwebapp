import tkinter as tk
#the ttk module is imported from tkinter to use modern
#such as combobox amd Treeview
from tkinter import ttk, Spinbox

#the msg box module imported to dispaly
from tkinter import messagebox


#the tk method creates the main application
root = tk.Tk()
root.title("GUI Development in Python - Tkinter")
root.geometry("900x700")
root.iconbitmap(r"C:\Users\Swathi\PycharmProjects\Python1/image1.ico")
def on_button_click():
    messagebox.showinfo("Event Triggered","Button Clicked Successfully")

#this function is used to close the application
#it stops the  tkinter event loops and exit the program
def exit_app():
    root.quit()

#menu() method creates a menu bar object
#multiple drop down menus such as file and help
menu_bar = tk.Menu(root)

#a file menu is created using the menu() metghod
#the tearoff=0 option removes the dashed line at the top
file_menu = tk.Menu(menu_bar,tearoff=0)
file_menu.add_command(label = "Exit",command = exit_app)
menu_bar.add_cascade(label ="File",menu=file_menu)
help_menu = tk.Menu(menu_bar,tearoff=0)
help_menu.add_command(
    label ="About",
    command = lambda:messagebox.showinfo("About","TKinter GUI Demo")
)
menu_bar.add_cascade(label="Help",menu=help_menu)
root.config(menu=menu_bar)
toolbar= tk.Frame(root,bg="lightgray",relief=tk.RAISED,bd=2)
btn_toolbar = tk.Button(toolbar,text="Click Me",command = on_button_click)
btn_toolbar.pack(side=tk.LEFT, padx=2)

toolbar.pack(side=tk.TOP,fill=tk.X)
status_var = tk.StringVar()
status_var.set("Ready")
status_bar = tk.Label(root,textvariable = status_var,bd=1,relief=tk.SUNKEN,anchor = tk.W)
status_bar.pack(side=tk.BOTTOM,fill=tk.X)
main_frame =tk.Frame(root)
main_frame.pack(pady=10)
label = tk.Label(main_frame, text= "Enter Your Name:")
label.grid(row=0,column=0,padx=5,pady=5)
entry =tk.Entry(main_frame)
entry.grid(row=0 ,column=1, padx=5,pady=5)
button = tk.Button(main_frame,text="Submit",command=on_button_click)
button.grid(row=0,column=2,padx=5, pady=5)
scale = tk.Scale(root, from_=0,to=100,orient=tk.HORIZONTAL,label="Volume")
scale.pack(pady=10)
spinbox = tk.Spinbox(root,from_=1,to=10)
spinbox.pack(pady=10)
listbox = tk.Listbox(root, height=4)
listbox.insert(1, "Python")
listbox.insert(2, "java")
listbox.insert(3, "C++")
listbox.pack(pady=10)
combo =ttk.Combobox(root,values =["India","USA","UK","Canada"])
combo.set("Select Country")
combo.pack(pady=10)
columns =("ID","Name","Course")
tree = ttk.Treeview(root, columns=columns,show="headings")
tree.heading("ID", text="ID")
tree.heading("Name", text="Name")
tree.heading("Course", text="Course")
tree.insert("", tk.END,values=(1, "Swathi","Python"))
tree.insert("", tk.END,values=(2, "Sun","Java"))
tree.insert("", tk.END,values=(3, "Harsh","C++"))
tree.insert("", tk.END,values=(4, "Siri","Java"))
tree.pack(pady=10)
canvas = tk.Canvas(root, width=300, height=200, bg="white")
canvas.create_line(10,10, 200, 10, fill="blue",width=2)
canvas.create_rectangle(50, 50, 150, 120, outline="red",width=2)
canvas.pack(pady=10)
root.mainloop()

