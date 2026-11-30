month = input("Mata in en månad: ")
match month.lower():
    case  "december" | "januari" | "februari":
        print("vinter")
    case "mars" | "april" | "maj":
        print("vår")
    case "juni" | "juli" | "augusti": 
        print("sommar")
    case "september" | "oktober" | "november":
        print("Höst")
    case _:
        print("Ogiltig inmatning")

