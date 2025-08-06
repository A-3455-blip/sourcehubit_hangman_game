import random 
import os
import time 
import string
import sys
import textwrap

# Word list for the game
words_for_task = ['hello', 'akarsh', 'adarsh', 'aruna', 'dinesh', 'pushpavathi']

def main():
    print(textwrap.dedent("""
        This is a Hangman Game!
                +---+
                |   |
                O   |
               /|\\  |
               / \\  |
                    |
        ============
        
        You have a maximum of 6 chances and 30 seconds to guess the word.
        Let's start the game!
        All the best!
    """))

    selected_word = random.choice(words_for_task)
    word_length = len(selected_word)

    # Give a hint
    hint_indices = random.sample(range(1, word_length - 1), 2)  # exclude first & last
    hint_word = [char if idx in hint_indices else "_" for idx, char in enumerate(selected_word)]
    print("Hint:", " ".join(hint_word))

    max_chances = 6
    timeout = time.perf_counter() + 30

    try:
        while max_chances > 0:
            remaining_time = int(timeout - time.perf_counter())
            if remaining_time <= 0:
                print("⏰ Time is over! Game ended.")
                sys.exit()

            print(f"\n⏳ You have {remaining_time} seconds and {max_chances} attempts left.")
            answer = input("Your guess: ").strip().lower()

            if not answer:
                print("⚠️ Please enter a word.")
                continue

            if answer == selected_word:
                print("🎉 Congratulations! Your answer is correct.")
                sys.exit()
            else:
                print("❌ Incorrect guess.")
                max_chances -= 1

        print(f"\n❌ You've used all chances. The correct word was '{selected_word}'.")

    except KeyboardInterrupt:
        print("\n🚪 Game exited by user.")
        sys.exit()

main()
