#A Basic Calculator Made By Najed Ayari
#Libs That uses Are TTkBootstrap 
#This is only For Education ! 
#NOTE : No AI WAS USED !!!!
#Libs
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
import ttkbootstrap as tkinter
#Configs
w, h=230,190
title="Basic Calculator"
theme="darkly"
Style_button="info"
#########################
#    Main Functions     #
#########################
def Calcule(operateur:str, Num1:int, Num2:int):
    if operateur=="+":
        return Num1 + Num2
    elif operateur=="-":
        return Num1 - Num2
    elif operateur=="*":
        return Num1*Num2
    elif operateur=="/":
        return Num1/Num2
    if None:
        Calcule(operateur,Num1,Num2)
def MultiNumbers(operateur:str,Num1:int,Num2:int):
    return Calcule(operateur,Num1,Num2)
def Pressed(inta:any):
    global text_text,text,Clac,tab,i,is_there_op
    print(str(inta)+" pressed")
    if inta=="=":
            Clac=True
            print(Clac)
    if inta=="Nega":
        if is_there_op:
            tab[2]= tab[2]*-1
            text_text = text_text[:len(text_text)-i]+str(tab[2])
            i+=1
        elif not(is_there_op):
            tab[0]= tab[0]*-1
            i+=1
            text_text = '-'+text_text
        else:
            print("ERROR: NONE")
        
        inta=""
    if inta=="CLS":
        text_text = ""
        is_there_op=False
        text.config(text=text_text)
        tab=[0,"",0]
        inta=""
        Clac=False
    if inta=="RETURNED":
        if is_there_op:
            tab[2]=int(str(tab[2])[:-1]+'0')
            
            print("Now is in tab[2] in "+str(tab[2]))
            print(is_there_op)
            inta=""
            text_text = text_text[:-1]
            text.config(text=text_text)
        elif not(is_there_op):
            tab[0]=int(str(tab[0])[:-1]+'0')
            print("Now is in tab[0] in "+str(tab[0]))
            print(is_there_op)
            inta=""
            text_text = text_text[:-1]
            text.config(text=text_text)
    if Clac:
        text_text = text_text+"="+str(Calcule(tab[1],tab[0],tab[2]))
        print("it was "+str(Calcule(tab[1],tab[0],tab[2])))
        text.config(text=text_text)
    elif not(Clac):
        text_text = text_text+str(inta)
        if isinstance(inta,int)  and is_there_op:
            tab[2]=int(str(tab[2])+str(inta))
            i+=1
            print("was as tab[2] in "+str(tab[2]))
            print(is_there_op)
        elif isinstance(inta,int) and  not(is_there_op):
            tab[0]=int(str(tab[0])+str(inta))
            i+=1
            print("was as tab[0] in "+str(tab[0]))
            print(is_there_op)
        elif inta=="+":
            tab[1]=inta
            i=0
        elif inta=="/":
            tab[1]=inta
            i=0
        elif inta=="-":
            tab[1]=inta
            i=0
        elif inta=="*":
            tab[1]=inta
            i=0
        text.config(text=text_text)
##########################
#Keys Pressed functions !#
##########################
def Pressed1():
    Pressed(1)
def Pressed2():
    Pressed(2)
def Pressed3():
    Pressed(3)
def Pressed4():
    Pressed(4)
def Pressed5():
    Pressed(5)
def Pressed6():
    Pressed(6)
def Pressed7():
    Pressed(7)
def Pressed8():
    Pressed(8)
def Pressed9():
    Pressed(9)
def Pressed0():
    Pressed(0)
def Pressedp():
    global is_there_op
    is_there_op = True
    print(is_there_op)
    Pressed("+")
def Pressedequ():
    Pressed("=")
def PressedClear():
    Pressed("CLS")
def PressedNega():
    Pressed("Nega")
def PressedPoint():
    pass
def PressedSur():
    global is_there_op
    is_there_op = True
    print(is_there_op)
    Pressed("/")
def PressedStar():
    global is_there_op
    is_there_op = True
    print(is_there_op)
    Pressed("*")
def PressedMin():
    global is_there_op
    is_there_op = True
    print(is_there_op)
    Pressed("-")
def PressedRet():
    Pressed("RETURNED")
    print("This Was executed ! ")
