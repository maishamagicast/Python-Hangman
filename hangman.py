import random

pictorials= [
    r"""
       +---+
           |
           |
           |
          ===""", # 0 mistakes: The empty gallows
    r"""
       +---+
       O   |
           |
           |
          ===""", # 1 mistake: The head
    r"""
       +---+
       O   |
       |   |
           |
          ===""", # 2 mistakes: The torso
    r"""
       +---+
       O   |
      /|   |
           |
          ===""", # 3 mistakes: One arm
    r"""
       +---+
       O   |
      /|\  |
           |
          ===""", # 4 mistakes: Both arms
    r"""
       +---+
       O   |
      /|\  |
      /    |
          ===""", # 5 mistakes: One leg
    r"""
       +---+
       O   |
      /|\  |
      / \  |
          ==="""  # 6 mistakes: Full body (Game Over)
]


def pick_word():
    with open('easier.txt','r') as file:
        lines = [line.strip() for line in file if line.strip()]
    random_line=random.choice(lines)
    return random_line.split(' - ')
    
     



def Ascii_Art(mistakes,progress_display):
    print('\n')
    print(pictorials[mistakes])
    print('\nWord: '+''.join(progress_display))
    print('\n')


def IOHandler(guessed_letters):
    
    while True:
        input_letter=input('Guess a letter: ').lower()
        if input_letter in guessed_letters:
            print('Letter already guessed try again')
        elif not input_letter.isalpha():
            print('Only letters are allowed.')
        elif len(input_letter) !=1:
            print('Only one character is allowed per entry')
        else:
            guessed_letters.append(input_letter)
            return input_letter


def hangman():
    secret_word,hint=pick_word()
    formatted_secret_word=secret_word.lower()
    progress_display=['_']*len(secret_word)
    guessed_letters=[]
    attempts=6
    mistakes=0
    round=1

    print('====================Welcome to the Hangman Game====================')

    while attempts>0:
        print('\n')
        print(f'Round: {round} {progress_display} {hint}')
        round+=1
        if '_' not in progress_display:
            print('Congartulations (^‿^) ! You won!')
            return
        current_guess=IOHandler(guessed_letters)
        if current_guess in formatted_secret_word:
            for index, letter in enumerate(formatted_secret_word):
                if letter==current_guess:
                    progress_display[index]=current_guess
                    

        else :
            Ascii_Art(mistakes,progress_display)
            attempts-=1
            mistakes+=1
            print(f'Nope, {current_guess} is wrong')
            print(f'Attempts left: {attempts}')

    Ascii_Art(mistakes,progress_display)
    print(f'GAME OVER! The man was hanged (ㅠ﹏ㅠ). The word was {secret_word}')


if __name__=='__main__':
    hangman()    