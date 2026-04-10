# This is a mini project to help me learn the NATO Alphabet lol

import random
NATOLIST = ("ALPHA", "BRAVO", "CHARLIE", "DELTA", "ECHO", "FOXTROT", "GOLF", "HOTEL", "INDIA", "JULIETT", "KILO", "LIMA", "MIKE", "NOVEMBER", "OSCAR", "PAPA", "QUEBEC", "ROMEO", "SIERRA", "TANGO", "UNIFORM", "VICTOR", "WHISKEY", "X-RAY", "YANKEE", "ZULU")
ALPHABET = ("A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z")

natoDict = {}
for i in range(26):
    natoDict[ALPHABET[i]] = NATOLIST[i]

def main():
    print("Hi i haven't coded in a while but i got bored so we're gonna learn the NATO Alphabet")

    while True:
        print(
            "(1) Study List\n" \
            "(2) Try in Alphabetical Order\n" \
            "(3) Randomized One List\n" \
            "(4) Randomized Infinite\n" \
            "(5) Leave"
        )

        userInput = input("Enter number to start: ")
        if userInput == "1":
            print(NATOLIST)

        elif userInput == "2":
            print("\nLet's get started!\n")

            correctCounter = 26
            missedLyst = []

            for i in range(26):
                # take the ordered key from dictionary, then ask user to type the value and compare
                userInput = input(ALPHABET[i] + " : ")
                if userInput.upper() == natoDict[ALPHABET[i]]:
                    print("Correct\n")

                else:
                    print("Incorrect -- " + natoDict[ALPHABET[i]] + "\n")
                    correctCounter -= 1
                    missedLyst.append(natoDict[ALPHABET[i]])

            # combines the missedLyst words into one readable sentence
            st = ", ".join(missedLyst)
            print("You got " + str(correctCounter) + "/26.")
            print("Missed: " + st)

        elif userInput == "3":
            # create a new list that copies the alphabet tuple, letters will be removed
            alphList = list(ALPHABET)
            correctCounter = 26
            missedLyst = []

            print("\nRandom Testing : Provide The Correct Answer or type 0 to exit")
            print(len(alphList))
            while True:

                # Conditional that stops when list is []
                if len(alphList) == 0:
                    break
                letter = alphList[random.randint(0, len(alphList) - 1)]
                # answer = myDict[letter]
                userAnswer = input(letter + " : ")

                if userAnswer == "0":
                    break

                elif userAnswer.upper() == natoDict[letter]:
                    print("Correct\n")

                else:
                    print("Incorrect -- " + natoDict[letter] + "\n")
                    correctCounter -= 1
                    missedLyst.append(natoDict[letter])

                # After completing one letter, remove from list
                alphList.remove(letter)
                
            st = ", ".join(missedLyst)
            print("You got " + str(correctCounter) + "/26.")
            print("Missed: " + st)

        elif userInput == "4":

            totalPrompts = 0
            incorrectCounter = 0
            print("\nRandom Testing (Infinite) : Provide The Correct Answer or type 0 to exit")

            while True:
                letter = ALPHABET[random.randint(0, 25)]
                userAnswer = input(letter + " : ")

                if userAnswer.upper() == natoDict[letter]:
                    print("Correct\n")

                elif userAnswer == "0":
                    break
                
                else:
                    print("Incorrect -- " + natoDict[letter] + "\n")
                    incorrectCounter += 1
                
                totalPrompts += 1
            print("You got " + str(totalPrompts - incorrectCounter) + "/" + str(totalPrompts) + "\n")

        elif userInput == "5":
            break

if __name__ == "__main__":
    main()