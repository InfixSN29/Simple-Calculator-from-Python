# Imports
from customtkinter import *
from PIL import Image
# Variables
OutputWindowFontSize = 65
OutputWindowVar = "0"
OWVSTR = str(OutputWindowVar)

# Python Functions
# Python Function - Output Window Font Size Automatic resize
def OutputWindowFontSizeFunction():
    global OutputWindowFontSize
    if len(OutputWindowVar) >= 10:
        OutputWindowFontSize = 65
    OutputWindow.configure(font=("Arial", OutputWindowFontSize))
    if len(OutputWindowVar) >= 10:
        OutputWindowFontSize = 21
    else:
        OutputWindowFontSize = 65
    OutputWindow.configure(font=("Arial", OutputWindowFontSize))


# Python Function - C buttonx
def CButtonFunction():
    global OutputWindowVar                     
    OutputWindowVar = "0"
    OutputWindow.configure(text=OutputWindowVar) 
    print("C button was pressed")
    OutputWindowFontSizeFunction()

# Python Function - 7 button
def SevenButtonFunction():
    global OutputWindowVar
    if OutputWindowVar == "0":
        OutputWindowVar = "7"
    else:
        OutputWindowVar += "7"
    OutputWindow.configure(text=OutputWindowVar)
    OutputWindowFontSizeFunction()

# Python Function - 8 button
def EightButtonFunction():
    global OutputWindowVar
    if OutputWindowVar == "0":
        OutputWindowVar = "8"
    else:
        OutputWindowVar += "8"
    OutputWindow.configure(text=OutputWindowVar)
    OutputWindowFontSizeFunction()

# Python Function - 9 button
def NineButtonFunction():
    global OutputWindowVar
    if OutputWindowVar == "0":
        OutputWindowVar = "9"
    else:
        OutputWindowVar += "9"
    OutputWindow.configure(text=OutputWindowVar)
    OutputWindowFontSizeFunction()

# Python Function - Button
def MinusButtonFunction():
    global OutputWindowVar
    if OutputWindowVar == "0":
        OutputWindowVar = "-"
    else:
        OutputWindowVar += "-"
    OutputWindow.configure(text=OutputWindowVar)
    OutputWindowFontSizeFunction()

# Python Function - 4 button
def FourButtonFunction():
    global OutputWindowVar
    if OutputWindowVar == "0":
        OutputWindowVar = "4"
    else:
        OutputWindowVar += "4"
    OutputWindow.configure(text=OutputWindowVar)
    OutputWindowFontSizeFunction()

# Python Function - 5 button
def FiveButtonFunction():
    global OutputWindowVar
    if OutputWindowVar == "0":
        OutputWindowVar = "5"
    else:
        OutputWindowVar += "5"
    OutputWindow.configure(text=OutputWindowVar)
    OutputWindowFontSizeFunction()

# Python Function - 6 button
def SixButtonFunction():
    global OutputWindowVar
    if OutputWindowVar == "0":
        OutputWindowVar = "6"
    else:
        OutputWindowVar += "6"
    OutputWindow.configure(text=OutputWindowVar)
    OutputWindowFontSizeFunction()

# Python Function - + button
def PlusButtonFunction():
    global OutputWindowVar
    if OutputWindowVar == "0":
        OutputWindowVar = "+"
    else:
        OutputWindowVar += "+"
    OutputWindow.configure(text=OutputWindowVar)
    OutputWindowFontSizeFunction()

# Python Function - 1 button
def OneButtonFunction():
    global OutputWindowVar
    if OutputWindowVar == "0":
        OutputWindowVar = "1"
    else:
        OutputWindowVar += "1"
    OutputWindow.configure(text=OutputWindowVar)
    OutputWindowFontSizeFunction()

# Python Function - 2 button
def TwoButtonFunction():
    global OutputWindowVar
    if OutputWindowVar == "0":
        OutputWindowVar = "2"
    else:
        OutputWindowVar += "2"
    OutputWindow.configure(text=OutputWindowVar)
    OutputWindowFontSizeFunction()

