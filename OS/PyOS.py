import tkinter as tk
from PIL import Image, ImageTk
import ctypes
import os
import time
import threading
import winsound
from playsound import playsound
import sys
import tkinter.font as tkFont
import json

config_file = "config.json"

with open(config_file, "r") as file:
    data = json.load(file)

def load_config():
    try:
        with open(config_file, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"backround": "default"}  

config = load_config()

def set_color(color):
    okno.config(bg=color)
    config["backround"] = color
   


#test branch
#snad to pujde


okno = tk.Tk()
okno.geometry("1280x720")
okno.title("PyOS")
okno.resizable(False,False)
okno.iconbitmap(r"pp.ico")
okno.config(bg=config["backround"])


def fix_tkinter_fonts():
    
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(2)
    except Exception:
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except Exception:
            pass
    okno.tk.call('tk', 'scaling', 1.0)


    default_font = tkFont.nametofont("TkDefaultFont")
    default_font.configure(family="Segoe UI", size=12)

    text_font = tkFont.nametofont("TkTextFont")
    text_font.configure(family="Segoe UI", size=12)

    fixed_font = tkFont.nametofont("TkFixedFont")
    fixed_font.configure(family="Consolas", size=12)

#windows XP start sound \ remove # for use
#winsound.PlaySound("zvuky/start.wav",  winsound.SND_ASYNC | winsound.SND_FILENAME)

uzivatel = os.getlogin()
#uzivatel = "testusername"





class Open_okno(tk.Frame):
    def __init__(self, master, typ, width=500, height=500, x=300, y=200, title="okno", bg="white", bez_butt = False,  **kwargs ,  ):
                super().__init__(master,   width=width, height=height, background=bg,  highlightbackground="black", highlightthickness=1, **kwargs , )
                self.place(x=x, y=y)
                self.x = x
                self.y = y
                self.typ = typ
                
                
                    

                self.maximalizace = False
                
                
                
                self.title_bar = tk.Frame(self, bg="#1C396A")
                self.title_bar.pack(fill='x')
                

                zahlavi_label = tk.Label(self.title_bar,text=title, bg="#1C396A", fg="white")
                zahlavi_label.pack(side="left", padx=5)

                zavreni_obrazek = Image.open("icons/destroy_logo.png").resize((18,18))
                self.zavreni_icon = ImageTk.PhotoImage(zavreni_obrazek)
                zavreni = tk.Button(self.title_bar, image=self.zavreni_icon, command=self.destroy, bd=0, highlightthickness=0, activebackground="#1C396A" )
                zavreni.pack(side="right", padx=(0, 4))

                maximalizovat_obrazek = Image.open("icons/maxi_logo.png").resize((18,18))
                self.maximalizovat_icon = ImageTk.PhotoImage(maximalizovat_obrazek)
                self.maximalizovat = tk.Button(self.title_bar, image=self.maximalizovat_icon,bd=0, highlightthickness=0, activebackground="#1C396A", command=self.maximalizovani )
                self.maximalizovat.pack(side="right", padx=(0, 4))

                maximalizovat2_obrazek = Image.open("icons/maxi2_logo.png").resize((18,18))
                self.maximalizovat2_icon = ImageTk.PhotoImage(maximalizovat2_obrazek)
                
                 
                    
                minimalized_obrazek = Image.open("icons/minimalized_logo.png").resize((18,18))
                self.minimalized_icon = ImageTk.PhotoImage(minimalized_obrazek)
                minimalized = tk.Button(self.title_bar, image=self.minimalized_icon, command=self.mini, bd=0, highlightthickness=0, activebackground="#1C396A" )
                minimalized.pack(side="right", padx=(0, 4))

                if bez_butt:
                    self.maximalizovat.pack_forget()
                    minimalized.pack_forget()
            


                self._offset_x = 0
                self._offset_y = 0
                def start_move(e):
                    self._offset_x = e.x
                    self._offset_y = e.y
                    self.lift()
                def do_move(e):
                    x = self.winfo_x() + (e.x - self._offset_x)
                    y = self.winfo_y() + (e.y - self._offset_y)
                    self.place(x=x, y=y)
                self.title_bar.bind("<Button-1>", start_move)
                self.title_bar.bind("<B1-Motion>", do_move)

    #def roztahuj(self, target_width, target_height):
            #width = self.winfo_width()
            #height = self.winfo_height()
            #if width < 1280:
                #width += 100
            #if height < 683:
                #height += 100
            #self.place_configure(width=width, height=height)
            #self.place_configure(x=0, y=0, width=width, height=height)
    
            #if width < 1280 or height < 683:
                #self.after(30, lambda: self.roztahuj(target_width, target_height))
                #print("roztahuji")

    def maximalizovani(self):
        if not self.maximalizace:
        
            self.place_configure(x=0, y=0, width=1280, height=683)
            self.maximalizace = True
            self.maximalizovat.config(image=self.maximalizovat2_icon)
        else:
            self.maximalizace = False                                
            if self.typ == "nastaveni":
                 self.place_configure(x=self.x, y=self.y, width=700, height=400)
            elif self.typ == "cmd":
                 self.place_configure(x=self.x, y=self.y, width=800, height=500)
            elif self.typ == "pruzkumnik":
                 self.place_configure(x=self.x, y=self.y, width=200, height=150)
            elif self.typ == "manager":
                 self.place_configure(x=self.x, y=self.y, width=700, height=400)
            elif self.typ == "notepad":
                 self.place_configure(x=self.x, y=self.y, width=800, height=400)
            elif self.typ == "calc":
                 self.place_configure(x=self.x, y=self.y, width=250, height=300)     
            self.maximalizovat.config(image=self.maximalizovat_icon)

    #def change_color(self, barva):
        #self.title_bar.config(bg=barva)


             
            
    def mini(self):
        self.place_forget()

      
