# Name: Sarim Raza Ansari
# Roll number: 25K0064
def append_question():
    sentence = input("Enter a sentence (or quit): ")
    if sentence.lower() == "quit":
        return False
    if sentence.strip().endswith("?"):
        try:
            with open("questions.txt", "a", encoding="utf-8") as f:
                f.write(sentence.strip() + "\\n")
            print("Question saved.")
        except OSError as err:
            print("File error:", err)
    else:
        print("Not saved: sentence must end with a question mark.")
    return True

while append_question():
    pass
try:
    with open("questions.txt", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("No questions were saved.")
except OSError as err:
    print("File error:", err)
