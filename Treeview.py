import tkinter as tk
from tkinter import ttk
window=tk.Tk()
def on_select(event):
    item=tree.Selection()[0]
    values=tree.item(item,"values")
    l1.config(text=f"you selected : {values} ")
tree=ttk.Treeview(window,columns=("Name","Age","Country"),show="headings")
tree.heading("Name",text="Name")
tree.heading("Age",text="Age")
tree.heading("Country",text="Country")
data=[ ("John",30,"USA"),
      ("Smith",25,"Cannada"),
      ("Bob",40,"UK")  ]
for item in data:
    tree.insert("","end",values=item)
tree.bind("<<TreeviewSelect>>,on_select")
tree.pack()
l1=tk.Label(window,text="combobox")
l1.pack()
window.mainloop()

                  