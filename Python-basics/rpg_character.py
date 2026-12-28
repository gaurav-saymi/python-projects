full_dot = '●'
empty_dot = '○'

def create_character(character_name, strength, intelligence, charisma):
    if type(character_name) is not str:
        return "The character name should be a string"
    if character_name == '':
        return "The character should have a name"
    if len(character_name) > 10:
        return "The character name is too long"
    if " " in character_name:
        return "The character name should not contain spaces"
    if type(strength)is not int or type(intelligence) is not int or type(charisma) is not int:
        return "All stats should be integers"
    if strength < 1 or intelligence < 1 or charisma < 1:
        return "All stats should be no less than 1"
    if strength > 4 or intelligence > 4 or charisma > 4:
        return "All stats should be no more than 4"
    if (strength + intelligence + charisma) != 7:
        return "The character should start with 7 points"
    if True:
        return(f"{character_name}\nSTR {full_dot * strength + empty_dot * (10 - strength)}\nINT {full_dot * intelligence + empty_dot * (10 - intelligence)}\nCHA {full_dot * charisma + empty_dot * (10 - charisma)}")

print(create_character("Sage", 4, 2, 1))
