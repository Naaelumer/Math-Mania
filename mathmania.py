import tkinter as tk
import random
symbols=["*","/","-","+"]
class Gamescreen:
    def __init__(self):
        self.window=tk.Tk()
        self.window.geometry("800x600")
        self.window.title("Math Mania")
        self.question=tk.Label(self.window, text="Which is greater", font=("Arial", 30))
        self.question.place(relx=0.5, rely=0.3, anchor="center")
        self.create_equations_buttons()
        self.timer_label=tk.Label(self.window, text="",bg="black",fg="white",font=("Arial",24))
        self.timer_label.place(relx=0.9, rely=0.05,anchor="ne")
        self.time_remaining = 8
        self.score=0
        self.score_label=tk.Label(self.window,text="Score"+str(self.score),font=("Arial",24))
        self.score_label.place(relx=0,rely=0, anchor="nw")   
        self.starttimer()
        self.window.mainloop()
    def gameover(self):
        if self.timer_label == "gameover" or self.time_remaining == 0 or self.button1["state"]=="disabled" or self.button1["state"]=="disabled":
            self.clearscreen()
    def clearscreen(self):
        for i in self.window.place_slaves():
            i.place_forget()
        finalscore = tk.Label(self.window, text="Final Score"+str(self.score),font=("Arial",25))
        finalscore.place(relx=0.5,rely=0.5,anchor="center")


    

     
    def starttimer(self):
        if self.time_remaining > 0:
            self.timer_label.config(text=str(self.time_remaining))
            self.time_remaining-=1
            self.window.after(1000,self.starttimer)
        else:
            self.timer_label.config(text="Game Over!")
            self.button1.config(state="disabled")
            self.button2.config(state="disabled")
            self.gameover()


    def Equations(self)->list:
        Equations=[]
        for i in range(2):
            Equations.append(
                str(random.randint(1,10))+" "+
                random.choice(symbols)+" "+
                 str(random.randint(1,10))


            )
        return Equations
    def create_equations_buttons(self):

    
        equations=self.Equations()
        print(equations)
        self.button1=tk.Button(self.window,text=equations[0],command=lambda:self.equation_button_click(self.button1,self.button2))
        self.button1.place(relx=0.3, rely=0.5, anchor="center")
        self.button2=tk.Button(self.window,text=equations[1],command=lambda:self.equation_button_click(self.button2,self.button1))
        self.button2.place(relx=0.6,rely=0.5,anchor="center")


    def equation_button_click(self,clickbutton:tk.Button,otherbutton:tk.Button):
        result_equation1=eval(clickbutton["text"])
        result_equation2=eval(otherbutton["text"])
        clickbutton.config(state="disabled")
        otherbutton.config(state="disabled")
        if result_equation1 >= result_equation2:
            clickbutton.config(bg="green")
            self.score+=1
            self.score_label.config(text="score"+str(self.score))
        
        else:
            clickbutton.config(bg="red")

        

    
       # self.window.mainloop()
    def startgame(self):
        self.window.destroy()
       # gameplayscreen = Gamescreen()
        self.window.mainloop()

class Mainmenu:
    def __init__(self):
        self.window=tk.Tk()
        self.window.geometry("800x600")
        self.window.title("Mainmenu")
        self.label=tk.Label(self.window, text="Welcome to Math Mania", font=("Comic Sans MS", 40))
        self.label.place(relx=0.5, rely=0.3, anchor="center")
        playbutton = tk.Button(self.window,text="Click here to begin.",font=("Comic Sans MS", 35),command=self.startgame)
        playbutton.place(relx=0.5,rely=0.5,anchor="center")
    
       # self.window.mainloop()
    def startgame(self):
        self.window.destroy()
        gameplayscreen = Gamescreen()

        
    
game=Mainmenu() 
game.window.mainloop()     