# Python Function - 3 button
def ThreeButtonFunction():
    global OutputWindowVar
    if OutputWindowVar == "0":
        OutputWindowVar = "3"
    else:
        OutputWindowVar += "3"
    OutputWindow.configure(text=OutputWindowVar)
    OutputWindowFontSizeFunction()

# Python Function - divide button
def DivideButtonFunction():
    global OutputWindowVar
    if OutputWindowVar == "0":
        OutputWindowVar = "/"
    else:
        OutputWindowVar += "/"
    OutputWindow.configure(text=OutputWindowVar)
    OutputWindowFontSizeFunction()

# Python Function - . button
def DotButtonFunction():
    global OutputWindowVar
    if OutputWindowVar == "0":
        OutputWindowVar = "."
    else:
        OutputWindowVar += "."
    OutputWindow.configure(text=OutputWindowVar)
    OutputWindowFontSizeFunction()

# Python Function - 0 button
def ZeroButtonFunction():
    global OutputWindowVar
    if OutputWindowVar == "0":
        OutputWindowVar = "0"
    else:
        OutputWindowVar += "0"
    OutputWindow.configure(text=OutputWindowVar)
    OutputWindowFontSizeFunction()

# Python Function - = button
def EqualButtonFunction():
    try:
        global OutputWindowVar
        print(eval(OutputWindowVar))
        OutputWindowVar = str(eval(OutputWindowVar))
        OutputWindow.configure(text=OutputWindowVar)
        OutputWindowFontSizeFunction()
    except:
        OutputWindow.configure(text="Error")
        OutputWindowFontSizeFunction()
# Python Function - x button
def MultiplyButtonFunction():
    global OutputWindowVar
    if OutputWindowVar == "0":
        OutputWindowVar = "*"
    else:
        OutputWindowVar += "*"
    OutputWindow.configure(text=OutputWindowVar)
    OutputWindowFontSizeFunction()

# Custom Tkinter Settings
win = CTk(fg_color="#121212")
win.geometry("390x540")
win.title("Calculator")
win.iconbitmap("calculator.ico")
win.resizable(False, False)
set_appearance_mode("dark")

# CustomTkinter Widgets
frameforOW= CTkFrame(win, width=390, height=100, corner_radius=20, border_width=5, border_color="#e0bb4a",fg_color="#121212")
frameforOW.pack(pady=10)

# C button
Cbutton = CTkButton(win, text="C", width=400, height=65, corner_radius=20, font=("Arial",30), fg_color="#ea4343", hover_color="#e72d2d",command=CButtonFunction)
Cbutton.pack(anchor="sw", padx=30)


# Output Window
OutputWindow = CTkLabel(frameforOW, text=OutputWindowVar, width=370, height=79, corner_radius=20, font=("Arial", OutputWindowFontSize), anchor="e") # 21 value
OutputWindow.grid(row=0, column=0, padx=10, pady=10)

ButtonFrame = CTkFrame(win, width=390, height=440, corner_radius=20, border_width=0, border_color="#e0bb4a",fg_color="#121212")
ButtonFrame.pack(pady = 10)


# 7 button
SevenButton = CTkButton(ButtonFrame, text="7", width=65, height=65, corner_radius=20, font=("Arial", 30), fg_color="#e0bb4a", hover_color="#d4af37", command=SevenButtonFunction)
SevenButton.grid(row=2, column=0, padx=5, pady=10, sticky="w")

# 8 button
EightButton = CTkButton(ButtonFrame, text="8", width=65, height=65, corner_radius=20, font=("Arial", 30), fg_color="#e0bb4a", hover_color="#d4af37", command=EightButtonFunction)
EightButton.grid(row=2, column=1, padx=5, pady=10, sticky="w")

# 9 button
NineButton = CTkButton(ButtonFrame, text="9", width=65, height=65, corner_radius=20, font=("Arial", 30), fg_color="#e0bb4a", hover_color="#d4af37", command=NineButtonFunction)
NineButton.grid(row=2, column=2, padx=5, pady=10, sticky="w")

