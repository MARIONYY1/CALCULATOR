import tkinter
button_values = [
    ["AC", "+/-", "%", "÷"], 
    ["7", "8", "9", "×"], 
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

row_count =len(button_values) #5
column_count = len(button_values[0]) #4

color_light_gray = "#D4D4D2"
color_black = "#1C1C1C"
color_dark_gray = "505050"
color_orange = "#FF9500"
color_white = "white"

#window setup
window = tkinter.Tk()
window.title("Calculator")
window.resizable(False, False)
frame = tkinter.Frame(window)
label = tkinter.Label(frame, text="0", anchor="e", font=("Arial", 45), bg=color_black, fg=color_white)
label.grid(row=0, column=0, columnspan=column_count, sticky="nsew")
for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]
        button = tkinter.Button(frame, text=value, font=("Arial", 30),width=column_count-1, height=1, command=lambda value=value: button_click(value))
        button.grid(row=row+1, column=column, sticky="nsew")
    if value in top_symbols:
            button.config(foreground=color_black, background=color_light_gray)
    elif value in right_symbols:
            button.config(foreground=color_white, background=color_orange)
    else:
            button.config(foreground=color_white, background=color_dark_gray)
           

    frame.pack()
    A = "0"
    operator = None
    B = None
    def clear_all():
           global A, B, operator
           A = "0"
           operator = None
           B = None
           
    def remove_zero_decimal(num):
           if num % 1 == 0:
                  num = int(num)
                  return str(num)
    def button_click(value):
           global right_symbols, top_symbols, A, B, operator
           if value in right_symbols:
                  if value == "=":
                         if A is not None and operator is not None:
                                B = label["text"]
                                result = None
                                if operator == "÷":
                                       result = float(A) / float(B)
                                elif operator == "×":
                                       result = float(A) * float(B)
                                elif operator == "-":
                                       result = float(A) - float(B)
                                elif operator == "+":
                                       result = float(A) + float(B)
                                label["text"] = remove_zero_decimal(result)
                                A = str(result)
                                operator = None
                                B = None
                  elif value in "÷×-+":
                        if operator is None:
                                 A = label["text"]
                                 operator = value
                                 label["text"] = "0"
                                 B = "0"

                                 operator = value
                         
                 
           if value in top_symbols:
                   if value == "AC":
                            clear_all()
                            label["text"] = "0"
                   elif value == "+/-":
                            result = float(label["text"]) * -1
                            label["text"] = remove_zero_decimal(result)
                   elif value == "%":
                            result = float(label["text"]) / 100
                            label["text"] = remove_zero_decimal(result)
                            
           else: #digits or
                  if value == ".":
                         if value not in label["text"]:
                                label["text"] += value
                                label["text"] += value
                  elif value in "0123456789":
                    if label["text"] == "0":
                          label["text"] = value #replace 0
                    else:
                          label["text"] += value #append digit
                    
          
                  
    

window.mainloop()
