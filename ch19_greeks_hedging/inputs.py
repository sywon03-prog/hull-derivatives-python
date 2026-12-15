#입력값
def get_inputs(**defaults) :
    values = {}
    for name, default in defaults.items() :
        text = input(f"{name} [{default:g}] : ")
        if text == "" :
            values[name] = default
        else :
            try :
                values[name] = int(text)
            except ValueError :
                values[name] = float(text)
    return values
