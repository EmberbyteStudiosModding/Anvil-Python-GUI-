# Anvil – Python Library

Anvil is a Python library that makes it easier to create windows and simple chatbot systems without having to write tons of code.

It uses Tkinter as its base for creating windows, but makes it easier to use with simple commands.

## Main Features

### 1. Window System (Anvil.win)

- Open a Python window using `Anvil.win()`.
- Change the window title using `Anvil.win.title`.
- Display text using `Anvil.win.display`.
- Change the window size using `Anvil.win.size`.
- Change the background color using `Anvil.win.bg`.
- Change text color using `Anvil.win.color`.
- Add buttons using `Anvil.win.button()`.
- Close windows using `Anvil.win.close()`.

### 2. Chatbot System (Anvil.rep)

- Start a chatbot using `Anvil.rep()`.
- Built-in responses for normal conversations.
- Recognizes greetings like hi, hello, and hey.
- Can respond to basic Python-related questions.
- Can be expanded with more responses in the future.

### 3. Easy Installation and Usage

- Import the library using `import Anvil as Anvil`.
- Simple commands that are easy to understand.
- Uses Python and Tkinter.
- Designed to help beginners learn how to make Python windows.

## Requirements

- Python 3.10 or newer.
- Tkinter installed.
- AnvilBot library installed or available in the project folder.

## Examples

The following are examples of what can be done in this library.

### Window Example

```python
import Anvil as Anvil

Anvil.win.title = "My First App"
Anvil.win.size = (600, 400)
Anvil.win.bg = "black"
Anvil.win.color = "white"
Anvil.win.display = "Hello World!"

Anvil.win()
```

"Anvil." sets it in the library, "win." sets it in the windows part of the library, and "title, size, bg, color, or display" 
choose the title, size of the window, background color, text color, and the text displayed in the window.

### Window Variable Example

```python
import Anvil as Anvil

EmberbyteStudios = 9

Anvil.win.display = (f"{EmberbyteStudios}")

```
Variables can be inputted into windows just like Tkinter.

### Simple Chatbot Example

```python
import Anvil as Anvil

Anvil.rep()

```
The Chatbot can only answer greetings such as "Hi" or "Hello".

## Goal

My goal with Anvil is to make creating Python windows easier for beginners. Instead of having to learn all of Tkinter immediately, people can use simple AnvilBot commands to get started and build their own projects.

More features will hopefully be added in the future!
