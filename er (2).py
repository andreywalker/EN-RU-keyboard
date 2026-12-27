import re
import sys
import pyperclip


latin_to_cyrillic = {
    'a': 'а',
    'b': 'б',
    'c': 'с',
    'd': 'д',
    'e': 'е',
    'f': 'ф',
    'g': 'г',
    'h': 'х',
    'i': 'и',
    'j': 'й',
    'k': 'к',
    'l': 'л',
    'm': 'м',
    'n': 'н',
    'o': 'о',
    'p': 'п',
    'q': 'кью',
    'r': 'ар',
    's': 'с',
    't': 'т',
    'u': 'у',
    'v': 'в',
    'w': 'у',
    'x': 'кс',
    'y': 'ы',
    'z': 'з'
}
c_to_l={
    "а": "a",
    "б": "b",
    "в": "w",
    "г": "g",
    "д": "d",
    "е": "e",
    "ё": "yo",
    "ж": "zh",
    "з": "z",
    "и": "i",
    "й": "y",
    "к": "k",
    "л": "l",
    "м": "m",
    "н": "n",
    "о": "o",
    "п": "p",
    "р": "r",
    "с": "s",
    "т": "t",
    "у": "u",
    "ф": "f",
    "х": "h",
    "ц": "c",
    "ч": "ch",
    "ш": "sh",
    "щ": "sh'",
    "ъ": "",
    "ы": "y",
    "ь": "'",
    "э": "e",
    "ю": "yu",
    "я": "ya",
}


key_cl={
    "й": "q",
    "ц": "w",
    "у": "e",
    "к": "r",
    "е": "t",
    "н": "y",
    "г": "u",
    "ш": "i",
    "щ": "o",
    "з": "p",
    "х": "[",
    "ъ": "]",
    "ф": "a",
    "ы": "s",
    "в": "d",
    "а": "f",
    "п": "g",
    "р": "h",
    "о": "j",
    "л": "k",
    "д": "l",
    "ж": ";",
    "э": "'",
    "я": "z",
    "ч": "x",
    "с": "c",
    "м": "v",
    "и": "b",
    "т": "n",
    "ь": "m",
    "б": ",",
    "ю": ".",
    ".": "/",
    "ё": "`",

    "Й": "Q",
    "Ц": "W",
    "У": "E",
    "К": "R",
    "Е": "T",
    "Н": "Y",
    "Г": "U",
    "Ш": "I",
    "Щ": "O",
    "З": "P",
    "Х": "{",
    "Ъ": "}",
    "Ф": "A",
    "Ы": "S",
    "В": "D",
    "А": "F",
    "П": "G",
    "Р": "H",
    "О": "J",
    "Л": "K",
    "Д": "L",
    "Ж": ":",
    "Э": '"',
    "Я": "Z",
    "Ч": "X",
    "С": "C",
    "М": "V",
    "И": "B",
    "Т": "N",
    "Ь": "M",
    "Б": "<",
    "Ю": ">",
    ",": "?",
    "Ё": "~",
    
    "!": "!",
    '"': "@",
    "№": "#",
    ";": "$",
    "%": "%",
    ":": "^",
    "?": "&"
  
}

def transliterate_latin_to_cyrillic(text):
    # Replace Latin letters with Cyrillic counterparts

    if text[0] in key_cl.keys() :
        for latin, cyrillic in key_cl.items():
            text = text.replace(  latin, cyrillic)
    else:
        for cyrillic, latin in key_cl.items():
            text = text.replace(  latin, cyrillic)
    
    return text

def clean_text(input_text):
    # Initialize an empty list to store cleaned lines
    cleaned_lines = []

    # Split the input text into lines
    lines = input_text.split('\n')

    for line in lines:
    

        # Check if the cleaned line is not empty
        if line:
            # Append the cleaned line to the list
            cleaned_lines.append(line)

    # Join the cleaned lines back into a multiline string
    cleaned_text = '\n'.join(cleaned_lines)

    # Transliterate Latin letters to Cyrillic
    cleaned_text = transliterate_latin_to_cyrillic(cleaned_text)

    return cleaned_text

# Example usage:

user_input = pyperclip.paste()

cleaned_text = clean_text(user_input)
print()
print(cleaned_text)
pyperclip.copy(cleaned_text)
pyperclip.paste(cleaned_text)