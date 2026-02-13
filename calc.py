import tkinter as tk

def click(val):
    entry.insert(tk.END, val)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.insert(0, "Error")

root = tk.Tk()
root.title("Calculator")

entry = tk.Entry(root, width=20, font=("Arial",18))
entry.grid(row=0, column=0, columnspan=4)

buttons = [
'7','8','9','/',
'4','5','6','*',
'1','2','3','-',
'0','.','=','+'
]

r=1; c=0
for b in buttons:
    if b=="=":
        tk.Button(root,text=b,width=5,height=2,
                  command=calculate).grid(row=r,column=c)
    else:
        tk.Button(root,text=b,width=5,height=2,
                  command=lambda x=b: click(x)).grid(row=r,column=c)
    c+=1
    if c==4:
        r+=1; c=0

tk.Button(root,text="C",width=20,
          command=clear).grid(row=r,column=0,columnspan=4)

root.mainloop()