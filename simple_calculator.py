import tkinter as tk

#when click input put at the and
def click(value):
    entry.insert(tk.END, value)

#set title
root = tk.Tk()
root.title("calculator")

#set entry
entry = tk.Entry(root, width=20, font=("Arial", 18))
entry.config(state="normal")
entry.grid(row=0, column=0, columnspan=4)

#buttons 0-9
button1 = tk.Button(root, text="1", width=5, height=2, font=("Arial", 14),
                    command=lambda: click("1"))
button1.grid(row=1, column=0)
button2 = tk.Button(root, text="2", width=5, height=2, font=("Arial", 14),
                    command=lambda: click("2"))
button2.grid(row=1, column=1)
button3 = tk.Button(root, text="3", width=5, height=2, font=("Arial", 14),
                    command=lambda: click("3"))
button3.grid(row=1, column=2)
button4 = tk.Button(root, text="4", width=5, height=2, font=("Arial", 14),
                    command=lambda: click("4"))
button4.grid(row=2, column=0)
button5 = tk.Button(root, text="5", width=5, height=2, font=("Arial", 14),
                    command=lambda: click("5"))
button5.grid(row=2, column=1)
button6 = tk.Button(root, text="6", width=5, height=2, font=("Arial", 14),
                    command=lambda: click("6"))
button6.grid(row=2, column=2)
button7 = tk.Button(root, text="7", width=5, height=2, font=("Arial", 14),
                    command=lambda: click("7"))
button7.grid(row=3, column=0)
button8 = tk.Button(root, text="8", width=5, height=2, font=("Arial", 14),
                    command=lambda: click("8"))
button8.grid(row=3, column=1)
button9 = tk.Button(root, text="9", width=5, height=2, font=("Arial", 14),
                    command=lambda: click("9"))
button9.grid(row=3, column=2)
button0 = tk.Button(root, text="0", width=5, height=2, font=("Arial", 14),
                    command=lambda: click("0"))
button0.grid(row=4, column=0)

#button +, -, /, *
button_plus = tk.Button(root, text="+", width=5, height=2, font=("Arial", 14),
                        command=lambda: click("+"))
button_plus.grid(row=1, column=3)
button_minus = tk.Button(root, text="-", width=5, height=2, font=("Arial", 14),
                         command=lambda: click("-"))
button_minus.grid(row=2, column=3)
button_divide = tk.Button(root, text="/", width=5, height=2, font=("Arial", 14),
                          command=lambda: click("/"))
button_divide.grid(row=3, column=3)
button_multiplication = tk.Button(root, text="*", width=5, height=2, font=("Arial", 14),
                                  command=lambda: click("*"))
button_multiplication.grid(row=4, column=3)

#button del, eq
def delete():
    current_text = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current_text[:-1])
button_delete = tk.Button(root, text="del", width=5, height=2, font=("Arial", 14),
                          command=delete)
button_delete.grid(row=4, column=1)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "error")
button_equal = tk.Button(root, text="=", width=5, height=2, font=("Arial", 14),
                         command=calculate)
button_equal.grid(row=4, column=2)

root.mainloop()