# - button
MinusButton = CTkButton(ButtonFrame, text="-", width=100, height=65, corner_radius=20, font=("Arial", 30), fg_color="#159edd", hover_color="#046998", command=MinusButtonFunction)
MinusButton.grid(row=2, column=3, padx=5, pady=10, sticky="w")

# 4 button
FourButton = CTkButton(ButtonFrame, text="4", width=65, height=65, corner_radius=20, font=("Arial", 30), fg_color="#e0bb4a", hover_color="#d4af37", command=FourButtonFunction)
FourButton.grid(row=3, column=0, padx=5, pady=10, sticky="w")

# 5 button
FiveButton = CTkButton(ButtonFrame, text="5", width=65, height=
65, corner_radius=20, font=("Arial", 30), fg_color="#e0bb4a", hover_color="#d4af37", command=FiveButtonFunction)
FiveButton.grid(row=3, column=1, padx=5, pady=10, sticky="w")

# 6 button
SixButton = CTkButton(ButtonFrame, text="6", width=65, height=65, corner_radius=20, font=("Arial", 30), fg_color="#e0bb4a", hover_color="#d4af37", command=SixButtonFunction)
SixButton.grid(row=3, column=2, padx=5, pady=10, sticky="w")

# + button
PlusButton = CTkButton(ButtonFrame, text="+", width=100, height=65, corner_radius=20, font=("Arial", 30), fg_color="#159edd", hover_color="#046998", command=PlusButtonFunction)
PlusButton.grid(row=3, column=3, padx=5, pady=10, sticky="w")

# 1 button
OneButton = CTkButton(ButtonFrame, text="1", width=65, height=65, corner_radius=20, font=("Arial", 30), fg_color="#e0bb4a", hover_color="#d4af37", command=OneButtonFunction)
OneButton.grid(row=4, column=0, padx=5, pady=10, sticky="w")

# 2 button
TwoButton = CTkButton(ButtonFrame, text="2", width=65, height=65, corner_radius=20, font=("Arial", 30), fg_color="#e0bb4a", hover_color="#d4af37", command=TwoButtonFunction)
TwoButton.grid(row=4, column=1, padx=5, pady=10, sticky="w")

# 3 button
ThreeButton = CTkButton(ButtonFrame, text="3", width=65, height=65, corner_radius=20, font=("Arial", 30), fg_color="#e0bb4a", hover_color="#d4af37", command=ThreeButtonFunction)
ThreeButton.grid(row=4, column=2, padx=5, pady=10, sticky="w")

# divide button
DivideButton = CTkButton(ButtonFrame, text="/", width=100, height=65, corner_radius=20, font=("Arial", 30), fg_color="#159edd", hover_color="#046998", command=DivideButtonFunction)
DivideButton.grid(row=4, column=3, padx=5, pady=10, sticky="w")
# . Button
DotButton = CTkButton(ButtonFrame, text=".", width=65, height=65, corner_radius=20, font=("Arial", 30), fg_color="#e0bb4a", hover_color="#d4af37", command=DotButtonFunction)
DotButton.grid(row=5, column=0, padx=5, pady=10, sticky="w")

# 0 Button
ZeroButton = CTkButton(ButtonFrame, text="0", width=65, height=65, corner_radius=20, font=("Arial", 30), fg_color="#e0bb4a", hover_color="#d4af37", command=ZeroButtonFunction)
ZeroButton.grid(row=5, column=1, padx=5, pady=10, sticky="w")

# = Button
EqualButton = CTkButton(ButtonFrame, text="=", width=65, height=65, corner_radius=20, font=("Arial", 30), fg_color="#e0bb4a", hover_color="#d4af37", command=EqualButtonFunction)
EqualButton.grid(row=5, column=2, padx=5, pady=10, sticky="w")

MultiplyButton = CTkButton(ButtonFrame, text="x", width=100, height=65, corner_radius=20, font=("Arial", 30), fg_color="#159edd", hover_color="#046998", command=MultiplyButtonFunction)
MultiplyButton.grid(row=5, column=3, padx=5, pady=10, sticky="w")

def CButtonFunction():
    OutputWindowVar = "123"

# Custom Tkinter Main Loop
win.mainloop()