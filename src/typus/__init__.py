from pynput import keyboard

word = []
typos = {"teh" : "the",
        "youi" : "you",
        "convcept" : "concept"}

# returns the fix with the right upper and lower cases
def match_case(typo, fix):
    if typo.isupper(): 
        return fix.upper()
    elif typo.islower(): 
        return fix
    elif typo[0].isupper(): 
        return fix.capitalize()
    else: 
        return fix

def finish_word():
    if word:
        finished = ''.join(word)

        # check if word is a typo
        if finished.lower() in typos:
                case_fixed = match_case(finished, typos[finished.lower()])
                print(f"typo: {finished} -> {case_fixed}")

        else:
            print(finished)
    
    word.clear()

def on_press(key):
    try:
        # character is a letter or apostrophe
        if (key.char and key.char.isalpha()) or key.char == "'":
            word.append(key.char)

        # character is not a letter ot apostrophe
        else:
            finish_word()

    except AttributeError:
        # end of a word
        if key == keyboard.Key.space or key == keyboard.Key.enter:
            finish_word()

        # backspace
        elif key == keyboard.Key.backspace and word:
            word.pop()

# Stop listener
def on_release(key):
    if key == keyboard.Key.esc:
        return False

def main() -> None:
    with keyboard.Listener(
        on_press=on_press,
        on_release=on_release) as listener:
        listener.join()