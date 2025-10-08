#   Odd or Even
#   Zak Littler
#   08/10/25
#   OCR AS Computer Science

#

#   - Imports -




#   - Constants -




#   - Global Variables -

numList = [23, 54, 60, 12, 11, 15, 22]
even, odd = 0, 0

#   - Sub-Programs -

def identify(num, even, odd):
    if (num % 2 == 0):
        even += 1
        print(str(num), " is even.")
    else:
        odd += 1
        print(str(num), " is odd.")

    return even, odd


#   - Main Program -

try:
    for num in numList:
        even, odd = identify(num, even, odd)

except Exception as e:
    print("Error Occured", e)
