# WarI-O
My Computer science NEA
Applying machine learning to play Wario Land 3

## Requirements

### General
 - A ROM of Wario Land 3 for the gameboy color within the emulation directory and named wario.gbc

### NEAT
 - a debian/ubuntu based Linux distribution (I used Linux Mint Cinnamon)
 - Pygame Module
 - Pyboy Module
 - The savestate you want to start from named wario.gbc.state in the emulation directory

### Random Bot
 - mGBA
 - (some OS may need to create a blank file named 'input' in the directory Random_Bot

### Evo Dots (genetic algorithm)
 - Pygame Module

 ### Langchain
 - Langchain Module
 - Ollama
 - Llama2

## Operation

### General
 - The files should be run from the WarIO-main directory (or whatever you renamed it to) as they access files in other subfolders locally

### NEAT
 - to run the main NEAT training algorithm run "brain.py"

### Random Bot
- Run bot_random.py
- optionally run button_visualizer.py
- load wario.gbc (found in the Emulation directory) in mGBA
-  Tools -> Scripting...
-  File -> Load File... -> select bot_random.lua
-  (on some operating systems mGBA's scripting window doesn't have the file option, in this case you can change 'input' to the absolute path to the input file and copy+paste it into the scripting console)
 - to run the pyboy random bot run pyboy_random_bot.py, no further steps required

### Evo Dots
 - simply run main.py

### Langchain
 - run 'ollama run llama2' before running the files
