from tkinter import *
import json

weather_file = open("weather.json")
weather_data = json.load(weather_file)
weather_file.close()

temperaturen = weather_data["hourly"]["temperature_2m"]


def toon_dagoverzicht():
    if overzicht["text"] == "":
        laagste = min(temperaturen)
        hoogste = max(temperaturen)
        overzicht["text"] = f"Laagste: {laagste} °C | Hoogste: {hoogste} °C"
    else:
        overzicht["text"] = ""

root = Tk()
root.title("EcoSmartHome")
root.geometry("1000x800")
homeframe = Frame(master=root, background="#FAF9F6")
homeframe.pack(fill="both", expand=True)

titel = Label(master=homeframe, text="EcoSmartHome", font=("Arial", 22, "bold"), background="#FAF9F6")
titel.pack(anchor="w", padx=20, pady=20)

home_titel = Label(master=homeframe, text="Overzicht", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 16, "bold"))
home_titel.pack(anchor="w", padx=20)

verlichting_vak = Frame(master=homeframe, background="white")
verlichting_vak.pack(fill="x", padx=20, pady=15)

verlichting_tekst = Label(master=verlichting_vak, text="Verlichting", background="white", foreground="#284B43", font=("Arial", 16, "bold"))
verlichting_tekst.pack(anchor="w", padx=15, pady=15)

lamp_info = Label(master=verlichting_vak, text="Woonkamer - 2 lampen", background="white", foreground="dark slate gray", font=("Arial", 12))
lamp_info.pack(anchor="w", padx=15, pady=5)

lamp_status = Label(master=verlichting_vak, text="Lamp 1: Uit", background="white", foreground="dark slate gray", font=("Arial", 12))
lamp_status.pack(anchor="w", padx=15, pady=5)

lamp2_status = Label(master=verlichting_vak, text="Lamp 2: Uit", background="white", foreground="dark slate gray", font=("Arial", 12))
lamp2_status.pack(anchor="w", padx=15, pady=5)

lamp3_status = Label(master=verlichting_vak, text="Slaapkamer - Lamp 3: Uit", background="white", foreground="dark slate gray", font=("Arial", 12))
lamp3_status.pack(anchor="w", padx=15, pady=5)

lamp4_status = Label(master=verlichting_vak, text="Keuken - Lamp 4: Uit", background="white", foreground="dark slate gray", font=("Arial", 12))
lamp4_status.pack(anchor="w", padx=15, pady=5)

lamp5_status = Label(master=verlichting_vak, text="Keuken - Lamp 5: Uit", background="white", foreground="dark slate gray", font=("Arial", 12))
lamp5_status.pack(anchor="w", padx=15, pady=5)

weerframe = Frame(master=root, background= "#FAF9F6")
verlichtingframe = Frame(master=root, background="#FAF9F6")
alle_lampen_frame = Frame(master=root, background="#FAF9F6")

verlichting_titel = Label(master=verlichtingframe, text="Verlichting", background= "#FAF9F6", foreground="dark slate gray", font=("Arial", 22, "bold"))
verlichting_titel.pack(anchor="w", padx=20, pady=20)

alle_lampen_titel = Label(master=alle_lampen_frame, text="Alle lampen", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 22, "bold"))
alle_lampen_titel.pack(anchor="w", padx=20, pady=20)

lamp1 = Label(master=alle_lampen_frame, text="Woonkamer - Lamp 1: Uit", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 13))
lamp1.pack(anchor="w", padx=20, pady=10)

lamp2 = Label(master=alle_lampen_frame, text="Woonkamer - Lamp 2: Uit", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 13))
lamp2.pack(anchor="w", padx=20, pady=10)

lamp3 = Label(master=alle_lampen_frame, text="Slaapkamer - Lamp 3: Uit", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 13))
lamp3.pack(anchor="w", padx=20, pady=10)

lamp4 = Label(master=alle_lampen_frame, text="Keuken - Lamp 4: Uit", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 13))
lamp4.pack(anchor="w", padx=20, pady=10)

lamp5 = Label(master=alle_lampen_frame, text="Keuken - Lamp 5: Uit", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 13))
lamp5.pack(anchor="w", padx=20, pady=10)

def verander_lamp():
    if lamp1["text"] == "Woonkamer - Lamp 1: Uit":
        lamp1["text"] = "Woonkamer - Lamp 1: Aan"
        lamp_status["text"] = "Lamp 1: Aan"
        verander_knop["text"] = "Zet lamp 1 uit"
    else:
        lamp1["text"] = "Woonkamer - Lamp 1: Uit"
        lamp_status["text"] = "Lamp 1: Uit"
        verander_knop["text"] = "Zet lamp 1 aan"

verander_knop = Button(master=alle_lampen_frame, text="Zet lamp 1 aan", command=verander_lamp, background="#284B43", foreground="white",font=("Arial", 12, "bold"))
verander_knop.pack(anchor="w", padx=20, pady=10)

def verander_lamp2():
    if lamp2["text"] == "Woonkamer - Lamp 2: Uit":
        lamp2["text"] = "Woonkamer - Lamp 2: Aan"
        lamp2_status["text"] = "Lamp 2: Aan"
        verander_knop2["text"] = "Zet lamp 2 uit"
    else:
        lamp2["text"] = "Woonkamer - Lamp 2: Uit"
        lamp2_status["text"] = "Lamp 2: Uit"
        verander_knop2["text"] = "Zet lamp 2 aan"