open_window = {}

def change_titlebar_color(color):
     for win in open_window.values():
        win.title_bar.config(bg=color)
        for child in win.title_bar.winfo_children():
            child.config(bg=color)


win_app = None

                
def custom_appearance():
        global  win_app
        
        if win_app is None or not win_app.winfo_exists():
            

            win_app = Open_okno(okno, title="Appearance", bg="#202020", typ="", bez_butt=True )
            win_app.place(x=300, y=100, width=300, height=400)
            open_window["custom_app"] = win_app
            
        else:
            pass

        Backround = tk.Label(win_app, text="Backround", bd=0, font=("Arial", 24), fg="white", bg="#202020",)
        Backround.place(x=40, y=60)
        

        global backround_button
        backround_button = tk.Button(win_app, command=backround_settings,  )
        backround_button.place(x=200, y=55, height=50, width=50, )

        header = tk.Label(win_app, text="Header", bd=0, font=("Arial", 24), fg="white", bg="#202020" )
        header.place(x=40, y=120)

        global header_button
        header_button = tk.Button(win_app, command=header_settings)
        header_button.place(x=200, y=115, height=50, width=50)
            
        
#current_bg_color = okno["bg"]




win_header = None

def header_settings():
    global win_header
    
    if win_header is None or not win_header.winfo_exists():

        win_header = Open_okno(okno, title="Header settings", bg="#202020", typ="", bez_butt=True)
        win_header.place(x=690, y=180, width=300, height=320)
        open_window["header_sett"] = win_header
    else:
        pass
    white_button = tk.Button(win_header, bg="white")
    white_button.place(x=20, y=40, width=50, height=50)

    light_gray_button = tk.Button(win_header, bg="lightgray") 
    light_gray_button.place(x=90, y=40, width=50, height=50)

    gray_button = tk.Button(win_header, bg="gray", command=lambda:change_titlebar_color("gray"))
    gray_button.place(x=160, y=40, width=50, height=50)

    black_button = tk.Button(win_header, bg="black") 
    black_button.place(x=230, y=40, width=50, height=50)

    red_button = tk.Button(win_header, bg="red") 
    red_button.place(x=20, y=110, width=50, height=50)

    orange_button = tk.Button(win_header, bg="orange")
    orange_button.place(x=90, y=110, width=50, height=50 )

    yellow_button = tk.Button(win_header, bg="yellow") 
    yellow_button.place(x=160, y=110, width=50, height=50)

    green_button = tk.Button(win_header, bg="green") 
    green_button.place(x=230, y=110, width=50, height=50)

    lime_button = tk.Button(win_header, bg="lime")
    lime_button.place(x=20, y=180, width=50, height=50)

    cyan_button = tk.Button(win_header, bg="cyan") 
    cyan_button.place(x=90, y=180, width=50, height=50)

    blue_button = tk.Button(win_header, bg="blue") 
    blue_button.place(x=160, y=180, width=50, height=50)

    dark_blue_button = tk.Button(win_header, bg="darkblue")
    dark_blue_button.place(x=230, y=180, width=50, height=50) 

    purple_button = tk.Button(win_header, bg="purple")
    purple_button.place(x=20, y=250, width=50, height=50)

    magenta_button = tk.Button(win_header, bg="magenta")
    magenta_button.place(x=90, y=250, width=50, height=50)

    pink_button = tk.Button(win_header, bg="pink")
    pink_button.place(x=160, y=250, width=50, height=50)

    brown_button = tk.Button(win_header, bg="brown")
    brown_button.place(x=230, y=250, width=50, height=50)    

