import pandas
data = pandas.read_csv("nato_phonetic_alphabet.csv")
#TODO 1. Create a dictionary in this format:
{"A": "Alfa", "B": "Bravo"}

dict_of_nato = {rows.letter: rows.code for (index, rows) in data.iterrows()}


user_input = input("Enter a String").upper()
#TODO 2. Create a list of the phonetic code words from a word that the user inputs.

list = [dict_of_nato[word] for word in user_input]
print(list)