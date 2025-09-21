import random

word_bank = ["tree" , "book","bule", "train", "fish", "woman", "freedom", "iran", "sky","life"]

user_mistakes = 0

good_char = []
bad_char = []
x = random.randint(0, len(word_bank)-1)

word = word_bank[x]

while user_mistakes <6:

    for i in range (len (word)):
        if word[i] in good_char:
             print(word [i], end="")
        else:
            print("-", end="")
#if ....:
#print

    user_char = input(" plese write yor guess: ")
    if len(user_char)==1:


        if user_char in word:
            good_char.append(user_char)

            print("bale")

        else:
            bad_char.append(user_char)
            user_mistakes +=1
            print ("kher")
    else:
        print ("mase adam vared kon")

if user_mistakes == 6:
    print("game over")