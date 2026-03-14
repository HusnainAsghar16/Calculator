from tkinter import *
import math as mt

# --- Configuration & Colors ---
button_values = [
    ["AC", "+/-", "%", "÷"], 
    ["7", "8", "9", "×"], 
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="],
    ["x²", "x^n", "sin", "cos"],
    ["tan", "pi", "", ""]
]

right_symbols = ["÷", "×", "-", "+", "=", "x²", "x^n"]
top_symbols = ["AC", "+/-", "%"]

color_light_gray = "#ECE7D1"
color_black = "#8A7650"
color_dark_gray = "#8E977D"
color_orange = "#DBCEA5"
color_white = "white"

history_data = []

# --- Functions ---

def remove_zero_decimal(num):
    try:
        num = float(num)
        if num % 1 == 0:
            return str(int(num))
        return str(round(num, 8))
    except:
        return str(num)

def open_history():
    history_window = Toplevel(window)
    history_window.title("History")
    history_window.geometry("300x400")
    history_window.configure(bg=color_black)

    Label(history_window, text="History", font="Megib 16 bold", bg=color_black, fg=color_white).pack(pady=10)
    h_list = Listbox(history_window, font="Megib 12", bg=color_dark_gray, fg=color_white, borderwidth=0)
    h_list.pack(fill="both", expand=True, padx=10, pady=10)

    for i, item in enumerate(history_data):
        h_list.insert(END, f"{i+1}. {item}")

    def clear_history():
        history_data.clear()
        h_list.delete(0, END)

    Button(history_window, text="Clear History", command=clear_history, bg=color_orange, fg=color_black).pack(fill="x", padx=10, pady=5)

def button_clicked(value):
    global label, history_data
    current = label["text"]

    if value == "AC":
        label["text"] = "0"

    elif value == "=":
        try:
            expr = current.replace("×", "*").replace("÷", "/").replace("x^n", "**")
            result = eval(expr)
            final_res = remove_zero_decimal(result)
            history_data.insert(0, f"{current} = {final_res}")
            label["text"] = final_res
        except Exception:
            label["text"] = "Error"

    elif value in ["sin", "cos", "tan"]:
        try:
            input_val = label["text"]
            angle = float(input_val)
            
            if value == "sin":
                res = mt.sin(mt.radians(angle))
            elif value == "cos":
                res = mt.cos(mt.radians(angle))
            elif value == "tan":
                res = mt.tan(mt.radians(angle))
            
            fin_res = remove_zero_decimal(res)
            label["text"] = fin_res
            history_data.insert(0, f"{value}({input_val}) = {fin_res}")
        except Exception:
            label["text"] = "Error"

    elif value == "pi":
        pi_val = str(float(round(mt.pi, 8)))
        if current == "0" or current == "Error":
            label["text"] = pi_val
        else:
            label["text"] += pi_val

    elif value == "+/-":
        if current != "0" and current != "Error":
            if current.startswith("-"):
                label["text"] = current[1:]
            else:
                label["text"] = "-" + current

    elif value == "%":
        try:
            res = float(current) / 100
            label["text"] = remove_zero_decimal(res)
        except:
            label["text"] = "Error"

    elif value == "√":
        try:
            res = float(current) ** 0.5
            res_str = remove_zero_decimal(res)
            history_data.insert(0, f"√({current}) = {res_str}")
            label["text"] = res_str
        except:
            label["text"] = "Error"

    elif value == "x²":
        try:
            res = float(current) ** 2
            res_str = remove_zero_decimal(res)
            history_data.insert(0, f"({current})² = {res_str}")
            label["text"] = res_str
        except:
            label["text"] = "Error"

    elif value == "x^n":
        if current != "Error":
            label["text"] += "x^n"

    elif value == ".":
        last_num = current.replace("+","-").replace("×","-").replace("÷","-").split("-")[-1]
        if "." not in last_num:
            label["text"] += "."

    else:
        if value == "": 
            return
        
        operators = ["+", "-", "×", "÷"]
        
        if value in operators and current[-1] in operators:
            label["text"] = "Error"
            return

        if current == "0" or current == "Error":
            label["text"] = value
        else:
            label["text"] += value

# --- Main Window Setup ---
window = Tk()
window.title("Calculator")
window.resizable(False, False)
window.configure(bg=color_black)

frame = Frame(window, bg=color_black)
frame.pack(padx=10, pady=10)

label = Label(frame, text="0", font="Megib 25", bg=color_black, fg=color_white, anchor="e", width=12)
label.grid(row=0, column=0, columnspan=4, sticky="we", pady=(0, 10))

for row in range(len(button_values)):
    for col in range(len(button_values[0])):
        val = button_values[row][col]
        btn = Button(frame, text=val, font="Megib 17", width=5, height=2,
                     command=lambda v=val: button_clicked(v))
        btn.grid(row=row+1, column=col, padx=2, pady=2)

        if val in top_symbols:
            btn.config(bg=color_light_gray, fg=color_black)
        elif val in right_symbols:
            btn.config(bg=color_orange, fg=color_black)
        else:
            btn.config(bg=color_dark_gray, fg=color_white)

history_btn = Button(window, text="View History", font="Megib 12", command=open_history, bg=color_dark_gray, fg=color_white)
history_btn.pack(fill="x", padx=12, pady=(0, 10))

window.update_idletasks()
w, h = window.winfo_width(), window.winfo_height()
x, y = (window.winfo_screenwidth() // 2) - (w // 2), (window.winfo_screenheight() // 2) - (h // 2)
window.geometry(f"{w}x{h}+{x}+{y}")

window.mainloop()