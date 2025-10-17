print('HELLO USER TO HANGMAN GAME ')
word=input('Write a word and let your friend guess the word ').lower()
word=word.strip()
spaces=[]
for i in word:
    spaces.append('_')
print(' '.join(spaces))


hangman = ['''
  +---+
  |   |
      |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========''']
tries=6
guessed_letters=[]
while '_' in spaces and tries > 0 :
    guessed = input('guess the whole word or a letter by letter').lower()
    guessed=guessed.strip()
    if guessed == word:
        break
    if guessed in guessed_letters:
        print(f'you have already tried this {guessed}\nTry again')
        continue
    guessed_letters.append(guessed)
    if guessed not in word:
        tries -= 1
    for index, letter in enumerate(word):
        if letter == guessed:
            spaces[index] = guessed
    print(' '.join(spaces))
    print(f'you have {tries} tries left')
    print(hangman[6 - tries])
if tries == 0:

    print('you lose')
else:
    print(f'you win the word is : {word} ')



#the second way of enumerate
#import random
## قائمة الكلمات
#words = ['office','panda','cabin','ginger']

## اختيار كلمة عشوائية
#random_words = random.choice(words)

## إنشاء قائمة العرض (underscores)
#lists = []
#for i in random_words:
#    lists.append('_')

#print(lists)

## تخمين المستخدم
#guessed = input('please guess a letter : ').lower()

## استخدام enumerate بدل range(len(...))
#for position, letter in enumerate(random_words):
#    if letter == guessed:     # نقارن التخمين بالحرف الصحيح في الكلمة
#        lists[position] = guessed   # استبدال underscore بالحرف الصحيح

#print(lists)