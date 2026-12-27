import re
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

def transliterate_latin_to_cyrillic(text):
    # Replace Latin letters with Cyrillic counterparts
    for latin, cyrillic in latin_to_cyrillic.items():
        text = text.replace(latin, cyrillic)
    
    return text

def clean_text(input_text):
    # Initialize an empty list to store cleaned lines
    cleaned_lines = []

    # Split the input text into lines
    lines = input_text.split('\n')

    for line in lines:
        text_with_imail = re.sub(r'\bemail\b', 'имэйл', line.strip())
        text_with_imail = re.sub(r'\bWi-Fi\b', 'вайфай', text_with_imail)

        # Remove trailing spaces and replace symbols with spaces

        cleaned_line = re.sub(r'[^\w\s]+', ' ', text_with_imail)

        # Separate CamelCase words with a space and ensure no more than one space
        cleaned_line = re.sub(r'(\w)([A-ZА-ЯЁ])([a-zа-яё])', r'\1 \2\3', cleaned_line)
        cleaned_line = re.sub(r'\s+', ' ', cleaned_line)

        # Check if the cleaned line is not empty
        if cleaned_line:
            # Append the cleaned line to the list
            cleaned_lines.append(cleaned_line)

    # Join the cleaned lines back into a multiline string
    cleaned_text = '\n'.join(cleaned_lines)

    # Transliterate Latin letters to Cyrillic
    cleaned_text = transliterate_latin_to_cyrillic(cleaned_text.lower())
    cleaned_text = re.sub(r'кью ар', 'кьюар', cleaned_text)
    return cleaned_text

# Example usage:
user_input = pyperclip.paste()
'''user_input = ""
while True:
    line = input()
    if not line:
        break
    user_input += line + "\n"
'''
# Clean the user's input
cleaned_text = clean_text(user_input)
print(cleaned_text)
pyperclip.copy(cleaned_text)