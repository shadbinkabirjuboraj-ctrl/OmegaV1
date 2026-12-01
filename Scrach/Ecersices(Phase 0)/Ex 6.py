class Conversation:
    def __init__(self,):
        self.history = []
    def add_message(self,role, message):
        msg_dict = { "role" : role , "Message" : message}
        self.history.append(msg_dict)
    def print_history(self):
        for x in self.history:
            print(x)

conversation = Conversation()
msglimit = 0
while msglimit < 3:
    conversation.add_message(input("enter your name : "), input("enter your message : ") )
    msglimit += 1

conversation.print_history()
