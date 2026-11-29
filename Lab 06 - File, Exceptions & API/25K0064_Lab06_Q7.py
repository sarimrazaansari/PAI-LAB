# Name: Sarim Raza Ansari
# Roll number: 25K0064
def correct_sentence():
    try:
        with open("replacement_needed.txt", encoding="utf-8") as f:
            sentence = f.read()
        print("Sentence:", sentence)
        old = input("Incorrect letter/character to replace: ")
        new = input("Correct letter/character: ")
        if len(old) != 1 or len(new) != 1:
            print("Enter exactly one character for each.")
            return
        if sentence.count(old) != 1:
            print("The selected character must occur exactly once.")
            return
        corrected = sentence.replace(old, new, 1)
        with open("corrected_sentence.txt", "w", encoding="utf-8") as f:
            f.write(corrected)
        print("Corrected:", corrected)
    except FileNotFoundError:
        print("Create replacement_needed.txt with the provided sentence first.")
    except PermissionError:
        print("Permission denied.")
    except OSError as err:
        print("File error:", err)

correct_sentence()
