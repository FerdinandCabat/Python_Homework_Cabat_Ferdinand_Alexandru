import tkinter as tk
from tkinter import messagebox
from core.logic import factorial, fibonacci, power
from core.db import init_db, log_request


def show_result(title, message):
    messagebox.showinfo(title, message)


def handle_fact():
    try:
        n = int(entry.get())
        result = factorial(n)
        log_request("fact", str(n), str(result))
        show_result("Factorial", f"Factorial({n}) = {result}")
    except Exception as e:
        show_result("Eroare", str(e))


def handle_fib():
    try:
        n = int(entry.get())
        result = fibonacci(n)
        log_request("fib", str(n), str(result))
        show_result("Fibonacci", f"Fibonacci({n}) = {result}")
    except Exception as e:
        show_result("Eroare", str(e))


def handle_pow():
    try:
        base = float(entry.get())
        exp = int(entry2.get())
        result = power(base, exp)
        log_request("pow", f"{base},{exp}", str(result))
        show_result("Putere", f"{base}^{exp} = {result}")
    except Exception as e:
        show_result("Eroare", str(e))


init_db()

root = tk.Tk()
root.title("Math CLI – Interfata Grafica")
root.geometry("400x250")

label = tk.Label(root, text="Introdu un număr (n sau base):")
label.pack()

entry = tk.Entry(root)
entry.pack()

label2 = tk.Label(root, text="Exponent (doar pentru pow):")
label2.pack()

entry2 = tk.Entry(root)
entry2.pack()

btn_fact = tk.Button(root, text="Factorial", command=handle_fact)
btn_fact.pack(pady=5)

btn_fib = tk.Button(root, text="Fibonacci", command=handle_fib)
btn_fib.pack(pady=5)

btn_pow = tk.Button(root, text="Putere", command=handle_pow)
btn_pow.pack(pady=5)

root.mainloop()

