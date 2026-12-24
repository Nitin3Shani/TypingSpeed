import curses
from curses import wrapper
import random
import time

def start_screen(stdscr):
    stdscr.clear()
    stdscr.addstr('Welcome to Typing Speed Test')
    stdscr.addstr(2, 0 , 'Press any key to start the test')
    stdscr.refresh()
    stdscr.getkey()

def display_screen(stdscr, target, current,  wpm):
    stdscr.addstr(target)
    stdscr.addstr(1,0, f'WPM : {wpm}')
    for i, char in enumerate(current):
        correct_char = target[i]
        color = curses.color_pair(1)
        if correct_char != char:
            color = curses.color_pair(2)
        stdscr.addstr(0, i, char, color)




def wpm_test(stdscr):
    text_pool = ['Can not understand what is going on !', 'Conor Mcgregor is the first two division champ in UFC history', 'Learning python right now and then Fast APIs', 'Mitranu challe case to case, desh to desh']
    target_text = random.choice(text_pool)
    current_text = []
    wpm = 0

    stdscr.nodelay(True)

    start = time.perf_counter()

    while True:
        elapsed_time = max(time.perf_counter() - start , 1)
        wpm = round(len(current_text) / (elapsed_time / 60) / 5)
        stdscr.clear()
        display_screen(stdscr, target_text, current_text, wpm)
        stdscr.refresh()

        if ''.join(current_text) == target_text:
            stdscr.nodelay(False)
            return True, wpm

        try:
            key = stdscr.getkey()
        except:
            continue

        if len(key) == 1 and ord(key) == 27:
            stdscr.nodelay(False)
            break
        if key in ['KEY_BACKSPACE', '\b']:
            if current_text:
                current_text.pop()
        elif len(current_text) < len(target_text):
            current_text.append(key)

        
        
def main(stdscr):
    curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)
    curses.init_pair(2, curses.COLOR_RED, curses.COLOR_BLACK)
    curses.init_pair(3, curses.COLOR_BLACK, curses.COLOR_BLACK)

    start_screen(stdscr)
    while True:
        completed, wpm = wpm_test(stdscr)
        stdscr.clear()
        if completed:
            stdscr.addstr(2,0 , f'You completed the test ! Press any to continue... WPM: {wpm}')
        else:
            stdscr.addstr(2,0, f'You aborted the test!, WPM: {wpm}')
        key = stdscr.getkey()
        if len(key) == 1 and ord(key) == 27:
            break

wrapper(main)