##################
#   Main Code !  #
##################
# Some Randome Configs
text_text,cwh,old_inta,is_there_op,i,Clac,tab = "",str(w)+"x"+str(h),0,False,0,False,[0,"",0]
root = ttk.Window(themename=theme)
root.title(title)
root.geometry(cwh)
root.resizable(False, False)
#Button And Text Config
button,button_2,button_3,button_4,button_5,button_6,button_7,button_8,button_9,button_0,button_p,button_equ,button_clear,button_Negative,text,button_Point,button_X,button_SLACH,button_Return,button_Min  = tkinter.Button(
    root, 
    text="1", 
    command=Pressed1,  
    bootstyle=Style_button
    
),tkinter.Button(
    root, 
    text="2", 
    command=Pressed2,  
    bootstyle=Style_button
    
),tkinter.Button(
    root, 
    text="3", 
    command=Pressed3,  
    bootstyle=Style_button
    
),tkinter.Button(
    root, 
    text="4", 
    command=Pressed4,  
    bootstyle=Style_button
    
),tkinter.Button(
    root, 
    text="5", 
    command=Pressed5,  
    bootstyle=Style_button
    
),tkinter.Button(
    root, 
    text="6", 
    command=Pressed6,  
    bootstyle=Style_button
    
),tkinter.Button(
    root, 
    text="7", 
    command=Pressed7,  
    bootstyle=Style_button
    
),tkinter.Button(
    root, 
    text="8", 
    command=Pressed8,  
    bootstyle=Style_button
    
),tkinter.Button(
    root, 
    text="9", 
    command=Pressed9,  
    bootstyle=Style_button
    
),tkinter.Button(
    root, 
    text="0", 
    command=Pressed0,  
    bootstyle=Style_button
    
),tkinter.Button(
    root, 
    text="+", 
    command=Pressedp,  
    bootstyle=Style_button
    
),tkinter.Button(
    root, 
    text="=", 
    command=Pressedequ,  
    bootstyle=Style_button
    
),tkinter.Button(
    root, 
    text="CLS", 
    command=PressedClear,  
    bootstyle=Style_button
),tkinter.Button(
    root, 
    text="+/-", 
    command=PressedNega,  
    bootstyle=Style_button
    
) ,tkinter.Label(
    root,
    text=text_text,
    font=("Arial", 14),
    width=10,

),tkinter.Button(
    root, 
    text=".", 
    command=PressedPoint,  
    bootstyle=Style_button
    
),tkinter.Button(
    root, 
    text="/", 
    command=PressedSur,  
    bootstyle=Style_button
    
),tkinter.Button(
    root, 
    text="*", 
    command=PressedStar,  
    bootstyle=Style_button
    
),tkinter.Button(
    root, 
    text="<", 
    command=PressedRet,  
    bootstyle=Style_button
    
),tkinter.Button(
    root, 
    text="-", 
    command=PressedMin,  
    bootstyle=Style_button
    
)
text.grid(pady=20,padx=10,row=0,columnspan=4)
button.grid(row=1,column=1,sticky="nsew")
button_2.grid(row=1, column=2,sticky="nsew")
button_3.grid(row=1,column=3,sticky="nsew")
button_p.grid(row=1,column=4,sticky="nsew")
button_SLACH.grid(row=1,column=5,sticky="nsew")
button_4.grid(row=2,column=1,sticky="nsew")
button_5.grid(row=2,column=2,sticky="nsew")
button_6.grid(row=2,column=3,sticky="nsew")
button_Min.grid(row=2,column=4,sticky="nsew")
button_X.grid(row=2,column=5,sticky="nsew")
button_7.grid(row=3, column=1,sticky="nsew")
button_8.grid(row=3, column=2,sticky="nsew")
button_9.grid(row=3, column=3,sticky="nsew")
button_clear.grid(row=3, column=4,sticky="nsew")
button_Return.grid(row=3,column=5,sticky="nsew")
button_Negative.grid(row=4,column=1,sticky="nsew")
button_0.grid(row=4,column=2,sticky="nsew")
button_Point.grid(row=4,column=3,sticky="nsew")
button_equ.grid(row=4, column=4,columnspan=2,sticky="nsew")
root.mainloop()