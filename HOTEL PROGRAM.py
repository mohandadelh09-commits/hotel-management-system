import random
room=[]
user=[]

while True:
    print("""
    ----- HOTEL MANAGEMENT PROGRAM -----
    
    1. Add First Customer To Day
    2. Add Customer
    3. Checkout
    4. Search By(Name/Room)
    5. Manage Rooms
    6. View Bill
    7. Exit
    """)
    #user_choose=u_c
    u_c=input("Choose an option:").lower()
    
    if u_c=="1" or u_c=="add first customer to day":
        print("---- New Customer ----")
        #n=name
        #p=phone
        #d=day
        n=input("WHAT 'S YOUR NAME:")
        p=input("ENTER YOUR PHONE:")
        d=input("HOW MANY OF DAYS:")
        file= open("date.txt","w")
        
        rooms = {"single": {"price": 500,"numbers": [101, 102, 103, 104]},"double": {"price": 800,"numbers": [201, 202, 203, 204]},"suite": {"price": 1500,"numbers": [301, 302]}}

        room_type = input("Choose room type (Single/Double/Suite): ")

        room_number = random.choice(rooms[room_type]["numbers"])
        price = rooms[room_type]["price"]
        
        
        file.write(f"{room_type},{n},{p},{d},{room_number},{price}\n")
        file.close()
        print("Room type:",room_type)
        print("Room Number:",room_number)
        print("price:",price)
        print("Customer added successfully ✅")
        
    elif u_c=="2" or u_c=="add customer":
        print("---- New Customer ----")
        #n=name
        #p=phone
        #d=day
        n=input("WHAT 'S YOUR NAME:")
        p=input("ENTER YOUR PHONE:")
        d=input("HOW MANY OF DAYS:")
        file= open("date.txt","a")
        rooms = {"single": {"price": 500,"numbers": [101, 102, 103, 104]},"double": {"price": 800,"numbers": [201, 202, 203, 204]},"suite": {"price": 1500,"numbers": [301, 302]}}
        room_type = input("Choose room type (Single/Double/Suite): ")
        room_number = random.choice(rooms[room_type]["numbers"])
        price = rooms[room_type]["price"]
        file.write(f"{room_type},{n},{p},{d},{room_number},{price}\n")
        file.close()
        print("Room type:",room_type)
        print("Room Number:",room_number)
        print("price:",price)
        print("Customer added successfully ✅")
        
    elif u_c=="3" or u_c=="checkout":
        print("---- Checkout ----")
       #r_u=room_user
        r_u=input("Room").lower()
        file=open("date.txt","r")
        c=[]
        for line in file:
            c.append(line.strip().split(","))
        file.close()
        found = False
        
        for c_u in c:
            c.remove(c_u)
            if c_u[4] == r_u:
                total=int(c_u[5])* int(c_u[3])
                print(f"Room : {c_u[4]}")
                print(f"Name : {c_u[1]}")
                print(f"Days:{c_u[3]}")
                print(f"total:{total}EGP")
                print("----✅ CHECKOUT DONE ✅----")
                found = True
                break
            else: 
                print("room not found!")
    
    elif u_c =="4" or u_c =="Search By(name/room)":
        #s_n=search_name
        #s_r=search_room
        s_n=input("Search by Name:")
        s_r=input("Search by room:")
        file=open("date.txt","r")
        c=[]
        for line in file:
            c.append(line.strip().split(","))
        file.close()
        found = False
    
        for s in c:
            if s[1] == s_n:
                total=int(s[5])* int(s[3])
                print(f"Room Type:{s[0]}")
                print(f"Name:{s[1]}")
                print(f"phone:{s[2]}")
                print(f"Days:{s[3]}")
                print(f"Room N:{s[4]}")
                print(f"Price of Day:{s[5]}")
                print(f"Total:{total}EGP")
                found = False
                break
            else:
                print("room not found!")
                
    elif u_c=="5" or u_c=="manage rooms":
       rooms = {"single": {"price": 500,"numbers": [101, 102, 103, 104]},"double": {"price": 800,"numbers": [201, 202, 203, 204]},"suite": {"price": 1500,"numbers": [301, 302]}}
    
       file=open("date.txt","r")
       c=[]
       for line in file:
           c.append(line.strip().split(","))
       file.close()
    
       booked_numbers = []
       for c_u in c:
          booked_numbers.append(c_u[4])
    
          print("\n--- Manage Rooms ---\n")
          print(f"{'Room':<8}{'Type':<10}{'Price':<8}{'Status'}")
          print("-" * 40)
    
       for room_type, info in rooms.items():
           for room_number in info["numbers"]:
               if str(room_number) in booked_numbers:
                   status = "Booked"
               else:
                   status = "Available"
               print(f"{room_number:<8}{room_type:<10}{info['price']:<8}{status}")
            
    elif u_c=="6" or u_c=="view bill":
        s_n=input("ROOM N:")
        print("===== HOTEL BILL =====")
        file=open("date.txt","r")
        c=[]
        for line in file:
            c.append(line.strip().split(","))
        file.close()
        found = False
        
        for b in  c:
            if b[4] == s_n:
                t=int(b[5])*int(b[3])
                print(f"customer:{b[1]}")
                print(f"Phone:{b[2]}")
                print(f"Room:{b[4]}")
                print(f"Days:{b[3]}")
                print(f"Price/Day:{b[5]}")
                print("----------------------")
                print(f"Total: {t}EGP")
                found = False
                break
            else:
                print("room not found!")
               
    elif u_c=="7" or u_c=="exit":
        print(" -----GOOD BYE----- ")
        break
    else:
        print("not found in option!")