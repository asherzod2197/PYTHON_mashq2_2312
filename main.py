print("Eng ko'p takrorlangan so'zni topish dasturi")

matn = input("Matnni kiriting: ").strip()


if not matn:
    print("Matn kiritilmadi!")
else:
    import string
    matn = matn.lower()
    for belgi in string.punctuation:
        matn = matn.replace(belgi, " ")
    
    sozlar = matn.split()
    
    if not sozlar:
        print("Matnda so'z topilmadi!")
    else:
        sana = {}
        for soz in sozlar:
            if soz in sana:
                sana[soz] += 1
            else:
                sana[soz] = 1
        
        eng_kop_soz = ""
        eng_kop_soni = 0
        
        for soz, soni in sana.items():
            if soni > eng_kop_soni:
                eng_kop_soni = soni
                eng_kop_soz = soz
        
        print(f"Eng ko'p takrorlangan so'z: {eng_kop_soz}")
        print(f"Takrorlanish soni: {eng_kop_soni}")
