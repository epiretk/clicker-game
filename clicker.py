import tkinter as tk
import random

bonus_active = False
bonus_multiplier = 1.0
x = 1
base_clzr = 1    
multiplier = 1.0  
autoclick_level = 0     
autoclick_active = False  
autoclick_speed = 1000    
autoclick_price = 20  
ltx=''
diamond = 0


# начисление кликов
def click():
    global x, base_clzr, multiplier
    x += base_clzr * multiplier
    btn1.config(text=f'{int(x)}\n кликов')
    btn1.place(x=145,y=250)
    label1.config(text=f'+{base_clzr * multiplier:.1f} за клик')
    update_ui()

# покупка + кликов
def klbuy1():
    global x, base_clzr
    if x >= 20:
        x -= 20
        base_clzr += 1
        update_ui()
        btn2.config(text='+1 к клику \n -50 кликов', command=klbuy2)
    else:
        print('не хватает кликов')

def klbuy2():
    global x, base_clzr
    if x >= 50:
        x -= 50
        base_clzr += 1
        update_ui()
        btn2.config(text='+1 к клику \n -100 кликов', command=klbuy3)
    else:
        print('не хватает кликов')

def klbuy3():
    global x, base_clzr
    if x >= 100:
        x -= 100
        base_clzr += 1
        update_ui()
        btn2.config(text='+1 к клику \n -200 кликов', command=klbuy4)
    else:
        print('не хватает кликов')

def klbuy4():
    global x, base_clzr
    if x >= 200:
        x -= 200
        base_clzr += 1
        update_ui()
        btn2.config(text='+1 к клику \n -500 кликов', command=klbuy5)
    else:
        print('не хватает кликов')

def klbuy5():
    global x, base_clzr
    if x >= 500:
        x -= 500
        base_clzr += 1
        update_ui()
        btn2.config(text='+1 к клику \n -1000 кликов', command=klbuy6)
    else:
        print('не хватает кликов')

def klbuy6():
    global x, base_clzr
    if x >= 1000:
        x -= 1000
        base_clzr += 1
        update_ui()
        btn2.config(text='+1 к клику \n -2500 кликов', command=klbuy7)
    else:
        print('не хватает кликов')

def klbuy7():
    global x, base_clzr
    if x >= 2500:
        x -= 2500
        base_clzr += 1
        update_ui()
        btn2.config(text='+1 к клику \n -4000 кликов', command=klbuy8)
    else:
        print('не хватает кликов')

def klbuy8():
    global x, base_clzr
    if x >= 4000:
        x -= 4000
        base_clzr += 1
        update_ui()
        btn2.config(text='+1 к клику \n -7500 кликов', command=klbuy9)
    else:
        print('не хватает кликов')

def klbuy9():
    global x, base_clzr
    if x >= 7500:
        x -= 7500
        base_clzr += 1
        update_ui()
        btn2.config(text='+1 к клику \n -10000 кликов', command=klbuy10)
    else:
        print('не хватает кликов')

def klbuy10():
    global x, base_clzr
    if x >= 10000:
        x -= 1000
        base_clzr += 1
        update_ui()
        btn2.config(text='максимум', command='')
    else:
        print('не хватает кликов')


# умножение клика
def mncl():
    global x, multiplier
    if x >= 100:
        x -= 100
        multiplier *= 1.1
        update_ui()
        btn3.config(
            text=f'умножение на 1.1 (текущий x{multiplier:.2f}) \n -200 кликов',command=mncl2)
    else:
        print('не хватает кликов')

def mncl2():
    global x, multiplier
    if x >= 200:
        x -= 200
        multiplier *= 1.1
        update_ui()
        btn3.config(
            text=f'умножение на 1.1 (текущий x{multiplier:.2f}) \n -500 кликов',command=mncl3)
    else:
        print('не хватает кликов')

