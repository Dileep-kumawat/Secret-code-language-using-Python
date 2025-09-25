# A python program to translate a message into secret code language. Using the rules below to translate normal English into secret code language

# Coding:
# if the word contains atleast 3 characters, remove the first letter and append it at the end now append three random characters at the starting and the end else: simply reverse the string

# Decoding:
# if the word contains less than 3 characters, reverse it else: remove 3 random characters from start and end. Now remove the last letter and append it to the beginning

# Your program should ask whether you want to code or decode

import sys,random

def random_num():
    return random.randrange(26)

def code():
    sentence = input("Enter your message to encrypt it : ")
    for string in sentence.split(" "):
        if len(string)>=3:
            alphabets=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
            string = alphabets[random_num()] + alphabets[random_num()] + alphabets[random_num()] +  string[1:] + string[0] + alphabets[random_num()] + alphabets[random_num()] + alphabets[random_num()]
            print(string,end=" ")
        else:
            print(string[::-1],end=" ")
    print("\n")

def decode():
    sentence = input("Enter your message to decrypt it : ")
    for string in sentence.split(" "):
        if len(string)>=3:
            string = string[3:-3]
            string = string[-1] + string[:-1]
            print(string,end=' ')
        else:
            print(string[::-1],end=" ")
    print("\n")

def main():
    print("___Welcome to Secret code language intreperter___")
    while 1:
        print("\n1.Code\n2.Decode\n3.Exit")
        ch = input("Enter your choice : ")
        match ch:
            case '1': code()
            case '2': decode()
            case '3': 
                print("___Thank you using our secret code language interpreter___")
                sys.exit()
            case _ : print("Invlalid choice!!!")

main()