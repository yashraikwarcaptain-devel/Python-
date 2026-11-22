def http(status):
    match status:
        case 100:
            return "ok"
        case 200:
            return "not found"
        case 300:
            return "mine bad"
        case 400:
            return "your bad"
status=int(input("write a no."))
print(http(status))        
        