def mncl3():
    global x, multiplier
    if x >= 500:
        x -= 500
        multiplier *= 1.1
        update_ui()
        btn3.config(
            text=f'умножение на 1.1 (текущий x{multiplier:.2f}) \n -1000 кликов',command=mncl4)
    else:
        print('не хватает кликов')

def mncl4():
    global x, multiplier
    if x >= 1000:
        x -= 1000
        multiplier *= 1.1
        update_ui()
        btn3.config(
            text=f'умножение на 1.1 (текущий x{multiplier:.2f}) \n -2500 кликов',command=mncl5)
    else:
        print('не хватает кликов')

def mncl5():
    global x, multiplier
    if x >= 2500:
        x -= 2500
        multiplier *= 1.1
        update_ui()
        btn3.config(
            text=f'умножение на 1.1 (текущий x{multiplier:.2f}) \n -5000 кликов',command=mncl6)
    else:
        print('не хватает кликов')

def mncl6():
    global x, multiplier
    if x >= 5000:
        x -= 5000
        multiplier *= 1.1
        update_ui()
        btn3.config(
            text=f'умножение на 1.1 (текущий x{multiplier:.2f}) \n -7000 кликов',command=mncl7)
    else:
        print('не хватает кликов')

def mncl7():
    global x, multiplier
    if x >= 7000:
        x -= 7000
        multiplier *= 1.1
        update_ui()
        btn3.config(
            text=f'умножение на 1.1 (текущий x{multiplier:.2f}) \n -10000 кликов',command=mncl8)
    else:
        print('не хватает кликов')

def mncl8():
    global x, multiplier
    if x >= 10000:
        x -= 10000
        multiplier *= 1.1
        update_ui()
        btn3.config(
            text=f'умножение на 1.1 (текущий x{multiplier:.2f}) \n -12000 кликов',command=mncl9)
    else:
        print('не хватает кликов')

def mncl9():
    global x, multiplier
    if x >= 12000:
        x -= 12000
        multiplier *= 1.1
        update_ui()
        btn3.config(
            text=f'умножение на 1.1 (текущий x{multiplier:.2f}) \n -20000 кликов',command=mncl10)
    else:
        print('не хватает кликов')

def mncl10():
    global x, multiplier
    if x >= 20000:
        x -= 20000
        multiplier *= 1.1
        update_ui()
        btn3.config(
            text=f'максимальный уровень',command='')
    else:
        print('не хватает кликов')  

# автоклик
def autoclick():
    global x, autoclick_active
    if autoclick_active:
        x += autoclick_level * multiplier  
        update_ui()
    window.after(autoclick_speed, autoclick)

def buy_autoclick():
    global x, autoclick_level, autoclick_active, autoclick_price, autoclick_speed
    if x >= autoclick_price:
        x -= autoclick_price
        autoclick_level += 1
        autoclick_active = True
        autoclick_price = int(autoclick_price * 2.5)  
        if autoclick_speed > 300:
            autoclick_speed -= 100  
        btn_auto.config(text=f'Автоклик {autoclick_level} ур. \n -{autoclick_price} кликов')
        update_ui()
    else:
        print('не хватает кликов')


# обновление интерфейса
def update_ui():
    btn1.config(text=f'{int(x)}\n кликов')
    label1.config(text=f'+{base_clzr * multiplier:.1f} за клик')
    label2.config(text=f'{autoclick_level} клик в секунду')
    label3.config(text=f'{int(x)}\n кликов')
    label.config(text=f'{ltx}')
                 
# переходы между экранами
def to_game():
    frame_shop.pack_forget()
    frame_game.pack(fill="both", expand=True)

def to_shop():
    frame_game.pack_forget()
    frame_shop.pack(fill="both", expand=True)


