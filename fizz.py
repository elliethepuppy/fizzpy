#!/usr/bin/python

import sys


def fizzbuzz(number: int):
    for i in range(number):
        word: str | int = ''
        match i % 3:
            case 0:
                word += 'fizz'
                match i % 5:
                    case 0:
                        word += 'buzz'
                    case _:
                        pass
            case _:
                match i % 5:
                    case 0:
                        word += 'buzz'
                    case _:
                        word = i
        print(word)


def main(args):
    if len(args) == 1:
        print("Error: too few arguments")
        print("Usage: `./fizz.py <positive integer larger than 0>`")
    elif int(args[1]) < 1:
        print("Error: number too small")
        print("Usage: `./fizz.py <positive integer larger than 0>`")
    else:
        number: int = int(args[1])
        fizzbuzz(number)

if __name__ == '__main__':
    main(sys.argv)
