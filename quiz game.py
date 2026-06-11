import tkinter as tk
from tkinter import messagebox

questions = [
    {
        'question': 'Which statement is used for exception handling?',
        'options': ['try', 'try:', 'except'],
        'answer': 'try'
    },
    {
        'question': 'What does abs() do?',
        'options': ['Returns absolute value', 'Rounds a number', 'Calculates average'],
        'answer': 'Returns absolute value'
    },
    {
        'question': 'What does def do?',
        'options': ['Defines the function', 'Makes a dictionary', 'Creates reusable code'],
        'answer': 'Creates reusable code'
    }
]

current_question = 0
score = 0
root = tk.Tk()
root.title('Python Quiz!')
root.geometry('520x320')
root.resizable(False, False)

question_label = tk.Label(root, text='', wraplength=500, justify='left', font=('Arial', 14))
question_label.pack(pady=(20, 10))

buttons_frame = tk.Frame(root)
buttons_frame.pack(pady=10)

option_buttons = []
for _ in range(3):
    button = tk.Button(buttons_frame, text='', width=40, height=2, font=('Arial', 12))
    button.pack(pady=5)
    option_buttons.append(button)

feedback_label = tk.Label(root, text='', font=('Arial', 12), fg='blue')
feedback_label.pack(pady=(10, 0))

navigation_frame = tk.Frame(root)
navigation_frame.pack(pady=10)

next_button = tk.Button(navigation_frame, text='Next Question', state='disabled', width=15, font=('Arial', 12))
next_button.pack()


def show_question():
    global current_question
    question_data = questions[current_question]
    question_label.config(text=f'Question {current_question + 1}: {question_data["question"]}')
    feedback_label.config(text='')
    next_button.config(state='disabled', text='Next Question')

    for index, button in enumerate(option_buttons):
        button.config(state='normal')
        button.config(text=question_data['options'][index])


def select_answer(option_text):
    global current_question, score
    question_data = questions[current_question]

    for button in option_buttons:
        button.config(state='disabled')

    if option_text == question_data['answer']:
        score += 1
        feedback_label.config(text='Correct!', fg='green')
    else:
        feedback_label.config(text=f"Incorrect. The correct answer is {question_data['answer']}", fg='red')

    if current_question < len(questions) - 1:
        next_button.config(state='normal')
    else:
        next_button.config(text='Show Score', state='normal')


def next_question():
    global current_question
    if current_question < len(questions) - 1:
        current_question += 1
        show_question()
    else:
        messagebox.showinfo('Quiz Complete', f'You scored {score} out of {len(questions)}!')
        root.destroy()

for button in option_buttons:
    button.config(command=lambda b=button: select_answer(b.cget('text')))

next_button.config(command=next_question)
show_question()
root.mainloop()

