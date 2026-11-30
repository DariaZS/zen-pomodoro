'''
app.py - the Zen Pomodoro app. This is the file you run

It builds the window, creates the Clock (from clock.py), and wires
everything together. Run it with: python app.py
'''

import tkinter as tk

from clock import BG, BREAK_ARC, FOCUS_ARC, Clock
from timer import PomodoroTimer
from tkinter import messagebox

# --- window ---
root = tk.Tk()
root.title('Zen Pomodoro')
root.geometry('360x480')
root.configure(bg=BG)

# --- canvas for the clock to draw on ---
SIZE = 300
canvas = tk.Canvas(root, width=SIZE, height=SIZE, bg=BG, highlightthickness=0)
canvas.pack(pady=30)

# --- create the clock and draw it ---
clock = Clock(canvas, root, size=SIZE)
clock.draw_face()
clock.draw_minute_ticks()
clock.draw_numerals()

# the Pomodoro brain - start it running so it counts down
pomodoro = PomodoroTimer(focus_minutes=0.1, break_minutes=0.1)
pomodoro.start()

def toggle_start_pause():
    '''Stat the timer is paused, pause if if running.'''
    if pomodoro.running:
        pomodoro.pause()
        start_btn.config(text='Start')      # button now offers to start
    else:
        pomodoro.start()
        start_btn.config(text='Pause')      # button now offers to pause

def reset_timer():
    '''Reset the Pomodore back to a full, paused focus phase.'''
    pomodoro.reset()
    start_btn.config(text='Start')      #since reset leaves it paused
    # redraw immediately so the arc jumps back to full without waiting a tick
    clock.draw_arc(pomodoro.fraction_remaining(), FOCUS_ARC)



# --- Buttons: Start & Reset ---
start_btn = tk.Button(
    root,
    text='Pause',       # starts as 'Pause' since timer runs on launch
    command=toggle_start_pause,     # <- run this function when clicked
    font=BG, bg='#89aa9a',     # sage button, charcoal text
    activebackground="#d2ddd7", #a9c1b4
    activeforeground=BG,
    relief='flat', bd=0,
    padx=20, pady=8, highlightthickness=0,
)

reset_btn = tk.Button(
    root,
    text="Reset",
    command=reset_timer,
    font=("Georgia", 13),
    fg="#d8d5cc", bg="#2a2a28",       # muted: less prominent than Start
    activebackground="#3a3a37",
    activeforeground="#d8d5cc",
    relief="flat", bd=0,
    padx=20, pady=8, highlightthickness=0,
)
reset_btn.pack(pady=(0, 20))

start_btn.pack(pady=(0, 20))

# -- keep the hands updating with real time ---
def tick():
    #print('fraction:', pomodoro.fraction_remaining(), 'phase:', pomodoro.phase)
    if pomodoro.phase == 'focus':
        arc_color = FOCUS_ARC
    else:
        arc_color = BREAK_ARC                     # advance the timer 1 second
    clock.draw_arc(pomodoro.fraction_remaining(), arc_color)   #draw the arc for time left
    clock.draw_hands()                   # real time hands on top
    
    switched =  pomodoro.tick() # count down one second, AFTER drawing
    
    if switched:
        if pomodoro.phase == 'break':
            messagebox.showinfo('Zen Pomodoro', 'Focus done - time for a break 🌿')
        else:
            messagebox.showinfo('Zen Pomodoro', "Break's over - back to focus ✨")
    root.after(1000, tick)                  # run again in 1 second


tick()      # start the loop




root.mainloop()
