# challenge 009 by Ebele
# github | ebele-4a-reason
#-------------------------#
print("Challenge 009 Text Editing System")
# using a while loop to keep the code running.....  
while True:
  # asks user to enter a Sentence/Text and saves it in a variable
  text = input("\nEnter a Text ")
  # formats the text using .title()
  print("_______________________________")
  format_text = text.title()
  print()
  # prints the original sentence
  print(f"Original Text/Sentence: {text}")
  print()
  #print the formated sentence 
  print(f"Title Format: {format_text}")
  print("_________________________________")
  # editing the same text to uppercase by using .upper()
  
  edit_text = text.upper()
  print()
  # prints original sentence
  print("===============================")
  print(f"Original Text/Sentence: {text}")
  print()
  # prints formated sentence
  print(f"UpperCase Format: {edit_text}")
  print("===============================")
  # editing the previous uppercase sentence back to lower case with .lower
  lower_text = edit_text.lower()
  print()
  # prints original
  print("------------------------------------")
  print(f"Original Sentence/Text: {edit_text}")
  print()
  # prints formated sentence
  print(f"Edited Sentence: {lower_text}")
  print("------------------------------------")
  # challenge requirements met
  # used more than one editing format
  # added comments
  # made my code look clean and readable
  quit()
  # end of challenge
