print("Hello I am AI Bot.What is your name?:")
name=input()
print(f"Nice to meet you,{name}")
print("How are you feeling today (good/bad):")
mood=input().lower()
if mood =="good":
    print("I'm glad to hear that")
elif mood =="bad":
    print("I'm sorry to hear that.Hope things get beeter soon")
else:
    print("I see, sometimes it's hard to put feelings into words")

print("What is your hobby{name}")
hobby=input()
print("So you{hobby},by the way nice hobby")
print(f"It was nice chatting with you {name}.Goodbye")