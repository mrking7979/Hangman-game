import random
from tkinter import *
from tkinter import messagebox

words = [
    "python",
    "developer",
    "computer",
    "internship",
    "programming"
]

thoughts = [

    "🌟 Every mistake is a step toward success!",
    "💡 Learning is fun when you never give up!",
    "🚀 Small progress every day becomes big success!",
    "🎯 Winners keep trying until they succeed!",
    "😊 Believe in yourself and keep guessing!",
    "🔥 Smart minds learn from every try!",
    "🌈 Stay positive and enjoy the game!",
    "🏆 Confidence is the key to winning!"
]

window = Tk()

window.title("🎮 Hangama Game")
window.geometry("1150x780")
window.config(bg="#caf0f8")
window.resizable(False, False)

score = 0
wrong = 0
correct = 0
used_letters = []

selected_word = random.choice(words)

display_word = ["_"] * len(selected_word)

letter_mode = StringVar()
letter_mode.set("small")

current_thought = random.choice(thoughts)


def animate_button(widget, color1, color2):

    widget.bind(
        "<Enter>",
        lambda e: widget.config(
            bg=color2,
            padx=40,
            pady=14
        )
    )

    widget.bind(
        "<Leave>",
        lambda e: widget.config(
            bg=color1,
            padx=35,
            pady=12
        )
    )


def update_face():

    mood = correct - wrong

    if mood >= 6:
        emoji = "🥳"

    elif mood >= 5:
        emoji = "🤩"

    elif mood >= 4:
        emoji = "😄"

    elif mood >= 3:
        emoji = "😁"

    elif mood >= 2:
        emoji = "😊"

    elif mood >= 1:
        emoji = "🙂"

    elif mood == 0:
        emoji = "😐"

    elif mood == -1:
        emoji = "😕"

    elif mood == -2:
        emoji = "😟"

    elif mood == -3:
        emoji = "😢"

    elif mood == -4:
        emoji = "😭"

    else:
        emoji = "💀"

    emoji_label.config(text=emoji)


def update_game():

    word_label.config(
        text=" ".join(display_word)
    )

    score_label.config(
        text=f"⭐ Score : {score}"
    )

    chance_label.config(
        text=f"❤️ Chances Left : {6 - wrong}"
    )

    progress = ""

    for letter in display_word:

        if letter == "_":
            progress += "⬜ "

        else:
            progress += "🟩 "

    progress_label.config(text=progress)

    used_count.config(
        text=f"🔤 Letters Used : {len(used_letters)}"
    )

    update_face()


def show_used_letters():

    if len(used_letters) == 0:

        messagebox.showinfo(
            "Used Letters",
            "No letters used yet."
        )

    else:

        messagebox.showinfo(
            "Used Letters",
            "Letters Used:\n\n" + "   ".join(used_letters)
        )


def check_letter(event=None):

    global wrong
    global score
    global correct

    letter = entry.get()

    entry.delete(0, END)

    if letter_mode.get() == "capital":

        letter = letter.upper()

        check_word = selected_word.upper()

    else:

        letter = letter.lower()

        check_word = selected_word.lower()

    if len(letter) != 1 or not letter.isalpha():

        message_label.config(
            text="❌ Enter only one letter",
            fg="#ef4444"
        )

        return

    if letter in used_letters:

        message_label.config(
            text="⚠️ Letter already used",
            fg="#f59e0b"
        )

        return

    used_letters.append(letter)

    if letter in check_word:

        found = 0

        for i in range(len(check_word)):

            if check_word[i] == letter:

                if display_word[i] == "_":

                    display_word[i] = letter

                    found += 1

                    score += 10

        correct += found

        good_messages = [
            "🎉 Amazing Guess!",
            "🔥 Brilliant!",
            "😄 Nice Choice!",
            "🌟 Great Job!",
            "💚 Correct Letter!"
        ]

        message_label.config(
            text=random.choice(good_messages),
            fg="#16a34a"
        )

    else:

        wrong += 1

        score -= 5

        bad_messages = [
            "😅 Oops Wrong!",
            "😢 Try Again!",
            "💔 Wrong Guess!",
            "😟 Not Correct!",
            "😭 Better Luck Next!"
        ]

        message_label.config(
            text=random.choice(bad_messages),
            fg="#dc2626"
        )

    update_game()

    if "_" not in display_word:

        emoji_label.config(text="🥳")

        messagebox.showinfo(
            "Winner",
            f"🏆 Congratulations!\n\nYou Won!\n\nWord : {selected_word}\nScore : {score}"
        )

    if wrong >= 6:

        emoji_label.config(text="💀")

        messagebox.showerror(
            "Game Over",
            f"😭 Game Over!\n\nCorrect Word : {selected_word}"
        )


def restart_game():

    global selected_word
    global display_word
    global wrong
    global score
    global used_letters
    global correct

    selected_word = random.choice(words)

    display_word = ["_"] * len(selected_word)

    wrong = 0

    correct = 0

    score = 0

    used_letters = []

    subtitle.config(
        text=random.choice(thoughts)
    )

    selected_word_label.config(
        text=selected_word.upper()
    )

    message_label.config(text="")

    update_game()


top_frame = Frame(
    window,
    bg="#caf0f8"
)

top_frame.pack(pady=15)

