import tkinter
from tkinter import ttk, messagebox
import sqlite3
import os
print(os.path.abspath("reviews.db"))
def submit_func():
    connection = sqlite3.connect("reviews.db")
    cursor = connection.cursor()

    cursor.execute(
        '''
         CREATE TABLE IF NOT EXISTS BOOKS(
         BookTitle TEXT,
         Author TEXT,
         Genre TEXT,
         Review TEXT
         )
        '''
    )
    book = (Book_title_entry.get(), Author_label_entry.get(), Genre_combobox.get(), Review_Entrybox.get("1.0", tkinter.END).strip())
    cursor.execute("INSERT INTO BOOKS (BookTitle, Author, Genre, Review)  VALUES (?,?,?,?)", book)
    connection.commit()
    connection.close()
    messagebox.showinfo("Success","Data successfully entered")

def    clear_func():
    Book_title_entry.delete(0, tkinter.END)
    Author_label_entry.delete(0, tkinter.END)
    Genre_combobox.set("")
    Review_Entrybox.delete("1.0", tkinter.END)
    checkbox_var.set(0)

window = tkinter.Tk()
window.title("Book Review App")
frame = tkinter.Frame(window)
frame.pack()

Book_title_label = tkinter.Label(frame, text="Book Title")
Book_title_label.grid(row = 0, column=7)

Book_title_entry = tkinter.Entry(frame)
Book_title_entry.grid(row=1, column=7)

Author_label = tkinter.Label(frame, text="Author")
Author_label.grid(row = 2, column=7)

Author_label_entry = tkinter.Entry(frame)
Author_label_entry.grid(row=3, column=7)

Genre_Name_label = tkinter.Label(frame, text="Genre")
Genre_Name_label.grid(row=4, column=7)

Genre_combobox = ttk.Combobox(frame , values =["Fiction", "Non-Fiction","Fantasy", "Sci-fi","Romance"])
Genre_combobox.grid(row=5, column=7)

Review_label = tkinter.Label(frame, text="Your Review")
Review_label.grid(row=6, column=7)

Review_Entrybox = tkinter.Text(frame, height=5,width=33)
Review_Entrybox.grid(row=7, column=7)

checkbox_var = tkinter.IntVar()


review_checkbox = tkinter.Checkbutton(frame, text="I confirm this is my honest review.", variable= checkbox_var)
review_checkbox.grid(row=8,column=7)

submit_button = tkinter.Button(frame, text="Submit Review" , fg="green" , cursor="hand2", command=submit_func)
submit_button.grid(row=9, column=7)

clear_form_button = tkinter.Button(frame, text="Clear Form", bg="red", command=clear_func , cursor="hand2")
clear_form_button.grid(row=10, column=7)





window.mainloop()