win_backround = None

def backround_settings():
    global win_backround

    if win_backround is None or not win_backround.winfo_exists():

        win_backround = Open_okno(okno, title="Backround settings", bg="#202020", typ="", bez_butt=True,  )
        win_backround.place(x=650, y=130, width=300, height=320)
        open_window["b_sett"] = win_backround
    else:
        pass

    white_button = tk.Button(win_backround, command=lambda:[okno.config(bg="white"), backround_button.config(bg="white"), data.update({"backround": "white"}),  open(config_file, "w").write(json.dumps(data, indent=4))], bg="white")
    white_button.place(x=20, y=40, width=50, height=50)

    light_gray_button = tk.Button(win_backround, command=lambda: [okno.config(bg="lightgray"),backround_button.config(bg="lightgray"), data.update({"backround": "lightgray"}),  open(config_file, "w").write(json.dumps(data, indent=4))] , bg="lightgray")
    light_gray_button.place(x=90, y=40, width=50, height=50)

    gray_button = tk.Button(win_backround, command=lambda: [okno.config(bg="gray"), backround_button.config(bg="gray"), data.update({"backround": "gray"}),  open(config_file, "w").write(json.dumps(data, indent=4))], bg="gray")
    gray_button.place(x=160, y=40, width=50, height=50)

    black_button = tk.Button(win_backround, command=lambda: [okno.config(bg="black"),backround_button.config(bg="black"), data.update({"backround": "black"}),  open(config_file, "w").write(json.dumps(data, indent=4))], bg="black")
    black_button.place(x=230, y=40, width=50, height=50)

    red_button = tk.Button(win_backround, command=lambda: [okno.config(bg="red"),backround_button.config(bg="red"), data.update({"backround": "red"}),  open(config_file, "w").write(json.dumps(data, indent=4))], bg="red")
    red_button.place(x=20, y=110, width=50, height=50)

    orange_button = tk.Button(win_backround, command=lambda: [okno.config(bg="orange"),backround_button.config(bg="orange"), data.update({"backround": "orange"}),  open(config_file, "w").write(json.dumps(data, indent=4))], bg="orange")
    orange_button.place(x=90, y=110, width=50, height=50 )

    yellow_button = tk.Button(win_backround, command=lambda: [okno.config(bg="yellow"),backround_button.config(bg="yellow"), data.update({"backround": "yellow"}),  open(config_file, "w").write(json.dumps(data, indent=4))], bg="yellow")
    yellow_button.place(x=160, y=110, width=50, height=50)

    green_button = tk.Button(win_backround, command=lambda: [okno.config(bg="green"),backround_button.config(bg="green"), data.update({"backround": "green"}),  open(config_file, "w").write(json.dumps(data, indent=4))], bg="green")
    green_button.place(x=230, y=110, width=50, height=50)

    lime_button = tk.Button(win_backround, command=lambda: [okno.config(bg="lime"),backround_button.config(bg="lime"), data.update({"backround": "lime"}),  open(config_file, "w").write(json.dumps(data, indent=4))], bg="lime")
    lime_button.place(x=20, y=180, width=50, height=50)

    cyan_button = tk.Button(win_backround, command=lambda: [okno.config(bg="cyan"),backround_button.config(bg="cyan"), data.update({"backround": "cyan"}),  open(config_file, "w").write(json.dumps(data, indent=4))], bg="cyan")
    cyan_button.place(x=90, y=180, width=50, height=50)

    blue_button = tk.Button(win_backround, command=lambda: [okno.config(bg="blue"),backround_button.config(bg="blue"), data.update({"backround": "blue"}),  open(config_file, "w").write(json.dumps(data, indent=4))], bg="blue")
    blue_button.place(x=160, y=180, width=50, height=50)

    dark_blue_button = tk.Button(win_backround, command=lambda: [okno.config(bg="darkblue"),backround_button.config(bg="darkblue"), data.update({"backround": "darkblue"}),  open(config_file, "w").write(json.dumps(data, indent=4))], bg="darkblue")
    dark_blue_button.place(x=230, y=180, width=50, height=50)

    purple_button = tk.Button(win_backround, command=lambda: [okno.config(bg="purple"),backround_button.config(bg="purple"), data.update({"backround": "purple"}),  open(config_file, "w").write(json.dumps(data, indent=4))], bg="purple" )
    purple_button.place(x=20, y=250, width=50, height=50)

    magenta_button = tk.Button(win_backround, command=lambda: [okno.config(bg="magenta"),backround_button.config(bg="magenta"), data.update({"backround": "magenta"}),  open(config_file, "w").write(json.dumps(data, indent=4))], bg="magenta")
    magenta_button.place(x=90, y=250, width=50, height=50)

    pink_button = tk.Button(win_backround, command=lambda: [okno.config(bg="pink"),backround_button.config(bg="pink"), data.update({"backround": "pink"}),  open(config_file, "w").write(json.dumps(data, indent=4))], bg="pink")
    pink_button.place(x=160, y=250, width=50, height=50)

    brown_button = tk.Button(win_backround, command=lambda: [okno.config(bg="brown"),backround_button.config(bg="brown"), data.update({"backround": "brown"}),  open(config_file, "w").write(json.dumps(data, indent=4))], bg="brown")
    brown_button.place(x=230, y=250, width=50, height=50)
      
           

