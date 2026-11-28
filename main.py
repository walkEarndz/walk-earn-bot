import telebot
import sqlite3, random, time

TOKEN = 9083890140:AAHj_cnIqWLvAXqx5K3wJz5NLTPud6s9fzk
bot = telebot.TeleBot(TOKEN)

conn = sqlite3.connect("walk.db", check_same_thread=False)
cur = conn.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, points INTEGER DEFAULT 0, last_walk INTEGER DEFAULT 0)")
conn.commit()

@bot.message_handler(commands=['start'])
def start(m):
    bot.send_message(m.chat.id, "اهلا بيك في Walk Earn 🚶💰\nاكتب /walk باش تربح نقاط")

@bot.message_handler(commands=['walk'])
def walk(m):
    pts = random.randint(10, 50)
    cur.execute("INSERT OR IGNORE INTO users (id, username, points) VALUES (?,?,0)", (m.from_user.id, m.from_user.username))
    cur.execute("UPDATE users SET points=points+? WHERE id=?", (pts, m.from_user.id))
    conn.commit()
    bot.send_message(m.chat.id, f"ربحت +{pts} نقطة 🎉")

@bot.message_handler(commands=['balance'])
def bal(m):
    cur.execute("SELECT points FROM users WHERE id=?", (m.from_user.id,))
    r = cur.fetchone()
    bot.send_message(m.chat.id, f"رصيدك: {r[0] if r else 0} نقطة")

print("Bot running...")
bot.infinity_polling()
