import tkinter as tk
import random
from PIL import Image, ImageTk ,ImageFilter  
from tkinter import Canvas, ttk, Button
import pygame
import time
from pathlib import Path

pygame.mixer.init()

current_dir = Path(__file__).parent

pygame.mixer.music.load(str(current_dir / "sound" / "lobby_enter_game.mp3"))
pygame.mixer.music.play()

root = tk.Tk()
root.title("Cazik")
root.attributes('-fullscreen', True)
root.resizable(False,False)

canvas = Canvas(highlightthickness=0,width=root.winfo_screenwidth(), height=root.winfo_screenheight())
canvas.place(x=0, y=0)

style = ttk.Style()
style.configure("Transparent.TLabel", background="#2d2d2d", foreground="white")

bg_image = Image.open("C:/py/cazik/slots/background.webp")
bg_image = bg_image.resize((root.winfo_screenwidth(), root.winfo_screenheight()))
blur = bg_image.filter(ImageFilter.GaussianBlur(5))
bg_photo = ImageTk.PhotoImage(blur)
canvas.create_image(0, 0, anchor="nw", image=bg_photo)

bg_image1 = Image.open("C:/py/cazik/slots/background2.jpg")
bg_image1 = bg_image1.resize((1000,600)) 
bg_photo1 = ImageTk.PhotoImage(bg_image1)
canvas.create_image(500, 50, anchor="nw", image=bg_photo1)

symbols = ["cherry.png", "lemon.png", "watermelon.png", "diamond.png", "seven.png"]
images = [ImageTk.PhotoImage(Image.open(f'cazik/slots/{symbol}').resize((100, 100))) for symbol in symbols]

slots = [tk.Label(canvas, image=random.choice(images),bg="#01002a") for _ in range(15)]

start_x = 600 
start_y = 100  
spacing_x = 150  
spacing_y = 150 

x = start_x
y = start_y  

for i in range(5):
    canvas.create_rectangle(x-15, y-20, x+spacing_x-30, (y-25)*3+spacing_y*2, fill="#01002a", outline="#8c5a11",width=3)
    x += spacing_x

slots = []
rectangles = []

