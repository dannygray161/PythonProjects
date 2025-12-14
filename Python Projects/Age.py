#name Age.py
#get the users name and age below, in two distinct inputs
user_name = input("Enter your name: ")
#given a fixed year of 2020
current_year = 2020
user_age = int(input("Enter your age: "))

#now we have age and name, calc birth year from given current year
birth_year = current_year - user_age

#output the users birth year
print(f"Hello {user_name}! You were born in {birth_year}.")


#part B
#a few features that I found particularly useful thus far, are the autocomplete suggestions
#as well as the errors being outlined line by line. The color coding has also proven to be useful in C#
#so I imagine the same true for python
#the autocomplete suggestions, while not always the desired results, show what the program or IDE
#is thinking you might want to do. It would be nice if they were learning machines though
#imagine the ide not suggesting annoying things you dont wanna do.
#I ran into this when it tried to complete my statement for me on line 12. 