from tkinter import*
import random 

window = Tk()
window.title("Rock Paper Scissors Game")
window.geometry("1000x400")

player_score = 0
computer_score = 0
options = [('rock',0),('paper',1,),('scissors',2)]

def computer_wins():    
    global computer_score,player_score
    computer_score += 1
    result_label(text="Computer Won!!")
    comp_label_output(text='Computer score :  '  + str(computer_score))
    player_score_label(text='Player score :  '  + str(player_score))

def player_wins():    
    global computer_score,player_score
    player_score += 1
    result_label(text="Player Won!!")
    comp_label_output(text='Computer score :  '  + str(computer_score))
    player_score_label(text='Player score :  '  + str(player_score))
    
def tie():    
    global computer_score,player_score
    result_label(text="TIE!!")
    comp_label_output(text='Computer score :  '  + str(computer_score))
    player_score_label(text='Player score :  '  + str(player_score))

def get_computer_choice():
        return random.choice(options)

def player_choice(player_input):
     global player_score,computer_score
     print(player_input)
     computer_input = get_computer_choice()
     player_score_output.config(text = player_input[0])
     Comp_score_output.config(text = computer_input[0])

     if (player_input == computer_input):
          tie()
     if(player_input[1] == 0):
          if(computer_input[1] == 1):
               computer_wins()
     elif (computer_input[1] == 2):
          player_wins() 

     elif(player_input[1] == 1) :
          if(computer_input[1] == 0):
               player_wins()
          elif (computer_input [1] ==2):
               computer_wins()

     elif(player_input[1] == 2):
        if(computer_input[1] == 0):
             computer_wins()
        elif(computer_input[1] == 1):
             player_wins()  
          
          


           

     

title_label = Label(window, text="Rock Paper Scissors",font=("Calibri", 24, "bold"), bg="white")
title_label.grid(row=0, column=0, columnspan=3, pady=10, padx=159)

result_label= Label(window, text="Result of Game", font=("Calibri", 13,), bg="white") 
result_label.grid(row=1, column=1, pady=10, padx=0)

rock_btn= Button(window, text="Rock", bg="blue", fg="black", width=15, command=player_choice(options[0]) ) 
rock_btn.grid(row=3 ,column=1, pady=10)

Paper_btn= Button(window, text="Paper", bg="light pink", fg="black", width=15, command=player_choice(options[1]) ) 
Paper_btn.grid(row=3 ,column=3, pady=10)

Scissor_btn= Button(window, text="Scissor", bg="light green", fg="black", width=15, command=player_choice(options[2]) ) 
Scissor_btn.grid(row=3 ,column=5, pady=10, padx=100)

selected_label= Label(window, text="Your Selected Option:***", font=("Calibri", 10,), bg="white") 
selected_label.grid(row=5, column=0, pady=10, padx=0)
selected_label_output= Label(window, text="---", font=("Calibri", 10,), bg="white") 
selected_label_output.grid(row=5, column=1)

comp_selected_label= Label(window, text="Computer Selected Option:***", font=("Calibri", 10,), bg="white") 
comp_selected_label.grid(row=4, column=0, pady=10, padx=0)
comp_label_output= Label(window, text="---", font=("Calibri", 10,), bg="white") 
comp_label_output.grid(row=4, column=1)

player_score_label= Label(window, text="Your score:", font=("Calibri", 10,), bg="white") 
player_score_label.grid(row=5, column=2, pady=10, padx=0)
player_score_output= Label(window, text="---", font=("Calibri", 10,), bg="white") 
player_score_output.grid(row=5, column=3)

Comp_score_label= Label(window, text="Computer score:", font=("Calibri", 10,), bg="white") 
Comp_score_label.grid(row=4, column=2)
Comp_score_output= Label(window, text="---", font=("Calibri", 10,), bg="white") 
Comp_score_output.grid(row=4, column=3)

window.mainloop()
