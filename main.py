from random import choice
from random import shuffle
from random import sample
import string


'''def file_creation():
    file_name = 'Password Storage 6900.txt'

    default = "Used For: "

    try:
        with open(file_name, 'a') as file:
            file.write(default)
            if file_name:
                print("Adding to exisiting file")
            else:
                print("File created")
    except FileNotFoundError:
        print("Can't find the file my guy. The path is invaild or inaccessible")
    except PermissionError:
        print("Don't have permission to do that bud")
    except Exception as e:
        print("OH NO SOMETHING WENT WRONG ", e)

    return file_name'''


def user_created_password():

    user_password = []

    while True:

        symbol_input = input("One special character ").strip()

        if 1 >= len(symbol_input) and not symbol_input.isalnum():
            break
        else:
            print("Just one special character. Must be a special character")
            continue
    
    while True:
        phrase_input = input("Give me a phrase ").replace(" ", "").lower()
        if 8 <= len(phrase_input) and phrase_input.isalpha():
            break
        else:
            print("Phrase needs to be 8 characters long and should have no numbers or special characters!")
            continue

    while True:
        try:
            num_input = int(input("Give me a number "))
            break
        except ValueError:
            print("Invalid input! Needs to be a number!")

    convert_num = str(num_input)

    ran_char = ''.join(choice((str.upper, str.lower))(char) for char in
                       phrase_input)

    user_password.append(symbol_input)
    user_password.append(ran_char)
    user_password.append(convert_num)

    
    return user_password


def password_generator(password):

    password_shuffle = shuffle(password)

    password_shuffle = ''.join(password)

    print(password_shuffle)
    return password_shuffle


def append_file(file_name, appended_uses,appended_password):

    try:
        with open(file_name, 'a+') as file:
            file.write("Password: " + appended_password + '\n')
            file.write("Uses: " + appended_uses + '\n')
            
            print(f"Password and uses appended to {file_name} successfully")
            
    except FileNotFoundError:
       print("Can't find the file my guy. The path is invaild or inaccessible")
    except TypeError:
        print("Something is wrong with the types you are using!")


def main():

    print("Welcome to the Password Generator 6900!")

    used_for = input("What will the password be used for? ")

    file_name = input("Name your file: " ) + ".txt"

    if file_name:
        print("Adding to exisiting file")
    else:
        print("creating a new file")
      
    user_password = user_created_password()

    appended_password = password_generator(user_password)


    append_file(file_name,used_for,appended_password)

main()