title = Label(
    top_frame,
    text="🎮 HANGAMA GAME 🎮",
    font=("Poppins", 36, "bold"),
    bg="#caf0f8",
    fg="#0077b6"
)

title.pack()

subtitle = Label(
    top_frame,
    text=current_thought,
    font=("Arial", 15, "bold"),
    bg="#caf0f8",
    fg="#475569"
)

subtitle.pack(pady=5)

main_box = Frame(
    window,
    bg="white",
    width=930,
    height=650,
    highlightbackground="#90e0ef",
    highlightthickness=6
)

main_box.pack(pady=10)

emoji_label = Label(
    main_box,
    text="😐",
    font=("Arial", 110),
    bg="white"
)

emoji_label.pack(pady=10)

progress_title = Label(
    main_box,
    text="WORD PROGRESS",
    font=("Arial", 15, "bold"),
    bg="white",
    fg="#0f172a"
)

progress_title.pack()

progress_label = Label(
    main_box,
    text="",
    font=("Arial", 24),
    bg="white",
    fg="#22c55e"
)

progress_label.pack(pady=5)

word_label = Label(
    main_box,
    text=" ".join(display_word),
    font=("Consolas", 45, "bold"),
    bg="white",
    fg="#1e293b"
)

word_label.pack(pady=20)

entry = Entry(
    main_box,
    font=("Arial", 24),
    justify="center",
    width=8,
    bd=0,
    bg="#e0f2fe",
    fg="#0f172a",
    insertbackground="#0f172a"
)

entry.pack(ipady=10)

entry.bind("<Return>", check_letter)

mode_frame = Frame(
    main_box,
    bg="white"
)

mode_frame.pack(pady=10)

small_radio = Radiobutton(
    mode_frame,
    text="Small Letters",
    variable=letter_mode,
    value="small",
    font=("Arial", 13, "bold"),
    bg="white",
    fg="#2563eb",
    selectcolor="#dbeafe"
)

small_radio.grid(row=0, column=0, padx=20)

capital_radio = Radiobutton(
    mode_frame,
    text="Capital Letters",
    variable=letter_mode,
    value="capital",
    font=("Arial", 13, "bold"),
    bg="white",
    fg="#dc2626",
    selectcolor="#fee2e2"
)

capital_radio.grid(row=0, column=1, padx=20)

button_frame = Frame(
    main_box,
    bg="white"
)

button_frame.pack(pady=25)

guess_button = Button(
    button_frame,
    text="Guess",
    font=("Arial", 16, "bold"),
    bg="#06d6a0",
    fg="white",
    padx=35,
    pady=12,
    bd=0,
    cursor="hand2",
    command=check_letter
)

guess_button.grid(row=0, column=0, padx=15)

restart_button = Button(
    button_frame,
    text="Restart",
    font=("Arial", 16, "bold"),
    bg="#3b82f6",
    fg="white",
    padx=35,
    pady=12,
    bd=0,
    cursor="hand2",
    command=restart_game
)

restart_button.grid(row=0, column=1, padx=15)

used_button = Button(
    button_frame,
    text="Used Letters",
    font=("Arial", 16, "bold"),
    bg="#f59e0b",
    fg="white",
    padx=35,
    pady=12,
    bd=0,
    cursor="hand2",
    command=show_used_letters
)

used_button.grid(row=0, column=2, padx=15)

animate_button(
    guess_button,
    "#06d6a0",
    "#05b388"
)

animate_button(
    restart_button,
    "#3b82f6",
    "#2563eb"
)

animate_button(
    used_button,
    "#f59e0b",
    "#d97706"
)

message_label = Label(
    main_box,
    text="",
    font=("Arial", 18, "bold"),
    bg="white"
)

message_label.pack(pady=10)

stats_frame = Frame(
    main_box,
    bg="white"
)

stats_frame.pack(pady=10)

score_label = Label(
    stats_frame,
    text="⭐ Score : 0",
    font=("Arial", 18, "bold"),
    bg="#fff4cc",
    fg="#eab308",
    padx=30,
    pady=12
)

score_label.grid(row=0, column=0, padx=20)

chance_label = Label(
    stats_frame,
    text="❤️ Chances Left : 6",
    font=("Arial", 18, "bold"),
    bg="#ffe4e6",
    fg="#ef4444",
    padx=30,
    pady=12
)

chance_label.grid(row=0, column=1, padx=20)

used_count = Label(
    main_box,
    text="🔤 Letters Used : 0",
    font=("Arial", 15, "bold"),
    bg="white",
    fg="#475569"
)

used_count.pack(pady=10)

selected_word_title = Label(
    main_box,
    text="📚 CURRENT SELECTED WORD",
    font=("Arial", 14, "bold"),
    bg="white",
    fg="#0f172a"
)

selected_word_title.pack(pady=(10, 5))

selected_word_label = Label(
    main_box,
    text=selected_word.upper(),
    font=("Consolas", 20, "bold"),
    bg="#dbeafe",
    fg="#2563eb",
    padx=35,
    pady=12
)

selected_word_label.pack()

footer = Label(
    window,
    text="✨ Enjoy Learning While Playing ✨",
    font=("Arial", 12, "italic"),
    bg="#caf0f8",
    fg="#475569"
)

footer.pack(pady=10)

update_game()

window.mainloop()
# python main.py