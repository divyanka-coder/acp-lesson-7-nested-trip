print("===============================================")
print("         welcome to trip devoloper              ")
print("===============================================")
print()

print("option: 1.winterplace or 2.summer place ")
choice1=int(input("please enter your choice.in numbers 1 or 2"))
if choice1==1:
    print("option:1.shimla or 2.jaisalmer")
    choice2=int(input("choose your own place in numbers.1 or 2"))
    print()
    if choice2==1:
        print("Kalka-Shimla Railway: A UNESCO World Heritage narrow-gauge toy train line with over 100 tunnels winding through mountain valleys.\n Jakhu Temple: A hilltop temple dedicated to Lord Hanuman, reachable by walk or ropeway.")
    elif choice2==2:
        print("Jaisalmer Fort (Sonar Quila): A UNESCO World Heritage hilltop fort built from golden-yellow sandstone with 99 bastions. It is a "living fort" with residents, shops, cafés, and ornate Jain temples inside its walls.\n Border History: Close to the Longewala War Memorial and Jaisalmer War Museum, highlighting the region's military history.")
    else:
        print("invalid place choice")

elif choice1==2:
    print("option:1.kerala or 2.goa")
    choice2=int(input("choose your own place in numbers.1 or 2"))
    print()
    if choice2==1:
        print("Backwaters & Houseboats: Calm lagoons, canals, and lakes (like those around Alleppey and Kumarakom) explored on traditional houseboats (kettuvallams).\n Wildlife & Beaches: Sanctuaries and national parks—including Eravikulam National Park, Periyar National Park, and Silent Valley National Park—alongside Arabian Sea beaches.")
    elif choice2==2:
        print("Beach Shacks & Casinos: Casual seaside shacks by day and lively clubs, flea markets, and offshore/onshore casinos after dark.\n  Lively beaches, forts like Fort Aguada and Chapora Fort, and bustling markets in the north, versus quieter shores like Palolem Beach and Agonda Beach plus Dudhsagar Falls in the south")
    else:
        print("invalid place choice")
else:
    print("invalid trip placd choice")   

print("====================================================")
print(" enjoy your trip \n thankyou for visiting our site ")  
print("====================================================")       
            
