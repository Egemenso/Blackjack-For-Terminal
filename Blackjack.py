from styles import boldprint
from styles import boldredprint
from styles import boldgreenprint
from styles import threedots
import time
import random
import sys

# WHATS LEFT

#   fix pileing
#   add betting system
#   add spliting system
#   add doubleing system
#   add insuance
#   implement a subtle cheat so the house is in favor and player is more likely to lose


# debug notes
#   after bj win program asks hit or stay 



user_choice = ""

player_A = 0
dealer_A = 0

player_cards = []
dealer_cards = []

player_cards_value = []
dealer_cards_value = []

dealer_total = 0
player_total = 0

hit_count = 0
dealer_draw_count = 0

def opening():
    print("")
    boldredprint("Welcome to 21,")
    time.sleep(1)
    boldprint("the cards are shown as numbers and letters (A, 2, 3, 4, 5, 6, 7, 8, 9, 10, J, Q, K)")
    time.sleep(1)
    print(" ")
    print(" ")
    input("press enter to deal the cards") 
    # Make it so only enter can be pressed 
    # the user shouldnt be able two write letters     

def main():
    opening()
    Shuffle()
    DealCards() #after DealCards it gets in a loop and continues inside functions
    #After this will ask hit or stay then program is looped in functions untill
    
def Shuffle():
    
    print("Shuffling cards")
    threedots(2)
    print("Dealing cards")
    threedots(2)
    print()

def Reset():
    global player_total
    global player_A
    global player_cards
    global player_cards_value
    global dealer_cards
    global dealer_total
    global dealer_A
    global dealer_cards_value
    global dealer_draw_count
    global user_choice
    global hit_count

    player_total = 0
    dealer_total = 0
    player_A = 0
    dealer_A = 0
    hit_count = 0
    dealer_draw_count = 0
    user_choice = ""
    player_cards_value.clear()
    dealer_cards_value.clear()
    player_cards.clear()
    dealer_cards.clear()

    anotherround()

def anotherround():
    global user_choice
    print()

    boldprint("Another round?")
    while True:
        user_choice = input("type q to quit, type c to continue playing: ").strip().lower() 
        if user_choice == "q" or user_choice == "c": 
            break
        print("please print q or c") 

    if user_choice == "c":   
        DealCards()

    if user_choice == "q":
        boldprint("Thank you for playing.")
        time.sleep(2)
        sys.exit()

def askhitstay():
    global hit_count

    while True:
        user_choice = input("type h to hit,type s to stay: ").strip().lower()
        if user_choice == "h" or user_choice == "s":
            break
        print("please print h or s")
                  

    if user_choice == "h":
        hit()
        
    if user_choice == "s":
        stay()
    
    
    if user_choice != "h" or "s":
        print()
        print("please type h or s and then press enter")
        askhitstay()



#CHEKING FOR ACE IN HAND AND SUBTRACTING 10 IF HAND TOTAL BIGGER THEN 21
#After chacking for an ace we check if bust or not 

def checkA_player():
    global player_A
    global player_total

    # While the players total is bigger then 21 we subtract 10 if he/she has Ace in hand
    # we repeat until player total is smaller then or equal to 21
    while player_total > 21 and player_A > 0:
            player_total -= 10
            player_A -= 1


    #checks for bust
    if player_total > 21:
        playerbust()
    
    askhitstay()

def checkA_dealer():
    global dealer_A
    global dealer_total

    # While the dealers total is bigger then 21 we subtract 10 if he/she has Ace in hand
    # we repeat until dealers total is smaller then or equal to 21    
    while dealer_A > 0 and dealer_total > 21:
        dealer_total -= 10
        dealer_A -= 1
   
    # Checks for bust 
    if dealer_total > 21:
        dealerbust()
    
    win()
    Reset()








# what to print in win/loss/blackjack/bust situations
# Show all cards before win loss for debuging and better look

def ShowAllCards():
    global player_cards
    global dealer_cards

    print()

    print("Your cards were: ", end="", flush=True)
    time.sleep(1)
    for _ in player_cards:
        print(str(_), " " , end="", flush = True)
        time.sleep(0.5) 

    print("                total: ",str(player_total))  
    print()

    print("Dealers cards were: ", end="", flush=True)
    time.sleep(1)
    for _ in dealer_cards:
        print(str(_), " " , end="", flush = True)
        time.sleep(0.5)    
    print("                total: ",str(dealer_total))
    print()       

def blackjack_loss():
    ShowAllCards()
    boldredprint("*****BLACKJACK*****") 
    time.sleep(1)
    print("")
    boldprint("You Lose.")
    Reset() 
    
def blackjack_win():
    ShowAllCards()
    boldgreenprint("*****BLACKJACK*****") 
    time.sleep(1)
    print("")
    boldprint("You win!") 
    Reset() 

def win():
    ShowAllCards()
    boldgreenprint("*****You Win!*****")
    Reset() 

def loss():
    ShowAllCards()
    boldredprint("*****You Lose.*****")   
    Reset() 

