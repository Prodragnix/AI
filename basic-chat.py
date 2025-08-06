#greeting the user
print('Hello I am Codingal AI bot. What shall I call you?')
#get user input
name=input()
#respond to the user's name
print(f'nice to meet you, {name}.')
#ask a question
mood=input('How are you feeling today? Good or bad?').lower()
#use condition statements to respond based on input
if mood=='good':
    print('I am very happy to hear that.')
elif mood=='bad':
    print('I am sorry to hear that. Hope thingds get better soon.')
else:
    print('I am sorry, I do not understand that.')
#end conversation
print(f'It was nice chatting with you {name}. I must recharge now...')