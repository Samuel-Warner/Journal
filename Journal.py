import tkinter as tk
from Page import Page, StartPage, EndPage
import os

global root, currentPage
from datetime import date

pages = []
leftArrow, rightArrow = None, None
currentPage = 0
lastPage = 10
pageSize = (594, 840)

"""
Updates the left and right arrows to change pages.
"""
def update_arrows():
    global currentPage, leftArrow, rightArrow
    # Left arrow
    if currentPage == 0 and leftArrow is not None:
        leftArrow.destroy()
        leftArrow = None
    elif(currentPage != 0 and leftArrow is None):
        leftArrow = tk.Button(root, text = "<", command=move_left)
        leftArrow.place(x=0, y=root.winfo_height()/2, anchor=tk.W)
    # Right arrow
    if currentPage == lastPage and rightArrow is not None:
        rightArrow.destroy()
        rightArrow = None
    elif(currentPage != lastPage and rightArrow is None):
        rightArrow = tk.Button(root, text = ">", command=move_right)
        rightArrow.place(x=root.winfo_width(), y=root.winfo_height()/2,
                         anchor=tk.E)
    else:
        rightArrow.place(x=root.winfo_width(), y=root.winfo_height()/2,
                         anchor=tk.E)

"""
Updates the current page to either one or two to the left depending on
current page.
"""
def move_left():
    global currentPage
    if(currentPage == 1):
        currentPage -= 1
    else:
        currentPage -= 2
    update_pages()

"""
Updates the current page to either one or two to the right depending on
current page.
"""
def move_right():
    global currentPage
    if(currentPage == 0):
        currentPage += 1
    else:
        currentPage += 2
    update_pages()

"""
Updates the contents of the pages.
"""
def update_pages():
    global currentPage
    # Change window size
    if(currentPage == 0 or currentPage == lastPage):
        root.geometry(str(pageSize[0])+"x"+str(pageSize[1]))
    else:
        root.geometry(str(pageSize[0] * 2)+"x"+str(pageSize[1]))
    root.update()
    # Replaces pages with new pages
    for page in pages:
        page.place(x = -pageSize[0], y = 0, width = pageSize[0],
                   height = pageSize[1])
    if(currentPage == 0):
        pages[0].place(x = 0, y = 0, width = pageSize[0],
                       height = pageSize[1])
    elif(currentPage == lastPage):
        pages[lastPage].place(x = 0, y = 0, width = pageSize[0],
                              height = pageSize[1])
    else:
        pages[currentPage].place(x = 0, y = 0, width = pageSize[0],
                                 height = pageSize[1])
        pages[currentPage + 1].place(x = pageSize[0], y = 0,
                                     width = pageSize[0], height = pageSize[1])
    update_arrows()

"""
Loads all pages from memory into the variable pages.
"""
def load_pages():
    global pages, lastPage
    pages = []
    # Gets all pages
    all_files = os.listdir("Entries/")
    today = date.today()
    days, months, years = str(today.day), str(today.month), str(today.year)
    if(len(days) == 1):
        days = "0"+days
    if(len(months) == 1):
        months = "0"+months
    today = days + "-" + months + "-" + years
    todayExists = False
    # Go though all files and create pages
    for file in all_files:
        fileName = file.split(".")[0]
        if(fileName == today):
            todayExists = True
            page = Page(root, fileName, enabled = True)
        else:
            page = Page(root, fileName, enabled = False)
        pages.append(page)
    if(not todayExists):
        pages.append(Page(root, today, enabled = True))
    # Order by date
    for _ in range(len(pages)):
        for i in range(len(pages) - 1):
            if(pages[i].date > pages[i + 1].date):
                pages[i], pages[i + 1] = pages[i + 1], pages[i]
    if(len(pages) % 2 == 1):
        pages.append(Page(root, None, enabled = False))
    pages.insert(0, StartPage(root))
    pages.append(EndPage(root))
    lastPage = len(pages) - 1
    

if __name__ == "__main__":
    root = tk.Tk()
    root.geometry(str(pageSize[0])+"x"+str(pageSize[1]))
    root.resizable(False, False)
    load_pages()
    update_pages()
    update_arrows()
    root.mainloop()
