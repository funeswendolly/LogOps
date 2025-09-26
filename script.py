#a= 18
#b= 16

# ==, !=., > , <, <=, >=

# take two things and returns true or false

#print (a > b)

#logical operators
#not operators [not] : reverses the boolean value. so true becomes false
# and false become true

#is_raining = bool(input("is it raining?: leave blank for false. type everything for true: "))

#is_not_raining = not is_raining

#print (f"is not raining?: {is_not_raining}")

# and operator true table
#       a       b       a and b
#       T       T       T
#       T       F       F
#       f       T       F
#       F       F       F
# sort of like multiplying where 1 is T and 0 is F

#is_raining = True
#is_sunny = True

#is_rainbow = is_raining and is_sunny # T and T = T
#print(f'is_rainbow: {is_rainbow}')

# or operator [or] : Opetares on 2 boolean values. only  false if both values are false.
# otherwise true.

# or operator true table
#       a       b       a or b
#       T       T       T
#       T       F       T
#       F       T       T
#       F       F       F

#has_good_grades = False
#over_18 = False

#discount = over_18 or has_good_grades
#print(f"There is a discount: {discount}")

#[not] Truth table
#       a       not a
#       T       F
#       F       T

print()
print("CHALLENGE 2: WEATHER ADVISOR")
print("-" * 40)
print("Create a program that gives clothing advice based on weather conditions.")
print("Rules:")
print("  If temperature > 75 AND not raining: 'Wear shorts and a t-shirt!'")
print("  If temperature <= 32 OR snowing: 'Wear a heavy coat and boots!'")
print("  Otherwise: 'Dress comfortably!'")
print()

# TODO: Create a variable called 'temperature' and assign it a number (try 80 first)
temperature = 80
# TODO: Create a variable called 'is_raining' and assign it True or False
is_raining = False
# TODO: Create a variable called 'is_snowing' and assign it True or False
is_snowing = False

# TODO: Write an if statement using 'and' and 'not': if temperature > 75 and not is_raining
# TODO: Inside the if, print "Wear shorts and a t-shirt!"
# TODO: Add an else statement
# TODO: Inside the else, write another if using 'or': if temperature <= 32 or is_snowing
# TODO: Inside that if, print "Wear a heavy coat and boots!"
# TODO: Add a final else that prints "Dress comfortably!"
if temperature > 75 and not is_raining:
    print ("wear shorts and a t-shirt!")
else:
    if temperature <= 32 or is_snowing:
        print ("wear a heavy coat and boots!")
    else:
        print("Dress comfortably!")



# TODO: Add a final else that prints "Dress comfortably!"

# TODO: Test with different values:
#       Try: temp=80, raining=False, snowing=False
#       Try: temp=25, raining=False, snowing=True
#       Try: temp=60, raining=True, snowing=False

temperature = int(input("Enter temperature: "))
is_raining = temperature > 75
is_snowing = temperature <= 32

if temperature > 75 and not is_raining:
    print("wear shorts and a t-shirt!")
else:
    if temperature <= 32 or is_snowing:
        print("wear coat and boots!")
    else:
         print("Dress comfortably!")
