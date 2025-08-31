# loop 
    #ask user quesion 
    #if user eneter y 
    # generate two random numers 
    # print them 
    # if user eneters n
    # print thank you message 
    # terminate 
    #else 
    #print invalid choice 

import random

while True:
    choice = input("Roll The Dice? (y/n): ").lower().strip()
    print(f'Your input is: {choice}')  # This line shows what the program "sees"
    if choice == 'y':
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        print(f'({die1}, {die2})')
    elif choice == 'n':
        print('Thanks for playing!')
        break
    else:
        print('Invalid Choice!')