verander_knop2 = Button(master=alle_lampen_frame, text="Zet lamp 2 aan", command=verander_lamp2, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
verander_knop2.pack(anchor="w", padx=20, pady=10)

def verander_lamp3():
    if lamp3["text"] == "Slaapkamer - Lamp 3: Uit":
        lamp3["text"] = "Slaapkamer - Lamp 3: Aan"
        lamp3_status["text"] = "Slaapkamer - Lamp 3: Aan"
        verander_knop3["text"] = "Zet lamp 3 uit"
    else:
        lamp3["text"] = "Slaapkamer - Lamp 3: Uit"
        lamp3_status["text"] = "Slaapkamer - Lamp 3: Uit"
        verander_knop3["text"] = "Zet lamp 3 aan"

verander_knop3 = Button(master=alle_lampen_frame, text="Zet lamp 3 aan", command=verander_lamp3, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
verander_knop3.pack(anchor="w", padx=20, pady=10)

def verander_lamp4():
    if lamp4["text"] == "Keuken - Lamp 4: Uit":
        lamp4["text"] = "Keuken - Lamp 4: Aan"
        lamp4_status["text"] = "Keuken - Lamp 4: Aan"
        verander_knop4["text"] = "Zet lamp 4 uit"
    else:
        lamp4["text"] = "Keuken - Lamp 4: Uit"
        lamp4_status["text"] = "Keuken - Lamp 4: Uit"
        verander_knop4["text"] = "Zet lamp 4 aan"

verander_knop4 = Button(master=alle_lampen_frame, text="Zet lamp 4 aan", command=verander_lamp4, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
verander_knop4.pack(anchor="w", padx=20, pady=10)

def verander_lamp5():
    if lamp5["text"] == "Keuken - Lamp 5: Uit":
        lamp5["text"] = "Keuken - Lamp 5: Aan"
        lamp5_status["text"] = "Keuken - Lamp 5: Aan"
        verander_knop5["text"] = "Zet lamp 5 uit"
    else:
        lamp5["text"] = "Keuken - Lamp 5: Uit"
        lamp5_status["text"] = "Keuken - Lamp 5: Uit"
        verander_knop5["text"] = "Zet lamp 5 aan"

verander_knop5 = Button(master=alle_lampen_frame, text="Zet lamp 5 aan", command=verander_lamp5, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
verander_knop5.pack(anchor="w", padx=20, pady=10)

def toon_weer():
    homeframe.pack_forget()
    weerframe.pack(fill="both", expand=True)

def toon_alle_lampen():
    verlichtingframe.pack_forget()
    alle_lampen_frame.pack(fill="both", expand=True)

alle_lampen_knop = Button(master=verlichtingframe, text="Alle lampen", command=toon_alle_lampen, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
alle_lampen_knop.pack(anchor="w", padx=20, pady=10)

weer_vak = Frame(master=homeframe, background="white")
weer_vak.pack(fill="x", padx=20, pady=10, ipady=15)

def terug_naar_verlichting():
    alle_lampen_frame.pack_forget()
    verlichtingframe.pack(fill="both", expand=True)

alle_lampen_terug_knop = Button(master=alle_lampen_frame, text="Terug naar Verlichting", command=terug_naar_verlichting, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
alle_lampen_terug_knop.pack(anchor="w", padx=20, pady=10)

def toon_verlichting():
    homeframe.pack_forget()
    verlichtingframe.pack(fill="both", expand=True)

verlichting_knop = Button(master=verlichting_vak, text="Bekijk verlichting", command=toon_verlichting, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
verlichting_knop.pack(anchor="w", padx=15, pady=15)

weer_tekst = Label(master=weer_vak, text="Weer", background="white", foreground="#284B43", font=("Arial", 16, "bold"))
weer_tekst.pack(anchor="w", padx=15, pady=15)

weer_temperatuur = Label(master=weer_vak, text=f"Buitentemperatuur: {temperaturen[0]} °C", background="white", foreground="dark slate gray", font=("Arial", 12))
weer_temperatuur.pack(anchor="w", padx=15, pady=5)

weer_knop = Button(master=weer_vak, text="Bekijk weer", command=toon_weer, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
weer_knop.pack(anchor="w", padx=15, pady=15)

weer_titel = Label(master=weerframe, text="Weer", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 22, "bold"))
weer_titel.pack(anchor="w", padx=20, pady= 20)

knop = Button(master=weerframe, text="Toon dagoverzicht", command=toon_dagoverzicht, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
knop.pack(anchor="w", padx=20, pady=10)

overzicht = Label(master=weerframe, text="", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 14))
overzicht.pack(anchor="w", padx=20)

def toon_home():
    weerframe.pack_forget()
    verlichtingframe.pack_forget()
    homeframe.pack(fill="both", expand=True)

terug_knop = Button(master=weerframe, text="Terug naar Home", command=toon_home, background="#284B43", foreground="white",font=("Arial", 12, "bold"))
terug_knop.pack(anchor="w", padx=20, pady=10)

verlichting_terug_knop = Button(master=verlichtingframe, text="Terug naar Home", command=toon_home, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
verlichting_terug_knop.pack(anchor="w", padx=20, pady=10)

root.mainloop()