def open_nastaveni():                                                                                   
    win = Open_okno(okno, title="Settings", typ="nastaveni", bg="#202020")
    win.place(x=50, y=50, width=700, height=400)
    title = tk.Label(win, text="Settings", bg= "#202020" , fg="white", font=28)
    #title.place(x=200, y=30)
    title.pack(anchor="center", pady=16)
    open_window["sett"] = win
     
    a = tk.Button(win, width=32, height=4, text="",)
    a.place(x=150, y=150)

    b = tk.Button(win, width=32, height=4 )
    b.place(x=150, y=300)

    c = tk.Button(win, width=32, height=4, text="Appearance", command=custom_appearance,  )
    c.place(x=400, y=150)
    

    d = tk.Button(win, width=32, height=4 )
    d.place(x=400, y=300)

    e = tk.Button(win, width=32, height=4 )
    e.place(x=650, y=150)

    f = tk.Button(win, width=32, height=4 )
    f.place(x=650, y=300)

    g = tk.Button(win, width=32, height=4 )
    g.place(x=900, y=150)

    h = tk.Button(win, width=32, height=4 )
    h.place(x=900, y=300)



cmd_mini = None

def open_cmd():
    global cmd_mini
    
    if cmd_mini and cmd_mini.winfo_exists():
        if not cmd_mini.winfo_ismapped():
             cmd_mini.place(x=50, y=50, width=800, height=500)
        else:
             pass

    else:         

        win = Open_okno(okno, title="Command Prompt", bg="#0c0c0c", typ="cmd")
        win.place(x=50, y=50, width=800, height=500)
        cmd_mini = win
        open_window["cmd"] = win

        
        vystup = tk.Label(win, text="", bg="#0c0c0c", fg="white", font=14, )
        vystup.place(x=10, y=95)

        napis = tk.Label(win, text="PyOS [Version beta 0.01]", bg="#0c0c0c", fg="white", font="14")
        napis.place(x=10, y=25)

        cesta = tk.Label(win,text=fr"C:\Users\{uzivatel}>", bg="#0c0c0c", fg="white", font=14)
        cesta.place(x=10, y=60)

        entry_x = 110 + len(uzivatel) * 10

        vstup = tk.Entry(win, bg="#0c0c0c", fg="white", font=14, insertbackground="white", bd=0)
        vstup.place(x=entry_x, y=64)

        vstup.focus_set()

        barvy = {
        "bgwhite": "#FFFFFF",
        "bgblack": "#000000",
        "bgred": "#FF0000",
        "bggreen": "#008000",
        "bgblue": "#0000FF",
        "bgyellow": "#FFFF00",
        "bgcyan": "#00FFFF",
        "bgmagenta": "#FF00FF",
        "bggray": "#808080",
        "bglightgray": "#D3D3D3",
        "bgorange": "#FFA500",
        "bgbrown": "#A52A2A",
        "bgpink": "#FFC0CB",
        "bgpurple": "#800080",
        "bglime": "#00FF00",
        "bgdefault": "#0D1B2A",
        }

        def spust(_=None):
            prikaz = vstup.get()
            if prikaz == "hi":
                vystup.config(text="hello world")
            elif prikaz == "help":
                vystup.config(
            text=(
            "netuser  -  show current user\n"
            "bg'color'  -  change desktop color\n"
            "bghelp  -  show every desktop color\n"
            "help  -  show this menu\n"
            "pyver  -  show PyOS version\n"
            "shutdown  -  turn off computer\n"
            "hi  -  secret command\n"
            ),
            justify="left",
            anchor="w"
        )

             
            elif prikaz == "shutdown":
             okno.destroy()
            elif prikaz == "pyver":
                win = Open_okno(okno, title="About system", bg="#efefef", typ="", bez_butt=True)
                win.place(x=80, y=80, width=250, height=200)
                open_window["pyver"] = win
                logo_obrazek_sys = Image.open("icons/sys_logo.png").resize((64,64))
                win.logo_sys_icon = ImageTk.PhotoImage(logo_obrazek_sys)
                logo_sys = tk.Label(win, image=win.logo_sys_icon)
                logo_sys.place(x=3, y=25)
                napis_sys = tk.Label(win, text="PyOS", bg="#efefef", font=("Tahoma", 24))
                napis_sys.place(x=90, y=35)
                napis_sys_verze = tk.Label(win, text="beta 0.01", bg="#efefef", font=("Tahoma", 12))
                napis_sys_verze.place(x=90, y=80)
                napis_sys_creator = tk.Label(win, text="© MedikTV 2025", bg="#efefef", font=("Tahoma", 8))
                napis_sys_creator.place(x=10, y=175)
                ok_sys = tk.Button(win, text="OK", command=lambda: win.destroy(), bg="lightgray" )
                ok_sys.place(x=188, y=165, width=50, height=25, )

            elif prikaz == "bghelp":
                vystup.config(text=
                    "bgwhite - white\n"
                    "bgblack - black\n"
                    "bgred - red\n"
                    "bggreen - green\n"
                    "bgblue - blue\n"
                    "bgyellow - yellow\n"
                    "bgcyan - cyan\n"
                    "bgmagenta - magenta\n"
                    "bggray - gray\n"
                    "bglightgray - lightgray\n"
                    "bgorange - orange\n"
                    "bgbrown - brown\n"
                    "bgpink - pink\n"
                    "bgpurple - purple\n"
                    "bglime - lime\n"
                    "bgdefault - default"
                )
            elif prikaz in barvy:
                okno.config(bg=barvy[prikaz])
                vystup.config(text="Done")
            elif prikaz == "netuser":
                vystup.config(text=uzivatel)
            else:
                vystup.config(text="This command does not exist")      

        vstup.bind("<Return>", spust)                     


