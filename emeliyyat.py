from tkinter import *
from tkinter import messagebox


def arxaplan():
    global window 
    window = Tk()
    window.geometry("700x500+400+100")
    window.resizable(False,False)
    window.config(bg= "#110685")

    myphoto= PhotoImage(file="C:\\Users\\User\\Pictures\\Screenshots\\Screenshot (70).png")

    imagelbl = Label(window,image=myphoto)
    imagelbl.pack()


    window.config

    window.mainloop()


suallar = [
    ("Azərbaycanın paytaxtı hansıdır?", ["Bakı", "Gəncə", "Sumqayıt", "Şəki"], "A"),
    ("Dünyanın ən böyük okeanı hansıdır?", ["Atlantik", "Hind", "Sakit", "Şimal Buzlu"], "C"),
    ("Azərbaycan hansı qitədə yerləşir?", ["Asiya", "Afrika", "Avropa", "Amerika"], "A"),
    ("Neftlə zəngin şəhər hansıdır?", ["Şamaxı", "Bakı", "Lənkəran", "Quba"], "B"),
    ("İlk kompüter nə vaxt yaradılıb?", ["1940", "1950", "1936", "1925"], "C"),
    ("Ən uzun çay hansıdır?", ["Nil", "Amazon", "Volqa", "Kür"], "B"),
    ("Qarabağ Azərbaycanın hansı bölgəsindədir?", ["Şimal", "Cənub", "Qərb", "Şərq"], "C"),
    ("Azərbaycan Respublikasının prezidenti kimdir?", ["İlham Əliyev", "Heydər Əliyev", "Rəcəb Ərdoğan", "Vladimir Putin"], "A"),
    ("Şahmat fiqurlarından biri hansıdır?", ["Top", "Piyada", "Meymun", "Dovşan"], "B"),
    ("Hansı planet Günəşə ən yaxındır?", ["Merkuri", "Yupiter", "Saturn", "Mars"], "A"),
    ("İnternet hansı əsrdə yaradılıb?", ["20", "19", "21", "18"], "A"),
    ("Python hansı tip proqramlaşdırma dilidir?", ["Low-level", "High-level", "Assembly", "Binary"], "B"),
    ("Azərbaycan milli valyutası hansıdır?", ["Rubl", "Dollar", "Manat", "Lirə"], "C"),
    ("Bakı-Tbilisi-Ceyhan nədir?", ["Dəmiryolu", "Neft kəməri", "Avtomobil yolu", "Hava limanı"], "B"),
    ("Ay hansı planetin peykidir?", ["Mars", "Yer", "Venera", "Saturn"], "B")]





mukafatlar = [
    "1 000 000", "500 000", "250 000", "125 000", "64 000",
    "32 000", "16 000", "8 000", "4 000", "2 000",
    "1 000", "500", "300", "200", "100"
]

index = 0

def suallarigoster():

    global index 
    lbl = Label(window,text=suallar[index][0],font="impact 15 bold")    
    lbl.place(x=10,y=20)

