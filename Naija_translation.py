import tkinter as tk
window = tk.Tk()
window.title("NAIJA TRANSLATION")
window.geometry("500x400")

yoruba_dictionary={
    "Je":"Eat",
    "Lo":"Go",
    "Wa":"Come",
    "Mu":"Drink",
    "Sun":"Sleep",
    "Jeun":"Eat food",
    "Ka":"Read",
    "Ko":"Write",
    "So":"Speak",
    "Gbo":"Hear",
    "Ri":"See",
    "Fe":"Love",
    "ILe":"House",
    "Omi":"Water",
    "Owo":"Money",
    "Omo":"Child",
    "Iya":"Mother",
    "Baba":"Father",
    "Oja":"Market",
    "Ore":"Friend"
    }
    
def translate_word(): 
    word = word_entry.get().strip().title()
    meaning = yoruba_dictionary.get(word,"Word not found") 
    translation_result.config(text=meaning)   
selected_language=tk.StringVar()
selected_language.set("Choose a language")

language_menu = tk.OptionMenu(window,selected_language,"Yoruba")
language_menu.pack(pady=10)

word_label=tk.Label(window,
text="Enter Word")
word_label.pack(pady=10)

word_entry=tk.Entry(window)
word_entry.pack()
translation_label=tk.Label(window, text="Translated Word")

translation_label.pack(pady=10)

translation_result =tk.Label(
    window, text="",
    font=("Arial", 12)
    )
translation_result.pack(pady=5)
translate_button =tk.Button(window,
text="Translate",

command=translate_word)
translate_button.pack(pady=10)
    
window.mainloop()