def open_pruzkumnik():
    win = Open_okno(okno, title="File exlorer", typ="pruzkumnik")
    win.place(x=50, y=50, width=200, height=150)
    casem = tk.Label(win, text="work in progres", bg="white")
    casem.place(x=0, y=30)
    open_window["pruzkumnik"] = win
    

def open_manager():
    win = Open_okno(okno, title="System information", typ="manager")
    win.place(x=50, y=50, width=700, height=400)
    casem = tk.Label(win, text="work in progres", bg="white")
    casem.place(x=0, y=30)
    open_window["manager"] = win

def open_notepad():
    win = Open_okno(okno, title="Notepad", typ="notepad", bg="#F2F0EF" )
    win.place(x=60, y=60, width=800, height=400)

    open_window["notepad"] = win

    

    notepad_text = tk.Text(win, wrap="word", font=14, bg="#F2F0EF")
    notepad_text.pack( fill="both", expand=True)

    scrollbar = tk.Scrollbar(notepad_text)
    scrollbar.pack(side="right", fill="y")
    notepad_text.config(yscrollcommand=scrollbar.set)
    scrollbar.config(command=notepad_text.yview)

def open_calculator():
    win = Open_okno(okno, title="Calculator", typ="calc", bg="#F2F0EF", bez_butt=True )    
    win.place(x=50, y=50, width=300, height=350)
    open_window["calculator"] = win

    def clear():
        vysledek.delete(0, tk.END)

    def add(c):
        vysledek.insert(tk.END, c)

    def calculate():
        try:
            result = str(eval(vysledek.get()))
            vysledek.delete(0, tk.END)
            vysledek.insert(0, result)
        except:
            vysledek.delete(0, tk.END)
            vysledek.insert(0, "Error")    

    vysledek = tk.Entry(win, width=21, font=("Arial", 24))
    vysledek.place(x=10, y=40)

    b_equal = tk.Button(win, text="=", width=18, height=2, command=calculate)
    b_equal.place(x=152, y=300)
    
    b_clear = tk.Button(win, text="C", width=8, height=2, command=clear)
    b_clear.place(x=10, y=100)

    b_del = tk.Button(win, text="/", width=8, height=2, command=lambda:add("/"))
    b_del.place(x=80, y=100)

    b_nasob = tk.Button(win, text="*", width=8, height=2, command=lambda:add("*"))
    b_nasob.place(x=152, y=100) 

    b_plus = tk.Button(win, text="+", command=lambda:add("+") )
    b_plus.place(x=224, y=200, width=64, height=91, )

    b_minus = tk.Button(win, text="-", command=lambda:add("-") )
    b_minus.place(x=224, y=100, width=64, height=91)

    b0 = tk.Button(win, text="0", width=18, height=2, command=lambda:add("0"))
    b0.place(x=10, y=300)

    b1 = tk.Button(win, text="1", width=8, height=2, command=lambda:add("1"))
    b1.place(x=10, y=250)

    b2 = tk.Button(win, text="2", width=8, height=2, command=lambda:add("2"))
    b2.place(x=80, y=250)

    b3 = tk.Button(win, text="3", width=8, height=2, command=lambda:add("3"))
    b3.place(x=152, y=250)

    b4 = tk.Button(win, text="4", width=8, height=2, command=lambda:add("4"))
    b4.place(x=10, y=200)

    b5 = tk.Button(win, text="5", width=8, height=2, command=lambda:add("5"))
    b5.place(x=80, y=200)

    b6 = tk.Button(win, text="6", width=8, height=2, command=lambda:add("6"))
    b6.place(x=152, y=200)

    b7 = tk.Button(win, text="7", width=8, height=2, command=lambda:add("7"))
    b7.place(x=10, y=150)

    b8 = tk.Button(win, text="8", width=8, height=2, command=lambda:add("8"))
    b8.place(x=80, y=150)

    b9 = tk.Button(win, text="9", width=8, height=2, command=lambda:add("9"))
    b9.place(x=152, y=150)

