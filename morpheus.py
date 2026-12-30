from chatterbot.trainers import ListTrainer
from chatterbot import ChatBot
from telepot.loop import MessageLoop
import telepot
import time
import os

# bot settings
token = "YOUR_TELEGRAM_BOT_TOKEN"
#token = os.environ.get('token', None)
bot = telepot.Bot(token)



# User settings
AdminId = 123456789
toChat = -1001051029459
channelId = -1001053527757

morpheus = ChatBot(
    "Morpheus",
    storage_adapter="chatterbot.storage.SQLStorageAdapter",
    database="./MpDb.sqlite3",
    input_adapter="chatterbot.input.VariableInputTypeAdapter",
    output_adapter="chatterbot.output.OutputAdapter",
    logic_adapters=[
        {
            "import_path": "chatterbot.logic.BestMatch",
            "statement_comparison_function": "chatterbot.comparisons.levenshtein_distance",
            "response_selection_method": "chatterbot.response_selection.get_first_response"
        }
    ]
)

with open("./MorpheusConversation.txt") as f:
    conversation = f.readlines()
    morpheus.set_trainer(ListTrainer)
    morpheus.train(conversation)

def ai(msgcontent, chatId):
    try:
        msgcontent = msgcontent.replace("morpheus","")
        msgcontent = msgcontent.replace(","," ")
        user_input = msgcontent
        response = morpheus.get_response(user_input)
        bot.sendMessage(chatId,f"{response}")
        print(time.strftime(f"[%H:%M:%S] - Morpheus: {response}"))
    except Exception:
        pass

def engine(msg):
    contentType, chatType, chatId = telepot.glance(msg)
    if chatType == "channel":
        #########################
        channelName = msg['chat']['title']
        username = msg['chat']['username']
        #########################
        userId = "channel"
        #########################
        messageId = msg['message_id']
        msgcontent = msg['text'].lower()
        #########################
        print(time.strftime(f"[%H:%M:%S] - Received an input by @{username}: {msgcontent}"))
    else:
        #########################
        userId = msg['from']['id']
        username = msg['from']['username']
        #########################
        messageId = msg['message_id']
        try:
            msgcontent = msg['text'].lower()
        except KeyError:
            msgcontent = "Telegram service Message"
        #########################
        print(time.strftime(f"[%H:%M:%S] - Received an input by @{username}: {msgcontent}"))

    # AiChat
    if (msgcontent.find("morpheus") is not -1) and (contentType == "text"):
        ai(msgcontent, chatId)

    # Moderation
    if ((msgcontent.find("#offertadelgiorno") is not -1) or (msgcontent.find("#contest") is not -1) or (msgcontent.find("#codicisconto") is not -1)) and (chatId == channelId):
        bot.forwardMessage(toChat,channelId,messageId,disable_notification=None)

    if (msgcontent.startswith("/stats")) and (userId == AdminId):
        ChatMembers = bot.getChatMembersCount(chatId)
        bot.sendMessage(chatId,f"Iscrizioni utenti: {ChatMembers}",parse_mode="Markdown")

MessageLoop(bot, engine).run_as_thread()
print(time.strftime("[%x][%X] - Morpheus[v.0.2] Online"))
while True:
    pass
