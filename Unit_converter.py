def weight():
    print("Welcome folks to the weight converion , Here you can convert the weight of any unit into grams")
    print("""To convert Kilo grams to grams use suffix kg
          To convert tons to grams use suffix ton
          To convert mili grams to grams use suffix mg
          To convert pounds to grams use suffix lbs
          """)
    w = input("Enter the weight here : ").strip().lower()
    if w.endswith("kg"):
        num = float(w[:-2])
        print("The weight in grams is: ",num*1000)
    elif w.endswith("ton"):
        num = float(w[:-3])
        print("The weight in grams is: ",num*1000000)
    elif w.endswith("mg"):
        num = float(w[:-2])
        print("The weight in grams is: ",num*0.001)
    elif w.endswith("lbs"):
        num = float(w[:-3])
        print("The weight in grams is: ",num*453.592)
    else:
        print("Invalid input or unit")
def length():
    print("Welcome folks to the Length converion , Here you can convert the length of any unit into meters")
    print("""To convert Kilo meters to meters use suffix km
          To convert centi meters to meters use suffix cm
          To convert mili meters to meters use suffix mm
          To convert inch to meters use suffix in
          To convert foot to meters use suffix ft
          To convert yard to meters use suffix yd
          To convert miles to meters use suffix mi
          """)
    l = input("Enter the length here : ").strip().lower()
    if l.endswith("km"):
        num = float(l[:-2])
        print("The length in meters is: ",num*1000)
    elif l.endswith("cm"):
        num = float(l[:-2])
        print("The length in meters is: ",num*0.01)
    elif l.endswith("mm"):
        num = float(l[:-2])
        print("The length in meters is: ",num*0.001)
    elif l.endswith("in"):
        num = float(l[:-2])
        print("The length in meters is: ",num*0.0254)
    elif l.endswith("ft"):
        num = float(l[:-2])
        print("The length in meters is: ",num*0.3048)
    elif l.endswith("yd"):
        num = float(l[:-2])
        print("The length in meters is: ",num*0.9144)
    elif l.endswith("mi"):
        num = float(l[:-2])
        print("The length in meters is: ",num*1609.34)
    else:
        print("Invalid input or unit")
def temperature():
    print("Welcome folks to the temperatue converion , Here you can convert the temperatue of any unit into degree celsius")
    print("""To convert Fahrenheit to celsius use suffix Fa
          To convert Kelvin to celsius use suffix Ke""")
    
    t = input("Enter the temperatue here : ").strip().lower()
    if t.endswith("fa"):
        num = float(t[:-2])
        print("The temperatue in celsius is: ",(num - 32)*5/9)
    elif t.endswith("ke"):
        num = float(t[:-2])
        print("The temperatue in celsius is: ",num - 273.15)
    else:
        print("Invalid input or unit")
def time():
    print("Welcome folks to the Time converion , Here you can convert the Time of any unit into seconds")
    print("""To convert minutes to seconds use suffix min
          To convert hour to seconds use suffix hr
          To convert mili seconds to seconds use suffix ms
          To convert day to seconds use suffix dy
          To convert week to seconds use suffix wk
          To convert month to seconds use suffix mt
          To convert year to seconds use suffix yr
          """)
    l = input("Enter the Time here : ").strip().lower()
    if l.endswith("min"):
        num = float(l[:-3])
        print("The Time in seconds is: ",num*60)
    elif l.endswith("hr"):
        num = float(l[:-2])
        print("The Time in seconds is: ",num*3600)
    elif l.endswith("ms"):
        num = float(l[:-2])
        print("The Time in seconds is: ",num*0.001)
    elif l.endswith("dy"):
        num = float(l[:-2])
        print("The Time in seconds is: ",num*86400)
    elif l.endswith("wk"):
        num = float(l[:-2])
        print("The Time in seconds is: ",num*604800)
    elif l.endswith("mt"):
        num = float(l[:-2])
        print("The Time in seconds is: ",num*2592000)
    elif l.endswith("yr"):
        num = float(l[:-2])
        print("The Time in seconds is: ",num*31536000)
    else:
        print("Invalid input or unit")

def conversion():
    print("""welcome to unit conversion folks !!! 
          what do you want to convert
          1 - Weight
          2 - Length
          3 - Temperature
          4 - Time""")
    choice = input("Enter here => ")
    if choice=="1":
        weight()
    elif choice=="2":
        length()
    elif choice=="3":
        temperature()
    elif choice=="4":
        time()
    else:
        print("Invalid input")
conversion()
