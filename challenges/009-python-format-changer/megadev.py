# a text conversion tool for converting text files to different formats.
# gather user input and perform conversion based on the user's input
# TOOL NAME : TEXTFORGE
def format_text():
    print("Welcome to the text conversion tool!")
    operations = ["1, convert to uppercase", "2, convert to lowercase", "3, convert to title case"]
    options = input("select an option:")
    if options == "1":
        print("Enter text to convert to uppercase:")
        text = input()
        print(" CONVERTING TO UPPERCASE...")
        print(text.upper())
        
        print('original text:', text)
    elif options == "2":
        print("Enter text to convert to lowercase:")
        text = input()
        print(" CONVERTING TO LOWERCASE...")
        print(text.lower())
        print('original text:', text)
    
    elif options == "3":
        print("Enter text to convert to title case: ")
        text = input()
        print(" CONVERTING TO TITLE CASE...")
        print(text.title())
        print('original text:', text)
format_text()
