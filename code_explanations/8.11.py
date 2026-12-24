def send_messages(messages, sent_messages):
    while messages:
        a = messages.pop()
        sent_messages.append(a)
        print(a)
s = ["Привет!", "Как дела?", "Пока!"]
f = []
send_messages(s, f)

s = ["пупу"]
f = []
send_messages[:](s, f)

send_messages(s, f)