def open_game():
    win = Open_okno(okno, title="MINI Games" , typ="gamem", bg="#202020", bez_butt=True )    
    win.place(x=340, y=200, width=250, height=355)
    open_window["game1"] = win

    title = tk.Label(win, text="MINI Games" , fg="white", bg="#202020", font=("Arial", 18) )
    title.pack(anchor="center", pady=10)

    game1 = tk.Button(win, text="Just Survive", bg="#1A2B40", activebackground="#1A2B40", highlightthickness=0, fg="white", relief="ridge", command=game_survive)
    game1.place(x=15, y=70, width=216, height=50)

    game2 = tk.Button(win, text="Random number generator", bg="#1A2B40", activebackground="#1A2B40", highlightthickness=0, fg="white", relief="ridge")
    game2.place(x=15, y=140, width=216, height=50)

    game3 = tk.Button(win, text="Random number generator", bg="#1A2B40", activebackground="#1A2B40", highlightthickness=0, fg="white", relief="ridge")
    game3.place(x=15, y=210, width=216, height=50)

    game4 = tk.Button(win, text="Random number generator", bg="#1A2B40", activebackground="#1A2B40", highlightthickness=0, fg="white", relief="ridge")
    game4.place(x=15, y=280, width=216, height=50)
    

#aplikace = [open_nastaveni, open_manager, open_calculator, open_cmd, open_notepad]



