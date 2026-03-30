from tkinter import *

def calculate_product():
    num1 = int(entry1.get())
    num2 = int(entry2.get())
    result = num1 * num2
    result_box.delete("1.0", END)
    result_box.insert(END, "Product = " + str(result))

window = Tk()
window.title("Getting Started with Widgets")
window.geometry("400x300")

desc = Label(window, text="Enter two numbers and click the button to find their product.", bg="#cce5ff")
desc.pack(pady=10)

label1 = Label(window, text="Enter first number:", fg="white", bg="red")
label1.pack()

entry1 = Entry(window)
entry1.pack(pady=5)

label2 = Label(window, text="Enter second number:", fg="white", bg="blue")
label2.pack()

entry2 = Entry(window)
entry2.pack(pady=5)

btn = Button(window, text="Calculate Product", command=calculate_product, bg="green",fg="white")
btn.pack(pady=10)

result_box = Text(window, height=2, width=25)
result_box.pack()

window.mainloop()