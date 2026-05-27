name = input("Nhap ten benh nhan: ")
date = int(input("Nhap nam sinh: "))
days_sick = int(input("So ngay bi benh: "))
body_temp = float(input("Nhiet do co the: "))
cost = float(input("Chi phi kham: "))

if name == "":
    print("Ten ko duoc de trong")
elif date <1900 or date >2026:
    print("nam sinh khong hop le")
elif days_sick < 0:
    print("Ngay bi om ko lop le")
elif body_temp <30 and body_temp> 45:
    print("Nhiet do co the ko hop le")
elif cost <=0:
    print("Chi phi ko hop le")
else: 
    age = 2026 - date
    side_cost = cost * 0.1
    total_cost = cost + side_cost 
    cost_tier = "cao" if total_cost > 500000 else "thap"
    status = ""
    if body_temp > 38 and days_sick > 3:
        status = "Nguy hiem"
    elif body_temp > 38:
        status = "sot cao"
    elif body_temp >37.5:
        status = "sot nhe"
    else:
        status = "Binh thuong"
    
    priority = ""
    if status == "Nguy hiem":
        if age > 60:
            priority = "Cap cuu"
        else:
            priority = "Uu tien cao"
    else: 
        priority = "binh thuong"
    infomation = f"""
    -----KET QUA-----
    Ten: {name}
    tuoi: {age}
    Nhiet do: {body_temp}
    So ngay benh: {days_sick}
        
    Tinh trang: {status}
    Muc do uu tien: {priority}
        
    tong chi phi: {total_cost}
    Muc chi phi: {cost_tier}
    """
    print(infomation)