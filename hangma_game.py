import random 
import os
import time 
import string
import sys

#it is word list for project where string/word is there
words_for_task=['hello','akarsh','adarsh','aruna','dinesh','pushpavathi']


#root code which run the project
def main():
        print( """ This is a hangman game 
                +---+
                |   |
                O   |
                /|\\ |
                / \\ |
                        |
                ========= """
        
                "You have maximum of 6 chance with only 30 seconds time......"
                """ Lets Starts the Game """
                "All the best.......")
        #selecting random words
        #assigning random words & finding lenght for task
        selected_words=random.choice(words_for_task)
        number=len(selected_words)
        #hint showing
        hint_indices = random.sample(range(1, number - 1), 2)  # avoid first/last letter
        hint_word = [letter if idx in hint_indices else "_" for idx, letter in enumerate(selected_words)]
        print("Hint:", " ".join(hint_word))

        chance=5
        time_out=time.perf_counter()+20
        #setting or checking the answer
        while chance!=0:
                if time.perf_counter() >= time_out:
                        print("Time is over... ")
                        sys.exit()
                else:              
                        answer = input().strip().lower()

                        #checking if user enter enough input

                        if answer.lower()!=selected_words.lower():
                                print("answer is not correct")

                        else:
                                print("Congragulations!.......You're answer is correct")
                                sys.exit()
                                break
                                #seting chance as 5
                chance-=1   
                remaining = int(time_out - time.perf_counter())
                print(f"You have {remaining} seconds left")


        if chance==0:
                print("you have entered maximum chance....")

main()





