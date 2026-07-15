import random
from shlex import join

letter = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v',
          'w', 'x', 'y', 'z''A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R',
          'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
number = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', "@", "#", "$", "%", "^", "&", "*"]

letter_value = int(input("How many letters would you like in your password?\n"))
number_value = int(input("How many numbers would you like in your password?\n"))
symbol_value = int(input("How many symbols would you like in your password?\n"))


password_list = []

# letters
for char in range(0, letter_value):
    password_list.append(random.choice(letter))

# number
for num in range(0, number_value):
    password_list.append(random.choice(number))

# symbols
for sym in range(0, symbol_value):
    password_list.append(random.choice(symbols))

random.shuffle(password_list)
print(join(password_list))