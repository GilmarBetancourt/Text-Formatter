#This is an app to format text in different ways.

original_text = input("Enter the text you want to format: ")
find_character = input("Enter the character you want to find: ")
replace_character = input("Enter the character you want to replace it with: ")
make_lowercase = input("Do you want to make the text lowercase? (yes/no): ")

#Function to replace a character in a string
def replace_character_in_string(text, find_character, replace_character):
    new_text = text.replace(find_character, replace_character)
    if make_lowercase == "yes":
        return print(new_text.lower())
    return print(new_text)

replace_character_in_string(original_text, find_character, replace_character)