# ивенты
def random_event():
    global x, base_clzr, multiplier, autoclick_level, bonus_active, bonus_multiplier, ltx
    global multiplier_backup, base_clzr_backup, autoclick_level_backup

    event = random.choice([
        "bonus", "double", "nothing", "doubleauto",  
        "golden_click", "magnet", "lucky_chance", 
        "super_click", "exchange", "combo_bonus",
        "golden_minute", "peak_click", "magic_click"
    ])

    # ---------------- Золотой клик ×5 ----------------
    if event == "golden_click":
        ltx = "Золотой клик! Следующий клик ×5!"
        multiplier_backup = multiplier
        multiplier *= 5
        def end_gold():
            global multiplier, ltx
            multiplier = multiplier_backup
            ltx = "Бонус золотого клика закончился"
            update_ui()
        window.after(10000, end_gold)

    # ---------------- Магнит ----------------
    elif event == "magnet":
        ltx = "Магнит кликов! Каждые 5 секунд +5 % кликов 20 секунд"
        def magnet_bonus(t=0):
            global x, ltx
            if t < 4:  
                x += x*0.05
                update_ui()
                window.after(5000, lambda: magnet_bonus(t+1))
            else:
                ltx = "Бонус магнита закончился"
                update_ui()
        magnet_bonus()

    # ---------------- Счастливая случайность ----------------
    elif event == "lucky_chance":
        gain = random.choice([0, x])
        x += gain
        ltx = f"Счастливая случайность! +{gain} кликов"

    # ---------------- Супер клик ----------------
    elif event == "super_click":
        ltx = "Супер клик! Следующий клик +10% кликов"
        base_clzr_backup = base_clzr
        base_clzr += x*0.1
        def end_super():
            global base_clzr, ltx
            base_clzr = base_clzr_backup
            ltx = "Бонус супер клика закончился"
            update_ui()
        window.after(10000, end_super)

    # ---------------- Обмен кликов ----------------
    elif event == "exchange":
        if x >= x*0.05:
            x -= x*0.05
            multiplier_backup = multiplier
            multiplier *= 2
            ltx = "Обмен кликов: потерял 5% кликов,\n мультипликатор ×2 на 10 секунд"
            def end_exchange():
                global multiplier, ltx
                multiplier = multiplier_backup
                ltx = "Бонус обмена закончился"
                update_ui()
            window.after(10000, end_exchange)
        else:
            ltx = "Обмен кликов не удался, мало кликов"

    # ---------------- Комбо-бонус ----------------
    elif event == "combo_bonus":
        ltx = "Клик-бонус комбо! Каждые 10 кликов 1% кликов 30 секунд"
        combo_count = 0
        def combo_tick():
            nonlocal combo_count
            global x, ltx
            combo_count += 1
            if combo_count <= 30:
                if combo_count % 10 == 0:
                    x += x*0.01
                    update_ui()
                window.after(1000, combo_tick)
            else:
                ltx = "Бонус комбо закончился"
                update_ui()
        combo_tick()

    # ---------------- Золотая минута ----------------
    elif event == "golden_minute":
        ltx = "Золотая минута! Каждая секунда +100 кликов 60 секунд"
        seconds = 0
        def gold_minute():
            nonlocal seconds
            global x, ltx
            if seconds < 60:
                x += 200
                seconds += 1
                update_ui()
                window.after(1000, gold_minute)
            else:
                ltx = "Золотая минута закончилась"
                update_ui()
        gold_minute()

    # ---------------- Пик бонуса ×50 ----------------
    elif event == "peak_click":
        ltx = "Пик бонуса! Следующий клик ×50"
        multiplier_backup = multiplier
        multiplier *= 50
        window.after(1000, lambda: restore_multiplier(multiplier_backup))

    # ---------------- Магия клика ×5 ----------------
    elif event == "magic_click":
        ltx = "Магия клика! 5 секунд клики ×5"
        multiplier_backup = multiplier
        multiplier *= 5
        window.after(5000, lambda: restore_multiplier(multiplier_backup))

    # ---------------- Бонус кликов ----------------
    elif event == "bonus":
        x10 = x * 0.25
        x += x10
        ltx = "Бонус кликов! " + str(int(x10))

    # ---------------- Временный мультипликатор ×2 ----------------
    elif event == "double" and not bonus_active:
        bonus_active = True
        bonus_multiplier = 2.0
        multiplier_backup = multiplier
        multiplier *= bonus_multiplier
        ltx = "Временный бонус! Умножение x2 на 25 секунд!"
        window.after(25000, end_bonus)

    # ---------------- Автоклик ×2 ----------------
    elif event == "doubleauto" and not bonus_active:
        if autoclick_level > 0:
            bonus_active = True
            bonus_multiplier = 2.0
            autoclick_level_backup = autoclick_level
            autoclick_level *= bonus_multiplier
            ltx = "Бонус! Автоклик x2 на 100 секунд!"
            window.after(100000, end_bonus)
        else:
            ltx = "Нет автоклика, бонус не сработал"

    # ---------------- Ничего не произошло ----------------
    elif event == "nothing":
        ltx = "Ничего не произошло"

    update_ui()
    schedule_next_event()


