import tkinter as tk  

TEMP = tk.Tk()  
TEMP.title("HOTSTAR")  
TEMP.geometry("450x450")   

label = tk.Label(TEMP, text="HELLO!!! USER WELCOME TO OUR PAGE")   
label.pack()  

TEMP.mainloop()  # Corrected from root.mainloop() to TEMP.mainloop()

