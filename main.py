import PyPDF2
import pyttsx3
from tkinter.filedialog import *

pdf_file = askopenfilename()

pdf_reader = PyPDF2.PdfReader(pdf_file)

num_pages = len (pdf_reader.pages)
print(f'Total pages: {num_pages}')

player = pyttsx3.init()

for num in range(0, num_pages):
    page = pdf_reader.pages[num]
    text = page.extract_text()
    player.say(text)
    
player.runAndWait()
