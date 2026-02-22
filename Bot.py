import sqlite3
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import KeyboardButton, ReplyKeyboardMarkup
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.storage.memory import MemoryStorage

# 🔑 Token va Admin ID to‘g‘ridan‑to‘g‘ri
TOKEN = "8372724237:AAHtSS3jBJevW_9IaGLIArsjuSIvSFtK2HQ"
ADMIN_ID = 5843567996

bot = Bot(token=TOKEN)
dp = Dispatcher(storage=MemoryStorage())

# ===== DB =====
db = sqlite3.connect("schedule.db")
cur = db.cursor()
cur.execute("""
CREATE TABLE IF NOT EXISTS schedule (
    day TEXT, start TEXT, end TEXT, subject TEXT, teacher TEXT
)
""")
db.commit()

# ===== FSM =====
class AddLesson(StatesGroup):
    day = State()
    start = State()
    end = State()
    subject = State()
    teacher = State()

# ===== Tugmalar =====
user_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📅 Bugungi darslar")],
        [KeyboardButton(text="📆 Haftalik jadval")]
    ],
    resize_keyboard=True
)

admin_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="➕ Dars qo‘shish")],
        [KeyboardButton(text="🗑 Jadvalni tozalash")]
    ],
    resize_keyboard=True
)

# ===== Handlers =====
@dp.message(Command("start"))
async def start(msg: types.Message):
    await msg.answer("📚 Dars jadvali boti", reply_markup=user_kb)

@dp.message(Command("admin"))
async def admin(msg: types.Message):
    if msg.from_user.id == ADMIN_ID:
        await msg.answer("🔐 Admin panel", reply_markup=admin_kb)

@dp.message(lambda m: m.text == "📅 Bugungi darslar")
async def today(msg: types.Message):
    cur.execute("SELECT * FROM schedule WHERE day='bugun'")
    rows = cur.fetchall()
    if not rows:
        await msg.answer("Bugun dars yo‘q")
        return
    text = "📅 Bugungi darslar:\n\n"
    for r in rows:
        text += f"⏰ {r[1]}–{r[2]}\n📘 {r[3]}\n👨‍🏫 {r[4]}\n\n"
    await msg.answer(text)

@dp.message(lambda m: m.text == "➕ Dars qo‘shish")
async def add_start(msg: types.Message, state: FSMContext):
    if msg.from_user.id != ADMIN_ID:
        return
    await msg.answer("Kun yozing (bugun):")
    await state.set_state(AddLesson.day)

@dp.message(AddLesson.day)
async def add_day(msg: types.Message, state: FSMContext):
    await state.update_data(day=msg.text)
    await msg.answer("Boshlanish vaqti (08:30):")
    await state.set_state(AddLesson.start)

@dp.message(AddLesson.start)
async def add_start_time(msg: types.Message, state: FSMContext):
    await state.update_data(start=msg.text)
    await msg.answer("Tugash vaqti (09:15):")
    await state.set_state(AddLesson.end)

@dp.message(AddLesson.end)
async def add_end(msg: types.Message, state: FSMContext):
    await state.update_data(end=msg.text)
    await msg.answer("Fan nomi:")
    await state.set_state(AddLesson.subject)

@dp.message(AddLesson.subject)
async def add_subject(msg: types.Message, state: FSMContext):
    await state.update_data(subject=msg.text)
    await msg.answer("O‘qituvchi ism familiyasi:")
    await state.set_state(AddLesson.teacher)

@dp.message(AddLesson.teacher)
async def add_teacher(msg: types.Message, state: FSMContext):
    data = await state.get_data()
    cur.execute("INSERT INTO schedule VALUES (?,?,?,?,?)",
                (data["day"], data["start"], data["end"], data["subject"], msg.text))
    db.commit()
    await msg.answer("✅ Dars qo‘shildi", reply_markup=admin_kb)
    await state.clear()

@dp.message(lambda m: m.text == "🗑 Jadvalni tozalash")
async def clear(msg: types.Message):
    if msg.from_user.id == ADMIN_ID:
        cur.execute("DELETE FROM schedule")
        db.commit()
        await msg.answer("🗑 Jadval tozalandi")

# ===== Polling =====
async def main():
    await dp.start_polling(bot)

asyncio.run(main())
```

---

## 📌 2️⃣ `requirements.txt` faylini yarat

Nomi: **requirements.txt**

Ichiga yoz:

```
aiogram==3.4.1
aiohttp
```

---

## 🚀 3️⃣ Fayllarni GitHub’ga qo‘yish — mobil browser bilan (eng oson)

### A) Repo och
1. **https://github.com/ahatjonov/dars-jadvali-bot**
2. **Add file → Create new file**

---

### B) `bot.py` faylini qo‘sh
1. Fayl nomi: `bot.py`
2. Yuqoridagi kodni nusxa–ko‘chir → joylashtir
3. **Commit changes** bosing

---

### C) `requirements.txt` qo‘sh
1. Qayta **Add file → Create new file**
2. Nom: `requirements.txt`
3. Yuqoridagi `requirements.txt` matnini joylashtir
4. **Commit changes**

---

## 🎉 Tayyor!  
Endi repo ichida:
✔ bot.py  
✔ requirements.txt  

bor bo‘ladi.

---

## 🟢 Keyingi qadam: Deploy qilish

Men endi senga **Deta Space’da 1‑klik deploy** bo‘yicha to‘liq ko‘rsatma beraman.  

Xohlaysanmi, o‘sha qadamlarni ham boshlaymizmi? 👇
