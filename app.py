secret_number = 9
geuss_count = 0
geuss_limit = 3

while geuss_count < geuss_limit:
    geuss = int(input("Geuss: "))
    geuss_count += 1
    if geuss == secret_number:
        print("You win!")
        break       
else:    print("Sorry, you failed!")