def game_survive():
    
    game_win = Open_okno(okno, title="Just Survive", typ="n", bg="#F2F0EF" )
    game_win.place(x=60, y=60, width=900, height=500)

    
    
#tapeta_cesta = r"tapety/main.png"
#obrazek = Image.open(tapeta_cesta)
#photo = ImageTk.PhotoImage(obrazek)

#pozadi = tk.Label(okno, image=photo) 
#pozadi.place(x=0, y=0, width=1280, height=720)
             
def cas():
    aktualni_cas = time.strftime("%H:%M")
    cas_pole.config(text=aktualni_cas, fg="white")
    okno.after(1000, cas)

def datum():
    aktualni_datum = time.strftime("%d.%m.%Y")
    datum_pole.config(text=aktualni_datum, fg="white")
    okno.after(1000, cas)

nabidka = False

start_nabidka_frame = tk.Frame(okno, bg="#222222")


shutdown_obrazek = Image.open("icons/shutdown_logo.png").resize((18,18))
shutdown_icon = ImageTk.PhotoImage(shutdown_obrazek)

def vypnuti():
    okno.destroy()


def start_nabidka():
    global nabidka
    if not nabidka: 
        start_nabidka_frame.place(width=150, height=250, x=15, y=415, )
        nabidka = True
        
        

    elif nabidka == True:
        start_nabidka_frame.place_forget()
        nabidka = False
        
        
        