# style dealer bust and player bust    
def dealerbust():
    ShowAllCards()
    boldgreenprint("*****BUST*****")     
    time.sleep(1)
    print("")
    boldprint("You Win!")
    Reset() 
    
def playerbust():
    print("")
    boldredprint("*****BUST*****")     
    time.sleep(1)
    print("")
    boldprint("You Lose.")
    print("dealers total was: ", dealer_total)   
    print("your total was: ", player_total) 
    Reset() 

        

        
#HIT/STAY       

def hit():
    global player_total
    global hit_count
    global player_A

    # defined variable to be able to use the function many times
    hit_count += 1

    #pick card and add
    player_cards.append(random.choice(['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']))        
    #check cards value
    if player_cards[int(hit_count) + 1] in ['K', 'Q', 'J']:
        player_cards_value.append('10')
    elif player_cards[int(hit_count) + 1] in ['A']:
        player_cards_value.append('11')
        player_A += 1
    else:
        player_cards_value.append(player_cards[int(hit_count) + 1])

    player_total = int(player_total) + int(player_cards_value[int(hit_count) + 1])

    if player_total > 21:
            checkA_player()    
    
    
    
    print("Your cards are: ", end='', flush=True)
    time.sleep(0.5)

    
    # loop for hit count + 2 to display all player 
    # cards use variable a so we display from 0 till n
    a = 0
    for cards in player_cards:
        print(str(cards), " ", end="", flush=True)
        a = a + 1
    print("                  total: ",str(player_total),flush=True) 
    time.sleep(0.5)

    print("Dealer's cards are: # ",str(dealer_cards[1]) , end="", flush=True) 
    time.sleep(0.5)


    print()    

def stay():
    global player_total
    global dealer_total
    global dealer_draw_count
    global dealer_A

    #keep doing this untill dealer total is bigger then 17 or the players total
    while player_total > dealer_total or dealer_total < 17:
        
        dealer_draw_count += 1
        dealer_cards.append(random.choice(['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']))
        
        if dealer_cards[int(dealer_draw_count) + 1] in ['K', 'Q', 'J']: #if King Queen or Jack
            dealer_cards_value.append('10')
        elif dealer_cards[int(dealer_draw_count) + 1] in ['A']: #if Ace
            dealer_cards_value.append('11')
            dealer_A += 1
        else:
            dealer_cards_value.append(dealer_cards[int(dealer_draw_count) + 1]) #if normal card

        dealer_total += int(dealer_cards_value[int(dealer_draw_count) + 1]) #add the new card value to the total
        
        if dealer_total > 21: #we check for ace if not bust it continues
            checkA_dealer()
    

    #if it passed the loop then it is either bigger then 17 or bigger then players total
    
    if dealer_total > player_total:
        loss()

    if dealer_total < player_total:
        win()
    


#DEALING THE CARDS

def DealCards():
    global player_A
    global dealer_A
    global player_total
    global dealer_total

    # Deal two cards to player and dealer
    player_cards.append(random.choice(['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']))
    player_cards.append(random.choice(['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']))
    dealer_cards.append(random.choice(['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']))
    dealer_cards.append(random.choice(['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']))

    

    # Check if there is any K, Q, J in player_cards, dealer_cards and decide values
    if dealer_cards[0] in ['K', 'Q', 'J']:
        dealer_cards_value.append('10')
    elif dealer_cards[0] in ['A']:
        dealer_cards_value.append('11')
        dealer_A += 1
    else:
         dealer_cards_value.append(dealer_cards[0])


    if dealer_cards[1] in ['K', 'Q', 'J']:
            dealer_cards_value.append('10')
    elif dealer_cards[1] in ['A']:
        dealer_cards_value.append('11')
        dealer_A += 1
    else:
         dealer_cards_value.append(dealer_cards[1])


    if player_cards[0] in ['K', 'Q', 'J']:
        player_cards_value.append('10')
    elif player_cards[0] in ['A']:
        player_cards_value.append('11')
        player_A += 1
    else:
         player_cards_value.append(player_cards[0])


    if player_cards[1] in ['K', 'Q', 'J']:
            player_cards_value.append('10')
    elif player_cards[1] in ['A']:
         player_cards_value.append('11')
         player_A += 1
    else:
          player_cards_value.append(player_cards[1])
    
    # add the values to the total
    player_total = int(player_cards_value[1]) + int(player_cards_value[0])
    dealer_total = int(dealer_cards_value[1]) + int(dealer_cards_value[0]) 

    #show the cards after total is calculated
    print("Your cards are: ", str(player_cards[0]), str(player_cards[1]), end="", flush=True)
    print("                  total: ",str(player_total),flush=True) 
    time.sleep(0.5)
    print("")
    print("Dealer's cards are: # " , str(dealer_cards[1]))
    time.sleep(0.5)

    # check for blackjack
    if player_total == 21:
        blackjack_win()

    if dealer_total == 21:
        blackjack_loss()
    
    askhitstay()


# test() jumpstarts the program so you dont waste time
def quickstart():
    DealCards()




quickstart()

    






