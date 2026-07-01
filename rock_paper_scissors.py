import random 

print('Yoo! Welcome to the game of ROCK PAPER SCISSORS....')

options=['ROCK', 'PAPER', 'SCISSORS']

play_again='Y'

while play_again == 'Y':

    user_choice=''

#now to prevent the user from entering any other value than options
    while user_choice not in options:
         user_choice=input('Enter Rock, Paper Or Scissors : ').upper()
    
         if user_choice not in options :
          print('Invalid input! try again')

    computer_choice=random.choice(options)

    print(f"You chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")

    if user_choice == computer_choice :
       print('Its a Tie!')

    elif user_choice == 'ROCK' and computer_choice == 'SCISSORS' :
       print('You win!')

    elif user_choice == 'PAPER' and computer_choice == 'ROCK':
       print('You win!')

    elif user_choice == 'SCISSORS' and computer_choice == 'PAPER':
       print('You Win!')

    else:
       print('computer wins!')

    play_again = input('Do you want to play again? (Y/N):').upper()

print('Thanks for playing!')