for i in range(15):
    x = start_x + (i % 5) * spacing_x
    y = start_y + (i // 5) * spacing_y

    rect = canvas.create_rectangle(x - 5, y - 5, x + 105, y + 105,  width=0)
    rectangles.append(rect) 

    slot = canvas.create_image(x, y, image=random.choice(images), anchor="nw")
    slots.append(slot) 

balance = 10000
win = 0
bet = 40

spin_count = 1
speed = 150

spin_bool = True
bet_bool = True
spin_count_bool = True

matrix = ""

def close(self):
    root.destroy()

def spin_count_funck(self):
    global spin_count_bool
    if spin_count_bool == True:
        spin_count_bool = False
        def spin_ch(choosen_spin):
            global spin_count,spin_count_bool
            new_window.destroy()
            spin_count = choosen_spin
            spin_count_bool = True
            
          
            
        count = [1,5,10,25,100]
        
        new_window = tk.Toplevel(root)
        new_window.title("Choose repeat")
        new_window.geometry("430x80+1100+100")
        new_window.resizable(False, False)
        new_window.overrideredirect(True)
        
        can = Canvas(new_window, highlightthickness=0, width=430, height=80)
        can.place(x=0, y=0)
    
        bg = Image.open("C:/py/cazik/slots/background1.jpg")
        bg = bg.resize((430, 80)) 
        bg_p = ImageTk.PhotoImage(bg)
        
        new_window.bg_p = bg_p
        can.create_image(0, 0, anchor="nw", image=new_window.bg_p)
        
        w = 20
        
        for i in range(5):
            b = count[i]
            tk.Button(
                    can,
                    width=3,
                    height=1,
                    text=f'{b}', 
                    font=("Helvetica", 10, "bold"),
                    fg="white",
                    bg="#2e2d2d",
                    relief="flat",
                    bd=0,
                    activeforeground="white", 
                    activebackground="#65992e",
                    padx=20,
                    pady=10,
                    command=lambda choosen=b: spin_ch(choosen)).place(x=w, y=20)
            w += 80

def choose_bet(self):
    global bet_bool
    if bet_bool == True:
        bet_bool = False
        def bet_ch(choosen_bet):
            global bet, bet_bool
            new_window.destroy()
            bet = choosen_bet
            canvas.itemconfig(bet_text, text=f'BET - {bet}֏')
            bet_bool = True
            
          
            
        bet = [20,30,40,50,60,
               80,100,200,250,
               300,400,500,600,
               800,1000,1200,1500,
               2000,2500,3000,4000,
               5000,6000,8000,10000]
        
        new_window = tk.Toplevel(root)
        new_window.title("Choose bet")
        new_window.geometry("430x320+400+200")
        new_window.resizable(False, False)
        new_window.overrideredirect(True)
        
        can = Canvas(new_window, highlightthickness=0, width=430, height=320)
        can.place(x=0, y=0)
    
        bg = Image.open("C:/py/cazik/slots/background1.jpg")
        bg = bg.resize((430, 320)) 
        bg_p = ImageTk.PhotoImage(bg)
        
        new_window.bg_p = bg_p
        can.create_image(0, 0, anchor="nw", image=new_window.bg_p)
        
        
        w = 20
        h = 20
        id = 0
        
        for i in range(5):
            for j in range(5):
                b = bet[id]
                tk.Button(
                    can,
                    width=3,
                    height=1,
                    text=f'{b}\nBET', 
                    font=("Helvetica", 10, "bold"),
                    fg="white",
                    bg="#2e2d2d",
                    relief="flat",
                    bd=0,
                    activeforeground="white", 
                    activebackground="#65992e",
                    padx=20,
                    pady=10,
                    command=lambda choosen=b: bet_ch(choosen)).place(x=w, y=h)
                w += 80
                id += 1
            h += 60
            w = 20

def speed_funcktion(self):
    pygame.mixer.music.load(str(current_dir / "sound" / "press.mp3"))
    pygame.mixer.music.play()
    global speed,speed_but
    if speed == 150:
        new_image_path = "C:/py/cazik/slots/midle.png"
        new_img = Image.open(new_image_path).resize((100, 100))
        new_photo = ImageTk.PhotoImage(new_img)
        canvas.image = new_photo
        speed -= 50
        canvas.itemconfig(speed_but, image=new_photo)
    elif speed == 100:
        new_image_path = "C:/py/cazik/slots/fast.png"
        new_img = Image.open(new_image_path).resize((100, 100))
        new_photo = ImageTk.PhotoImage(new_img)
        canvas.image = new_photo
        speed -= 50
        canvas.itemconfig(speed_but, image=new_photo)
    else:
        new_image_path = "C:/py/cazik/slots/slow.png"
        new_img = Image.open(new_image_path).resize((100, 100))
        new_photo = ImageTk.PhotoImage(new_img)
        canvas.image = new_photo
        speed = 150
        canvas.itemconfig(speed_but, image=new_photo)

def check(matrix):
    def win(x,index):
        global balance, win
        balance += bet * x * index
        win = bet * x * index
        if index == 4:
            pygame.mixer.music.load(str(current_dir / "sound" / "jackpot.mp3"))
            pygame.mixer.music.play()
        return True
        
    def sound_win():
        pygame.mixer.music.load(str(current_dir / "sound" / "win.mp3"))
        pygame.mixer.music.play()
        
    if matrix[0] == matrix[1] == matrix[2] == matrix[3] == matrix[4]:
        for i in range(5):
            canvas.itemconfig(rectangles[i], fill="gold")
        win(15,int(matrix[0])+1)
        sound_win()
    elif matrix[5] == matrix[6] == matrix[7] == matrix[8] == matrix[9]:
        for i in range(5,10):
            canvas.itemconfig(rectangles[i], fill="gold")
        win(15,int(matrix[5])+1)
        sound_win()
    elif matrix[10] == matrix[11] == matrix[12] == matrix[13] == matrix[14]:
        for i in range(10,15):
            canvas.itemconfig(rectangles[i], fill="gold")
        win(15,int(matrix[10])+1)
        sound_win()
    elif matrix[0] == matrix[6] == matrix[2] == matrix[8] == matrix[4]:
        for i in range(0,9,2):
            canvas.itemconfig(rectangles[i], fill="gold")
        win(15,int(matrix[0])+1)
        sound_win()
    elif matrix[1] == matrix[3] == matrix[5] == matrix[7] == matrix[9]:
        for i in range(1,10,2):
            canvas.itemconfig(rectangles[i],fill="gold")
        win(7,int(matrix[1])+1)
        sound_win()
    elif matrix[5] == matrix[7] == matrix[9] == matrix[11] == matrix[13]:
        for i in range(5,14,2):
            canvas.itemconfig(rectangles[i], fill="gold")
        win(7,int(matrix[5])+1)
        sound_win()
    elif matrix[0] == matrix[1] == matrix[7] == matrix[3] == matrix[4]:
        for i in range(5):
            if i == 2:
               canvas.itemconfig(rectangles[7], fill="gold")
            else:
               canvas.itemconfig(rectangles[i], fill="gold")
        win(7,int(matrix[0])+1)
        sound_win()
    elif matrix[5] == matrix[6] == matrix[12] == matrix[8] == matrix[9]:
        for i in range(5,10):
            if i == 7:
               canvas.itemconfig(rectangles[12], fill="gold")
            else:
               canvas.itemconfig(rectangles[i],fill="gold")
        win(7,int(matrix[5])+1)
        sound_win()
    elif matrix[5] == matrix[6] == matrix[2] == matrix[8] == matrix[9]:
        for i in range(5,10):
            if i == 7:
               canvas.itemconfig(rectangles[2], fill="gold")
            else:
               canvas.itemconfig(rectangles[i], fill="gold")
        win(7,int(matrix[5])+1)
        sound_win()
    elif matrix[10] == matrix[11] == matrix[7] == matrix[13] == matrix[14]:
        for i in range(10,15):
            if i == 12:
               canvas.itemconfig(rectangles[7], fill="gold")
            else:
               canvas.itemconfig(rectangles[i], fill="gold")
        win(7,int(matrix[10])+1)
        sound_win()
    elif matrix[0] == matrix[6] == matrix[7] == matrix[8] == matrix[4]:
        for i in range(5,10):
            if i == 5:
               canvas.itemconfig(rectangles[0], fill="gold")
            elif i == 9:
                canvas.itemconfig(rectangles[4], fill="gold")
            else:
               canvas.itemconfig(rectangles[i], fill="gold") 
        win(10,int(matrix[0])+1)
        sound_win()
    elif matrix[5] == matrix[1] == matrix[2] == matrix[3] == matrix[9]:
        for i in range(5):
            if i == 0:
               canvas.itemconfig(rectangles[5], fill="gold")
            elif i == 4:
                canvas.itemconfig(rectangles[9], fill="gold")
            else:
               canvas.itemconfig(rectangles[i], fill="gold")
        win(10,int(matrix[5])+1)
        sound_win()
    elif matrix[5] == matrix[11] == matrix[12] == matrix[13] == matrix[9]:
        for i in range(10,15):
            if i == 10:
               canvas.itemconfig(rectangles[5], fill="gold")
            elif i == 14:
                canvas.itemconfig(rectangles[9], fill="gold")
            else:
               canvas.itemconfig(rectangles[i], fill="gold")
        win(10,int(matrix[5])+1)
        sound_win()
    elif matrix[10] == matrix[6] == matrix[7] == matrix[8] == matrix[14]:
        for i in range(5,10):
            if i == 5:
               canvas.itemconfig(rectangles[10], fill="gold")
            elif i == 9:
                canvas.itemconfig(rectangles[14], fill="gold")
            else:
               canvas.itemconfig(rectangles[i],fill="gold")
        win(10,int(matrix[10])+1)
        sound_win()
    else:
        return False
    
def spin(self):
    global matrix, balance, price, spin_bool
    if spin_bool == True:
        pygame.mixer.music.load("C:/py/cazik/sound/start.mp3")
        pygame.mixer.music.play()
        if balance < bet:
            return False
        
        spin_bool = False
    
        for _ in range(spin_count):
            if balance < bet:
                spin_bool = True
                return False
            i = 0
            def animate_images():
                global i
                
                final_positions = [
                    (start_x + (index % 5) * spacing_x, start_y + (index // 5) * spacing_y)for index in range(15)
                ]
    
                for index, slot in enumerate(slots):
                    canvas.itemconfig(rectangles[index], fill="")
                    x, y = canvas.coords(slot)
                    if y + 15 < spacing_y * 3: 
                        canvas.move(slot, 0, 15)
                    else:
                        canvas.coords(slot, final_positions[index][0], 50)
            
                if i < speed:
                    root.after(1, animate_images)
                    i += 1
                else:
                    i = 0
                    for index, slot in enumerate(slots):
                        canvas.coords(slot, *final_positions[index])
            
                    for slot in slots:
                        chosen_image = random.choice(images)
                        canvas.itemconfig(slot, image=chosen_image)
            
                    pygame.mixer.music.load("C:/py/cazik/sound/rot.mp3")
                    pygame.mixer.music.play()
                    return True
                            
            animate_images()
        
            for slot in slots:
                chosen_image = random.choice(images)
                canvas.itemconfig(slot, image=chosen_image)
                matrix += f'{images.index(chosen_image)}'
                root.update()
        
            result = check(matrix)      
            if result == False:
                balance -= bet
            else:
                canvas.itemconfig(last_win, text=f'{win}֏')
                time.sleep(0.5)
            time.sleep(0.1)
            canvas.itemconfig(price, text=f'{balance}֏')
            matrix = ""
            
        spin_bool = True
    else:
        return False

bet_image_path = "C:/py/cazik/slots/bet.png"
bet_img = Image.open(bet_image_path).resize((70, 70))
bet_photo = ImageTk.PhotoImage(bet_img)
bet_but = canvas.create_image(750, 550, anchor="nw", image=bet_photo)
canvas.tag_bind(bet_but, "<Button-1>", choose_bet)

canvas.create_text(635, 550, text="Balance:", fill="gold", font=("'Courier New', Courier, monospace", 18))
price = canvas.create_text(650, 600, text=f'{balance}֏', fill="gold", font=("'Courier New', Courier, monospace", 38))

canvas.create_text(1250, 550, text="Last win:", fill="gold", font=("'Courier New', Courier, monospace", 18))
last_win = canvas.create_text(1250, 600, text=f'{win}֏', fill="gold", font=("'Courier New', Courier, monospace", 38))

bet_text = canvas.create_text(1400, 150, text=f'BET - {bet}֏', fill="gold", font=("'Courier New', Courier, monospace", 18))

repeat_image_path = "C:/py/cazik/slots/repeat.png"
repeat_img = Image.open(repeat_image_path).resize((70, 70))
repeat_photo = ImageTk.PhotoImage(repeat_img)
repeat_but = canvas.create_image(1370, 170, anchor="nw", image=repeat_photo)
canvas.tag_bind(repeat_but, "<Button-1>", spin_count_funck)

spin_image_path = "C:/py/cazik/slots/spin.png"
spin_img = Image.open(spin_image_path).resize((150, 150))
spin_photo = ImageTk.PhotoImage(spin_img)
spin_but = canvas.create_image(1335, 250, anchor="nw", image=spin_photo)
canvas.tag_bind(spin_but, "<Button-1>", spin)

speed_image_path = "C:/py/cazik/slots/slow.png"
speed_img = Image.open(speed_image_path).resize((100, 100))
speed_photo = ImageTk.PhotoImage(speed_img)
speed_but = canvas.create_image(1360, 390, anchor="nw", image=speed_photo)
canvas.tag_bind(speed_but, "<Button-1>", speed_funcktion)

exit_image_path = "C:/py/cazik/slots/exit.png"
exit_img = Image.open(exit_image_path).resize((30, 30))
exit_photo = ImageTk.PhotoImage(exit_img)
exit_but = canvas.create_image(1460, 60, anchor="nw", image=exit_photo)
canvas.tag_bind(exit_but, "<Button-1>", close)


root.mainloop()
