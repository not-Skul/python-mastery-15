password = input("please enter password: ")

def check_password(psd:str):
    if(len(psd)<8):return "length is too short"
    elif (not psd.isalnum()): return "use special characters"
    elif (psd.islower()): return "use uppercase chars"
    elif (psd.isdigit()):return "use digits"
    else: return "your password is fine"

print(check_password(password))

