import pandas


with open("nato_phonetic_alphabet.csv") as data:
    table = pandas.read_csv(data)

new_dict = {row.letter: row.code for (index, row) in table.iterrows()}


def generate_nato():
    try:
        word = input("Enter a word:").upper()
        nato_words = [new_dict[key] for key in word]
    except KeyError:
        print("Sorry, only letters in the alphabet please!")
        generate_nato()
    else:
        print(nato_words)


generate_nato()