def end_bonus():
    global multiplier, autoclick_level, bonus_active, bonus_multiplier, ltx
    
    if 'autoclick_level_backup' in globals():
        autoclick_level = autoclick_level_backup
        del globals()['autoclick_level_backup']

    multiplier /= bonus_multiplier
    bonus_active = False
    bonus_multiplier = 1.0
    ltx = "Бонус закончился"
    update_ui()


def restore_multiplier(value):
    global multiplier, ltx
    multiplier = value
    ltx = "Бонус закончился"
    update_ui()

def schedule_next_event():
    delay = random.randint(1000, 300000) 
    window.after(delay, random_event)
    print(f"Следующий ивент через {delay/1000:.1f} секунд")


#  UI 
window = tk.Tk()
window.title('Clicker Game  v0.612')
window.geometry('500x700')
window.resizable(False, False)
window.after(1000, autoclick)

# меню игры
frame_game = tk.Frame(window)
frame_game.pack(fill="both", expand=True)

btn1 = tk.Button(frame_game, text='нажми на меня', font=('Arial', 50), command=click)
btn1.place(x=55, y=250)

label1 = tk.Label(frame_game, text=f'+{base_clzr * multiplier:.1f} за клик', font=('Arial', 20))
label1.place(x=190, y=550)

label2 = tk.Label(frame_game, text=f'{autoclick_level} клик в секунду', font=('Arial', 20))
label2.place(x=190, y=580)

btn_to_shop = tk.Button(frame_game, text='Магазин', font=('Arial', 20), command=to_shop, width=10, height=2)
btn_to_shop.place(x=180, y=620)

label = tk.Label(frame_game, text='Жди события...', font=('Arial', 20))
label.place(x=0,y=0)
# экран магазина 
frame_shop = tk.Frame(window)

btn2 = tk.Button(frame_shop, text='+1 к клику \n -20 кликов', font=('Arial', 30), command=klbuy1)
btn2.place(x=100, y=200)

btn3 = tk.Button(frame_shop, text='умножение на 1.1 к клику \n -100 кликов', font=('Arial', 30), command=mncl)
btn3.place(x=100, y=400)

btn_auto = tk.Button(frame_shop, text=f'Автоклик {autoclick_level} ур. \n -{autoclick_price} кликов', font=('Arial', 30), command=buy_autoclick)
btn_auto.place(x=100, y=300)

btn_to_game = tk.Button(frame_shop, text='Назад', font=('Arial', 20), command=to_game, width=10, height=2)
btn_to_game.place(x=180, y=620)

label3 = tk.Label(frame_shop, text=f'{int(x)}\n кликов', font=('Arial', 30))
label3.place(x=200, y=540)

schedule_next_event()

window.mainloop()

