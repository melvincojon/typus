from pynput import keyboard

word = []
snapshot = None # the word right before the first backspace, or None
last_word = None # the word that just ended, kept for one key in case Backspace brings it back
last_snapshot = None # last_word's snapshot, so a brought-back word keeps it
typos = {"teh" : "the",
        "youi" : "you",
        "convcept" : "concept"}

# shorter snapshots are usually a change of mind, not a typo
MIN_SNAPSHOT_LEN = 3

# keys after which Typus can't tell where the cursor is or what was deleted
CURSOR_KEYS = {
    keyboard.Key.alt, keyboard.Key.alt_l, keyboard.Key.alt_r,      # Option
    keyboard.Key.cmd, keyboard.Key.cmd_l, keyboard.Key.cmd_r,
    keyboard.Key.ctrl, keyboard.Key.ctrl_l, keyboard.Key.ctrl_r,
    keyboard.Key.left, keyboard.Key.right, keyboard.Key.up, keyboard.Key.down,
    keyboard.Key.home, keyboard.Key.end,
    keyboard.Key.page_up, keyboard.Key.page_down,
}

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

# save a before -> after pair if a typo was fixed by hand
def learn(before, after):
    if (before
            and len(before) >= MIN_SNAPSHOT_LEN
            and before != after):
        print(f"learned: {before} -> {after}")

def finish_word():
    global snapshot, last_word, last_snapshot

    if word:
        finished = ''.join(word)

        # don't learn yet: a Backspace on the next key can bring the word back
        last_word = finished
        last_snapshot = snapshot

        # check if word is a typo
        if finished.lower() in typos:
            case_fixed = match_case(finished, typos[finished.lower()])
            print(f"typo: {finished} -> {case_fixed}")

        else:
            print(finished)
    
    word.clear()
    snapshot = None

# forget the current word without learning from it
def reset_word():
    global snapshot
    word.clear()
    snapshot = None

def on_press(key):
    global snapshot, last_word, last_snapshot
    print(f"key: {key}, word: {''.join(word)}")

    # last_word only survives one key: take it out now,
    # and finish_word() puts a new one back if this key ends a word
    previous, previous_snapshot = last_word, last_snapshot
    last_word, last_snapshot = None, None

    if previous:
        # Backspace right after a word ended: it deleted the ending key,
        # so the cursor is back at the end of the previous word
        if key == keyboard.Key.backspace:
            word.extend(previous)
            snapshot = previous_snapshot
            return

        # anything else: the previous word is really done, learn from it now
        learn(previous_snapshot, previous)

    try:
        # character is a letter or apostrophe
        if (key.char and key.char.isalpha()) or key.char == "'":
            word.append(key.char)

        # any other character (punctuation, digit, etc.) ends the word
        else:
            finish_word()

    except AttributeError:
        # end of a word
        if key == keyboard.Key.space:
            finish_word()

        # Enter can send a message, so Backspace can't bring the word back
        elif key == keyboard.Key.enter:
            finish_word()
            learn(last_snapshot, last_word)
            last_word, last_snapshot = None, None

        # cursor moved or a big delete is coming: stop guessing
        elif key in CURSOR_KEYS:
            reset_word()

        # backspace
        elif key == keyboard.Key.backspace and word:
            # first backspace in this word: remember it before erasing
            if snapshot is None:
                snapshot = ''.join(word)

            word.pop()

            # whole word erase: a change of mind, not a typo
            if not word:
                snapshot = None

# Stop listener
def on_release(key):
    if key == keyboard.Key.esc:
        return False

def main() -> None:
    with keyboard.Listener(
        on_press=on_press,
        on_release=on_release) as listener:
        listener.join()