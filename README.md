# typus

Typus watches what I type, and when I finish a word that looks like a typo, it quietly replaces it with the right word.

## How it works

1. Listen to keystrokes system-wide
2. Collect the letters of the current word
3. When the word ends (space, punctuation, Enter), check whether it's a typo
4. If it is, erase it and type the corrected word

Typus is built for everyday writing (docs, notes, chat boxes), not for code.

## Privacy

Typus never saves what you type. To learn your typos, it saves only typo → fix pairs (like `youi → you`), never sentences or anything else you write.
