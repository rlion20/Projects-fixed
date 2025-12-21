from PythonProject2GUI import GUI
import tkinter as tk

##Main File

if __name__ == "__main__":
    window = tk.Tk()
    gui2 = GUI(window)
    
    window.title("Project 2")


    window.geometry("440x420")


    window.resizable(False, False)

    
    window.mainloop()
    
    
    
