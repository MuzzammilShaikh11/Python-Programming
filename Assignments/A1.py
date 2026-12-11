"""
Temperature Converter
Convert Celsius to Fahrenhiet using functions.
"""

def celsius_to_fahreinhiet(temperature) :
    ans = (temperature*9)/5
    ans = ans + 32
    return ans

def fahreinhiet_to_celsius(temperature):
    temperature = temperature - 32
    temperature = (temperature*5)/9
    return temperature
               
print("Select options:")
print("1  ->  Celsius to Fahrenhiet")
print("2 -> Fahreinhiet to Celsius")
choice  = int(input("Enter choice : "))
ans = "Required conversion is "
match choice :
    case 1 : 
        temperature = float(input("Enter temperature : "))
        ans = ans + str(celsius_to_fahreinhiet(temperature))
    case 2 :
        temperature = float(input("Enter temperature : "))
        ans = ans + str(fahreinhiet_to_celsius(temperature))
    case default :
        print("Invalid choice")
print(ans)

        
        

           