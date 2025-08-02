"""
This program creates a monoalphabetic cipher from a permutation of the
English alphabet. The result is saved to a file in the same folder where
the script is executed.
"""

import random
import string


def main():
    """ Main function """

    file_name = 'key_alphabet.txt'

    random.seed()

    alphabet = string.ascii_uppercase

    # Makes a copy of the letters in random order
    key = random.sample(alphabet, k=len(alphabet))

    with open(file_name, 'w', encoding='utf-8') as file:
        for letter, new in zip(alphabet, key):
            file.write(f'{letter}:{new}\n')

    print(f'\n\nThe key alphabet has been saved in the file "{file_name}"\n\n')


if __name__ == '__main__':
    main()
