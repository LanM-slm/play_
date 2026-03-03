import random
m = []
n = []

questions = [
    {'question': 'Столица Франции?',
     'options':['A) Рим', 'B) Мадрид', 'C) Париж', 'D) Берлин'],
     'answer': 'c'},
    {'question': 'Сколько планет в Солнечной системе?',
     'options': ['A) 7', 'B) 10', 'C) 9', 'D) 8'],
     'answer': 'b'},
    {'question': 'Кто написал роман «Война и мир»?',
     'options': ['A) Лев Толстой', 'B) Фёдор Достоевский', 'C) Александр Пушкин', 'D) Николай Гоголь'],
     'answer': 'b'},
    {'question': 'Какая самая длинная река в мире?',
     'options': ['A) Амазонка', 'B) Миссисипи', 'C) Янцзы', 'D) Нил'],
     'answer': 'd'},
    {'question': 'Какой элемент обозначается символом O?',
     'options': ['A) Кислород', 'B) Золото', 'C) Осмий', 'D) Водород'],
     'answer': 'a'},
    {'question': 'В каком году человек впервые полетел в космос?',
     'options': ['A) 1957', 'B) 1961', 'C) 1968', 'D) 1969'],
     'answer': 'b'},
    {'question': 'Кто был первым президентом США?',
     'options': ['A) Авраам Линкольн', 'B) Джордж Вашингтон', 'C) Томас Джефферсон', 'D) Джон Адамс'],
     'answer': 'b'},
    {'question': 'Как называется самая большая планета Солнечной системы?',
     'options': ['A) Нептун', 'B) Уран', 'C) Сатурн', 'D) Юпитер'],
     'answer': 'b'},
    {'question': 'Сколько континентов на Земле?',
     'options': ['A) 7', 'B) 6', 'C) 5', 'D) 8'],
     'answer': 'a'},
    {'question': 'Какая страна подарила миру пиццу?',
     'options': ['A) Испания', 'B) Италия', 'C) Франция', 'D) Греция'],
     'answer': 'b'}

]

random.shuffle(questions)
count = 0
total = []
m = []

while True:
    for el in questions[:5]:
        print(el['question'])
        total.append(el['question'])
        for i in el['options']:
            print(i)
        user = input('Enter an answer(abcd): ').lower()

        if not user.isalpha():
            print('Enter only letters: ')

        if user == el['answer']:
            count += 1
            print('Your answer is right: ')
        else:
            print('Your answer is false: ')

    if len(total) == 5:
        break

print('Count of your right answers: ', count)







        
        
    
