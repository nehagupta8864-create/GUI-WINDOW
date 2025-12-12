# from tkinter import *

root= Tk()
root.mainloop()

# 2
from tkinter import *
root= Tk()
root.title("My First GUI Window")
root.geometry("400x500")
root_label= Label(text= "MY fIRST GUI WINDOW \n I WRITE THE CODE MYSELF \n I STARTED LEARNING CODING AND IT's" \
" FUN IN LEARNING CODING", fg= "black" , bg= "Grey" , font= "calibri 25 bold italic", )
root_label.pack(padx= 20, pady= 40)
root.mainloop()

# 3
from tkinter import *
root= Tk()
root.title("MY GUI WINDOW")
root.geometry("700x800")
root.minsize(300,500)
root.maxsize(2000,2000)
root_label= Label(text= "Harry is a good boy and \n this is his gui", fg= "Pink",
             bg= "black", font= "calibri 25 bold italic", padx= 100, pady= 100 , relief= SUNKEN )
root_label.pack(padx=200, pady=200)

root.mainloop()

#4

from tkinter import *

root= Tk()
root.title("Welcome to Pycharm Community Edition")
root.geometry("700x600")
photo= PhotoImage(file="79.png")
root_label= Label(image= photo)
root_label.pack()

root1_label= Label(text= "PyCharm Community Edition \n Version 2017.2",
                    fg= "black",font= "Arial 18 bold")
root1_label.pack()

root1_label= Label(text= " \n\n *Create New Project \n *Open \n *Check out from Version Control",
                    fg= "black",  font= "Arial 16 bold")
root1_label.pack()
root2_label= Label(text= "*Configure   Get help ", font="Arial 12 bold")
root2_label.pack(anchor="se", side= "bottom")
root.mainloop()
