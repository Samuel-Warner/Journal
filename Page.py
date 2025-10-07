import tkinter as tk
import math
from PIL import ImageTk, Image
import datetime
        
"""
Class extending tk.Frame, used to display information on the Journal.
"""
class Page(tk.Frame):
    """
    Initilizer
    parent - tk.Frame, container for object.
    fileName - The name of the file to get data from.
    fontSize - Integer, size of the text.
    enabled - Boolean, Can text be modified.
    """
    def __init__(self, parent, fileName, fontSize = 14, enabled = True):
        tk.Frame.__init__(self, parent, bg="white")
        self.parent = parent
        self.fontSize = fontSize
        self.fileName = fileName
        
        parent.update()
        parentSize = (parent.winfo_width(), parent.winfo_height())
        
        self.textWidth = (int)((parentSize[0] / fontSize) * 1.2491)
        self.maxLines = (int)(parentSize[1] / (fontSize * 1.5) - 4)

        self.dearLabel = tk.Label(self,
                                  bg = "white",
                                  font = ("Arial", (int)(self.fontSize * 1.5)),
                                  text = "Dear Diary,")
        self.dearLabel.place(x=0, y=0)

        self.dateLabel = tk.Label(self,
                                  bg = "white",
                                  font = ("Arial", (int)(self.fontSize * 1.5)),
                                  text = self.fileName)
        self.dateLabel.place(x=parentSize[0], y=0, anchor = tk.NE)
            
        self.textField = tk.Text(self,
                                 font = ("Courier", self.fontSize),
                                 bd = 0,
                                 wrap="word")
 
        self.load_data()
        self.textField.place(x = 0,
                             y = self.fontSize * 1.5 * 2,
                             height = parentSize[1] - self.fontSize * 1.5 * 2,
                             width = parentSize[0])
        
        self.textField.bind('<Key>', self.update_text_field)

        # Add lines to widget
        self.lines = []
        for i in range(3, (int)((parentSize[1] / fontSize))):
            canvas = tk.Canvas(self,
                                    bg = "black",
                                    bd = 0,
                                    highlightthickness=0)
            canvas.place(x = 0,
                              y = i * self.fontSize * 1.5,
                              height = 1,
                              width = parent.winfo_width())
            self.lines.append(canvas)

        self.sinLabel = tk.Label(self,
                                  bg = "white",
                                  font = ("Arial", (int)(self.fontSize * 1.5)),
                                  text = "Sincerely,\nSamuel",
                                 anchor="e")
        self.sinLabel.place(x = 0,
                              y = (i+1) * self.fontSize * 1.5)
        self.update_text_field(None)
        
        if(not enabled):
            self.textField.configure(state="disabled")
        
    """
    Loads the data from the text file saved in the object.
    """
    def load_data(self):
        try:
            dateSplit = self.fileName.split("-")
            self.date = datetime.datetime(int(dateSplit[2]), int(dateSplit[1]), int(dateSplit[0]))
            f = open("Entries/"+self.fileName+".txt", 'r')
            file_contents = f.read()
            f.close()
            self.textField.insert(tk.END, file_contents)
        except:
            pass
    """
    Saves over the data in the related text file with the text in the text
    field.
    """
    def resave(self):
        saveText = self.textField.get("1.0", tk.END)
        saveText = saveText.split("\n")
        try:
            saveText = saveText[0:len(saveText) - 1]
            saveText = "\n".join(saveText)
            with open("Entries/"+self.fileName+".txt", "w") as f:
                f.write(saveText)
        except:
            pass

    """
    Updates the text field.
    """
    def update_text_field(self, event):
        self.parent.update()
        parentSize = (self.parent.winfo_width(), self.parent.winfo_height())
        contents = self.textField.get("1.0",tk.END)
        paragraphs = contents.split("\n")
        # Calculates the number of needed lines
        noLines = 0
        for para in paragraphs:
            noLines += 1
            splitContents = para.split(" ")
            charInLine = 0
            for word in splitContents:
                if(len(word) > self.textWidth):
                    charInLine += len(word)
                    while(charInLine > self.textWidth):
                        noLines += 1
                        charInLine -= self.textWidth
                
                elif(charInLine + len(word) > self.textWidth):
                    noLines += 1
                    charInLine = 0
                charInLine += len(word)
                charInLine += 1

        noLines = min(noLines, self.maxLines)
        self.update()
        # Updates the size of the text field
        self.textField.place(x = 0,
                             y = self.fontSize * 1.5 * 2,
                             height = self.fontSize * 1.5 * noLines,
                             width = self.winfo_width())
        # Redraws lines
        for i in range(len(self.lines)):
            if(i < noLines):
                self.lines[i].place(x = 0,
                              y = (i + 3) * self.fontSize * 1.5,
                              height = 1,
                              width = parentSize[0])
            else:
                self.lines[i].place_forget()
        self.sinLabel.place(x = 0,
                              y = (noLines) * self.fontSize * 1.5 + self.fontSize * 1.5 * 2 + 1)
        self.resave()
    """
    Extends place from tf.Frame so that the text field is updated when placed.
    """
    def place(self, anchor = tk.NW, bordermode = tk.INSIDE, height = 0, width = 0,
              relheight = 0, relwidth = 0, relx = 0, rely = 0, x = 0, y = 0):
        super().place(anchor = anchor, bordermode = bordermode, height = height,
                      width = width, relheight = relheight, relwidth = relwidth,
                      relx = relx, rely = rely, x = x, y = y)
        self.update_text_field(None)

"""
Tk component containing an image instead of a text box. Indicates first page
of the journal.
"""
class StartPage(tk.Frame):
    def __init__(self, parent):
        tk.Frame.__init__(self, parent, bg="black")
        parent.update()
        
        img = Image.open("Images/Journal front.gif")
        img = img.resize((parent.winfo_width(), parent.winfo_height()))
        img = ImageTk.PhotoImage(img)
        
        self.label = tk.Label(self, image=img)
        self.label.image = img
        self.label.place(x = 0,
                         y = 0,
                         width = parent.winfo_width(),
                         height = parent.winfo_height())
"""
Tk component containing an image instead of a text box. Indicates last page
of the journal.
"""
class EndPage(tk.Frame):
    def __init__(self, parent):
        tk.Frame.__init__(self, parent, bg="black")
        parent.update()
        
        img = Image.open("Images/Journal back.gif")
        img = img.resize((parent.winfo_width(), parent.winfo_height()))
        img = ImageTk.PhotoImage(img)
        
        self.label = tk.Label(self, image=img)
        self.label.image = img
        self.label.place(x = 0,
                         y = 0,
                         width = parent.winfo_width(),
                         height = parent.winfo_height())

        
if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("594x840")
    page = Page(root, "19-09-2025", enabled = True)
    page.pack(fill='both',expand=True)
    root.mainloop()
