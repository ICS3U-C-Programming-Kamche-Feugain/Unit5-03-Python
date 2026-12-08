#!/usr/bin/env python3\
# Created By:Kamche
# Created on: December 1, 2026
# This program asks the user for levels
# of its grade to see if its valid or  not
def calc_mark(level):
    percentage = -1
    if level == "1":
        percentage = 55
    elif level == "2":
        percentage = 65
    elif level == "3":
        percentage = 75
    elif level == "4":
        percentage = 83

    return percentage


def main():
    level = input("Enter the level you want converted to a percentage: ")
    percentage = calc_mark(level)

    if percentage == -1:
        print("{} is not a valid level.".format(level))
    else:
        print("Level", level, " has a middle percentage of", percentage, "%")


if __name__ == "__main__":
    main()
