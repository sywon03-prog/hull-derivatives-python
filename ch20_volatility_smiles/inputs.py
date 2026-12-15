#입력값을 받는 함수. 엔터만 치면 대괄호 안의 기본값을 사용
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
