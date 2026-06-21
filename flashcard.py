import tkinter as tk

def display():
    window = tk.Tk()
    window.title("Flashcard Mode")
    window.geometry("500x500")

    label = tk.Label(window, text="Welcome to Flashcard Mode!")
    label.pack()

    window.mainloop()

display()

# def createflashcards():
#     # while True:
        


# def flashcard():
#     print("Welcome to Flashcard mode!")
    


while True:
    
    question = input("Enter a question: ")
    answer = input("Enter the answer: ")
