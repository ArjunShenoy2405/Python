import random

#Define ASCII art associated with the remaining lives:

def lives_3():
    print('''
  +---+
  |   |
      |
      |
      |
      |
=========''')

def lives_2():
    print('''
  +---+
  |   |
  O   |
      |
      |
      |
=========''')

def lives_1():
    print(r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''')

def lives_lost():
    print(r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''')



#ACTUAL PROGRAM LOGIC:

word_list = ["arjun", "meteor", "uipath", "engineer", "learn", "automation"]
remaining_life = 3
word_guessed = False

original_word = random.choice(word_list)
original_word_letter_count = int(len(original_word))
answer_string = "Guess the word: "
dash_list = []
for i in range(0, original_word_letter_count):
    dash_list.append("_ ")

print(answer_string + "".join(dash_list))

while not word_guessed:
    if remaining_life == 0:
        lives_lost()
        print("Oops, you are out of life! GAME OVER")
        break
    else:
        if remaining_life == 3:
            lives_3()
        user_letter = input(f"Guess the letter in the word [Lives remaining: {remaining_life}]\n")
        if user_letter.lower() in original_word.lower():
            print("Awesome! You guessed the letter in the string")
            #Get indices of each letter into a list, so that we can iterate over it & replace the dash '_' with the user input letter
            user_letter_index = [i for i, char in enumerate(original_word) if char == user_letter]
            for index in user_letter_index:
                dash_list[index] = user_letter + " "
            print(answer_string + "".join(dash_list))
            if not "_ " in dash_list:
                print("Congratulations!! You guessed it all!")
                word_guessed = True
        else:
            remaining_life -= 1
            if remaining_life == 2:
                lives_2()
            elif remaining_life == 1:
                lives_1()
            print(f"Ouch, wrong guess. You lost a life")
