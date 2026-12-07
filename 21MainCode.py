from printing_styles import boldprint
from printing_styles import boldredprint
from printing_styles import flash
import time
import random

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


def threedots(n=1):
    for _ in range(n):
        for i in range(3):
            print(".", end="", flush=True)
            time.sleep(0.5)
    print()
        

def main():
    print("")
    boldredprint("Welcome to 21,")
    time.sleep(1)
    boldprint("the cards are shown as numbers and letters (A, 2, 3, 4, 5, 6, 7, 8, 9, 10, J, Q, K)")
    time.sleep(3)
    print(" ")
    print(" ")
    input("press enter to deal the cards")

    DealMain()

    askhitstay()
    

def DealMain():
    print("Shuffling cards")
    threedots(2)
    print("Dealing cards")
    threedots(2)
    print()
    DealCards()

def checkbust_dealer():
     pass # TODO: check for bust after dealer pulls

def checkbust_player():
    pass  # TODO: check for bust after player pulls

def askhitstay():
    global hit_count
    
    user_choice = input("type h to hit,type s to stay: ").strip().lower()

    if user_choice == "h":
        hit()
        
    if user_choice == "s":
        stay()
    
    
    if user_choice != "h" or "s":
        print()
        print("please type h or s and then press enter")
        askhitstay()

def checkA_dealer():
    global dealer_A
    global dealer_total
        
    while dealer_A > 0 and dealer_total > 21:
        dealer_total -= 10
   

def stay():
    global player_total
    global dealer_total
    global dealer_draw_count
    global dealer_A

    while player_total > dealer_total or dealer_total < 17:
        dealer_draw_count += 1
        dealer_cards.append(random.choice(['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']))
        
        if dealer_cards[int(dealer_draw_count) + 1] in ['K', 'Q', 'J']:
            dealer_cards_value.append('10')
        elif dealer_cards[int(dealer_draw_count) + 1] in ['A']:
            dealer_cards_value.append('11')
            dealer_A += 1
        else:
            dealer_cards_value.append(dealer_cards[int(dealer_draw_count) + 1])

        dealer_total += int(dealer_cards_value[int(dealer_draw_count) + 1])

    if dealer_total > 21:
        checkA_dealer()

    if dealer_total > 21:
        dealerbust()

    if dealer_total > player_total:
        loss()

    if player_total > dealer_total:
        win()



        
def win():
    print("")
    boldredprint("*****You Win!*****") 
    print("dealers total was: ", dealer_total)   
    print("your total was: ", player_total) 

def loss():
    print("")
    boldredprint("*****You Lose.*****")   
    print("dealers total was: ", dealer_total)   
    print("your total was: ", player_total) 
    
def dealerbust():
    print("")
    boldredprint("*****BUST*****")     
    time.sleep(1)
    print("")
    boldprint("You Win!")
    print("dealers total was: ", dealer_total)   
    print("your total was: ", player_total) 
    
def playerbust():
    print("")
    boldredprint("*****BUST*****")     
    time.sleep(1)
    print("")
    boldprint("You Lose.")
    print("dealers total was: ", dealer_total)   
    print("your total was: ", player_total) 

def checkA_player():
    global player_A
    global player_total

    while player_total > 21 and player_A > 0:
            player_total -= 10
        

        
        

def hit():
    global player_total
    global hit_count
    global player_A

    hit_count += 1
    player_cards.append(random.choice(['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']))        
    print("Your cards are: ", end='', flush=True)

    a = 0

    for i in range(hit_count + 2):
        print(str(player_cards[a]), end=" ", flush=True)
        a = a + 1

    time.sleep(1.5)
    print("")
    print("Dealer's shown card is: ", str(dealer_cards[0]), flush=True)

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

    if player_total > 21:
        playerbust()
    else:
        askhitstay()


        
        
    


def DealCards():
    global player_A
    global dealer_A
    global player_total
    global dealer_total

    player_cards.append(random.choice(['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']))
    player_cards.append(random.choice(['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']))
    dealer_cards.append(random.choice(['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']))
    dealer_cards.append(random.choice(['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']))

    print("Your cards are: ", str(player_cards[0]), str(player_cards[1]))
    time.sleep(1.5)
    print("")
    print("Dealer's shown card is: ", str(dealer_cards[0]))
    time.sleep(1.5)

    #   Check if there is any K, Q, J in player_cards, first_dealer_card, seconddealer_card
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
    
    
    player_total = int(player_cards_value[1]) + int(player_cards_value[0])
    dealer_total = int(dealer_cards_value[1]) + int(dealer_cards_value[0]) 

    if player_total == 21:
        blackjack_win()

    if dealer_total == 21:
        blackjack_loss
    
     
def blackjack_loss():
    print("")
    boldredprint("*****BLACKJACK*****") 
    time.sleep(1)
    print("dealer's turned card was ", str(dealer_cards[1]))
    time.sleep(1)
    print("")
    boldprint("You Lose.")
 

def blackjack_win():
    print("")
    boldredprint("*****BLACKJACK*****") 
    time.sleep(1)
    print("")
    boldprint("You win!")



def test():
    DealCards()
    askhitstay()

# WHATS LEFT
#   debug the program so it doesnt let you play with the same hand even after you lose
#   after loss print the hidden card of dealer
#   ask to play again
#   optinal- add money


test()

    






