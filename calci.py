from tkinter import *

window=Tk()
window.geometry("400x550+100+50")
Label().grid(row=0,column=0,columnspan=4)

btn1=Button(text="9",width=7,height=3,bg="#1976D2",fg="#FFFFFF",font=("Arial",16,"bold"))
btn2=Button(text="8",width=7,height=3,bg="#1976D2",fg="#FFFFFF",font=("Arial",16,"bold"))
btn3=Button(text="7",width=7,height=3,bg="#1976D2",fg="#FFFFFF",font=("Arial",16,"bold"))
btn4=Button(text="/",width=7,height=3,bg="#1976D2",fg="#FFFFFF",font=("Arial",16,"bold"))

btn5=Button(text="6",width=7,height=3,bg="#1976D2",fg="#B91CAC",font=("Arial",16,"bold"))
btn6=Button(text="5",width=7,height=3,bg="#1976D2",fg="#BD0BC4",font=("Arial",16,"bold"))
btn7=Button(text="4",width=7,height=3,bg="#1976D2",fg="#B909B1",font=("Arial",16,"bold"))
btn8=Button(text="*",width=7,height=3,bg="#1976D2",fg="#D417B5",font=("Arial",16,"bold"))


btn9=Button(text="3",width=7,height=3,bg="#1976D2",fg="#29C023",font=("Arial",16,"bold"))
btn10=Button(text="2",width=7,height=3,bg="#1976D2",fg="#3EC709",font=("Arial",16,"bold"))
btn11=Button(text="1",width=7,height=3,bg="#1976D2",fg="#39B121",font=("Arial",16,"bold"))
btn12=Button(text="-",width=7,height=3,bg="#1976D2",fg="#29AD30",font=("Arial",16,"bold"))


btn13=Button(text="0",width=7,height=3,bg="#1976D2",fg="#C22525",font=("Arial",16,"bold"))
btn14=Button(text="=",width=7,height=3,bg="#1976D2",fg="#B92626",font=("Arial",16,"bold"))
btn15=Button(text=".",width=7,height=3,bg="#1976D2",fg="#D62424",font=("Arial",16,"bold"))
btn16=Button(text="+",width=7,height=3,bg="#1976D2",fg="#D31C1C",font=("Arial",16,"bold"))

btn1.grid(row=1,column=0)       
btn2.grid(row=1,column=1)
btn3.grid(row=1,column=2)
btn4.grid(row=1,column=3)


btn5.grid(row=2,column=0)       
btn6.grid(row=2,column=1)
btn7.grid(row=2,column=2)
btn8.grid(row=2,column=3)


btn9.grid(row=3,column=0)       
btn10.grid(row=3,column=1)
btn11.grid(row=3,column=2)
btn12.grid(row=3,column=3)


btn13.grid(row=4,column=0)       
btn14.grid(row=4,column=1)
btn15.grid(row=4,column=2)
btn16.grid(row=4,column=3)

window.mainloop()





