import random

def name_to_number(name):
    if(name == 'rock'):
        return 0
    elif(name == 'Spock'):
        return 1
    elif(name == 'paper'):
        return 2
    elif(name == 'lizard'):
        return 3
    elif(name == 'scissors'):
        return 4
    else:
        print ("This element doesn't participate")
################################### 
def number_to_name(n):
     
    if(n == 0):
        return 'rock'
    elif(n == 1):
        return 'Spock'
    elif(n == 2):
        return 'paper'
    elif(n == 3):
        return 'lizard'
    elif(n == 4):
        return 'scissors'
    else:
        print ("This number doesn't participate")
##################################

def rpsls(player_choice):
    #player_choice = name_to_number(player_choice)
    computer_choice_num = random.randrange( 0, 5 )
    computer_choice_text = number_to_name( computer_choice_num )
    player_choice_num = name_to_number (player_choice)

    print("Player chooses " + player_choice)
    print("Computer chooses " + computer_choice_text)

    total = (computer_choice_num - player_choice_num) % 5
   
    if( total == 1 or total == 2 ):
        print ("Computer wins!")
    elif ( total == 4 or total == 3 ):
        print ("Player wins!")
    else:
        print ("Player and computer tie!")



rpsls("Spock")
rpsls("rock")
rpsls("lizard")