shutdown = tk.Button(start_nabidka_frame, image=shutdown_icon, bd=0, highlightthickness=0, activebackground="#222222", command=vypnuti)
shutdown.place(x=113, y=217)

    

hlavni_panel = tk.Label(okno, width=1280, height=2, bg="#222222")
hlavni_panel.place(x=0, y=684)
hlavni_panel.lift()

hlavni_panel_ramecek = tk.Label(okno, bg="#00374f")
hlavni_panel_ramecek.place(x=0, y=683, width=1280, height=2)
hlavni_panel_ramecek.lift()

main_key_obrazek = Image.open("icons/main_key_logo.png").resize((24,24))
main_key_icon = ImageTk.PhotoImage(main_key_obrazek)
main_key = tk.Button(okno,image=main_key_icon, command=start_nabidka, bd=0, highlightthickness=0, activebackground="#222222")
main_key.place(x=13, y=690)

main_key_ramecek = tk.Label(okno, bg="#00374f")
main_key_ramecek.place(x=50, y=684, width=2,height=80)

info_obrazek = Image.open("icons/info_logo.png").resize((24,24))
info_icon = ImageTk.PhotoImage(info_obrazek)
info = tk.Button(okno, image=info_icon, bd=0, highlightthickness=0, activebackground="#222222", command=open_manager)
info.place(x=100, y=690)

nastaveni_obrazek = Image.open("icons/settings_logo.png").resize((24,24))
nastaveni_icon = ImageTk.PhotoImage(nastaveni_obrazek)
nastaveni = tk.Button(okno, image=nastaveni_icon, bd=0, highlightthickness=0, activebackground="#222222", command=open_nastaveni)
nastaveni.place(x=140, y=690)

pruzkumnik_obrazek = Image.open("icons/explorer_logo.png").resize((24,24))
pruzkumnik_icon = ImageTk.PhotoImage(pruzkumnik_obrazek)
pruzkumnik = tk.Button(okno, image=pruzkumnik_icon, bd=0, highlightthickness=0, activebackground="#222222", command=open_pruzkumnik)
pruzkumnik.place(x=60, y=690)

cmd_obrazek = Image.open("icons/cmd_logo.png").resize((24,24))
cmd_icon = ImageTk.PhotoImage(cmd_obrazek)
cmd = tk.Button(okno, image=cmd_icon, bd=0, highlightthickness=0, activebackground="#222222", command=open_cmd)
cmd.place(x=180, y=687)

notepad_obrazek = Image.open("icons/notepad_logo.png").resize((24,24))
notepad_icon = ImageTk.PhotoImage(notepad_obrazek)
notepad = tk.Button(okno, image=notepad_icon, bd=0, highlightthickness=0, activebackground="#222222", command=open_notepad)
notepad.place(x=220, y=690)

calc_obrazek = Image.open("icons/calc_logo.png").resize((24, 24))
calc_icon = ImageTk.PhotoImage(calc_obrazek)
calc = tk.Button(okno, image=calc_icon, bd=0, highlightthickness=0, activebackground="#222222", command=open_calculator)
calc.place(x=260, y=690)

game_obrazek = Image.open("icons/game_logo.png")
game_icon = ImageTk.PhotoImage(game_obrazek)
game = tk.Button(okno, image=game_icon, bd=0, highlightthickness=0, activebackground="#222222", command=open_game)
game.place(x=300, y=691)

cas_pole = tk.Label(okno, width=5, height=1, bg="#222222", )
cas_pole.place(x=1230, y=691)

datum_pole = tk.Label(okno, width=7, height=1, bg="#222222",)
datum_pole.place(x=1170, y=691)





fix_tkinter_fonts()
cas()
datum()
okno.mainloop()
