from tkinter import *
import json

weather_file = open("weather.json")
weather_data = json.load(weather_file)
weather_file.close()

temperaturen = weather_data["hourly"]["temperature_2m"]


def toon_dagoverzicht():
    if overzicht["text"] == "":
        laagste = temperaturen[0]
        hoogste = temperaturen[0]

        for temperatuur in temperaturen:
            if temperatuur < laagste:
                laagste = temperatuur

            if temperatuur > hoogste:
                hoogste = temperatuur

        overzicht["text"] = f"Laagste: {laagste} °C | Hoogste: {hoogste} °C"
    else:
        overzicht["text"] = ""


root = Tk()
root.title("EcoSmartHome")
root.geometry("1000x800")

lampen_status = {}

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

nieuwe_kamers = Label(master=verlichting_vak, text="Toegevoegde kamers:", background="white", foreground="dark slate gray", font=("Arial", 12))
nieuwe_kamers.pack(anchor="w", padx=15, pady=5)

nieuwe_lampen_home = Label(master=verlichting_vak, text="Toegevoegde lampen:", background="white", foreground="dark slate gray", font=("Arial", 12))
nieuwe_lampen_home.pack(anchor="w", padx=15, pady=5)

weerframe = Frame(master=root, background="#FAF9F6")
verlichtingframe = Frame(master=root, background="#FAF9F6")
alle_lampen_frame = Frame(master=root, background="#FAF9F6")
kamer_toevoegen_frame = Frame(master=root, background="#FAF9F6")
groep_lampen_frame = Frame(master=root, background="#FAF9F6")

verlichting_titel = Label(master=verlichtingframe, text="Verlichting", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 22, "bold"))
verlichting_titel.pack(anchor="w", padx=20, pady=20)

alle_lampen_titel = Label(master=alle_lampen_frame, text="Alle lampen", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 22, "bold"))
alle_lampen_titel.pack(anchor="w", padx=20, pady=20)

groep_lampen_titel = Label(master=groep_lampen_frame, text="Groep lampen bekijken", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 22, "bold"))
groep_lampen_titel.pack(anchor="w", padx=20, pady=20)

def terug_van_groep_lampen():
    groep_lampen_frame.pack_forget()
    verlichtingframe.pack(fill="both", expand=True)


groep_terug_knop = Button(master=groep_lampen_frame, text="Terug naar Verlichting", command=terug_van_groep_lampen, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
groep_terug_knop.pack(anchor="w", padx=20, pady=10)

gekozen_kamer = Label(master=groep_lampen_frame, text="Gekozen kamer: Geen", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 13))
gekozen_kamer.pack(anchor="w", padx=20, pady=10)

groep_kamer_label = Label(master=groep_lampen_frame, text="Naam van de kamer:", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 13))
groep_kamer_label.pack(anchor="w", padx=20, pady=5)

groep_kamer_naam = Entry(master=groep_lampen_frame, font=("Arial", 13))
groep_kamer_naam.pack(anchor="w", padx=20, pady=10)

groep_lampen_overzicht = Label(master=groep_lampen_frame, text="", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 13))
groep_lampen_overzicht.pack(anchor="w", padx=20, pady=10)

groep_bediening_frame =Frame(master=groep_lampen_frame, background="#FAF9F6")
groep_bediening_frame.pack(anchor="w", padx=20, pady=10)

def zet_groep_aan():
    kamer = gekozen_kamer["text"].replace("Gekozen kamer: ", "").strip().lower()

    if kamer == "woonkamer":
        if lamp1["text"] == "Woonkamer - Lamp 1: Uit":
            verander_lamp()
        if lamp2["text"] == "Woonkamer - Lamp 2: Uit":
            verander_lamp2()

    if kamer == "slaapkamer":
        if lamp3["text"] == "Slaapkamer - Lamp 3: Uit":
            verander_lamp3()

    if kamer == "keuken":
        if lamp4["text"] == "Keuken - Lamp 4: Uit":
            verander_lamp4()
        if lamp5["text"] == "Keuken - Lamp 5: Uit":
            verander_lamp5()

    for naam in lampen_status:
        if naam.lower().split(" - ")[0] == kamer:
            if lampen_status[naam] == "Uit":
                lampen_status[naam] = "Aan"

                oude_tekst = naam + ": Uit"
                nieuwe_tekst = naam + ": Aan"

                nieuwe_lampen["text"] = nieuwe_lampen["text"].replace(oude_tekst, nieuwe_tekst)
                toegevoegde_lampen["text"] = toegevoegde_lampen["text"].replace(oude_tekst, nieuwe_tekst)
                nieuwe_lampen_home["text"] = nieuwe_lampen_home["text"].replace(oude_tekst, nieuwe_tekst)

    groep_lampen_overzicht["text"] = ""

    if kamer == "woonkamer":
        groep_lampen_overzicht["text"] = lamp1["text"] + "\n" + lamp2["text"]

    if kamer == "slaapkamer":
        groep_lampen_overzicht["text"] = lamp3["text"]

    if kamer == "keuken":
        groep_lampen_overzicht["text"] = lamp4["text"] + "\n" + lamp5["text"]

    for naam in lampen_status:
        if naam.lower().split(" - ")[0] == kamer:
            groep_lampen_overzicht["text"] = groep_lampen_overzicht["text"] + "\n" + naam + ": " + lampen_status[naam]


groep_aan_knop = Button(master=groep_bediening_frame, text="Zet groep aan", command=zet_groep_aan, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
groep_aan_knop.pack(side=LEFT)

def zet_groep_uit():
    kamer = gekozen_kamer["text"].replace("Gekozen kamer: ", "").strip().lower()

    if kamer == "woonkamer":
        if lamp1["text"] == "Woonkamer - Lamp 1: Aan":
            verander_lamp()
        if lamp2["text"] == "Woonkamer - Lamp 2: Aan":
            verander_lamp2()

    if kamer == "slaapkamer":
        if lamp3["text"] == "Slaapkamer - Lamp 3: Aan":
            verander_lamp3()

    if kamer == "keuken":
        if lamp4["text"] == "Keuken - Lamp 4: Aan":
            verander_lamp4()
        if lamp5["text"] == "Keuken - Lamp 5: Aan":
            verander_lamp5()

    for naam in lampen_status:
        if naam.lower().split(" - ")[0] == kamer:
            if lampen_status[naam] == "Aan":
                lampen_status[naam] = "Uit"

                oude_tekst = naam + ": Aan"
                nieuwe_tekst = naam + ": Uit"

                nieuwe_lampen["text"] = nieuwe_lampen["text"].replace(oude_tekst, nieuwe_tekst)
                toegevoegde_lampen["text"] = toegevoegde_lampen["text"].replace(oude_tekst, nieuwe_tekst)
                nieuwe_lampen_home["text"] = nieuwe_lampen_home["text"].replace(oude_tekst, nieuwe_tekst)

    groep_lampen_overzicht["text"] = ""

    if kamer == "woonkamer":
        groep_lampen_overzicht["text"] = lamp1["text"] + "\n" + lamp2["text"]

    if kamer == "slaapkamer":
        groep_lampen_overzicht["text"] = lamp3["text"]

    if kamer == "keuken":
        groep_lampen_overzicht["text"] = lamp4["text"] + "\n" + lamp5["text"]

    for naam in lampen_status:
        if naam.lower().split(" - ")[0] == kamer:
            groep_lampen_overzicht["text"] = groep_lampen_overzicht["text"] + "\n" + naam + ": " + lampen_status[naam]


groep_uit_knop = Button(master=groep_bediening_frame, text="Zet groep uit", command=zet_groep_uit, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
groep_uit_knop.pack(side=LEFT, padx=10)


def bekijk_groep_lampen():
    kamer = groep_kamer_naam.get().strip().lower()
    kamers = kamers_overzicht["text"].lower().split("\n")

    if kamer == "woonkamer" or kamer == "slaapkamer" or kamer == "keuken" or kamer in kamers:
        gekozen_kamer["text"] = "Gekozen kamer: " + groep_kamer_naam.get().strip()
    else:
        gekozen_kamer["text"] = "Kamer niet gevonden"
        kamer = ""
    groep_lampen_overzicht["text"] = ""

    if kamer == "woonkamer":
        groep_lampen_overzicht["text"] = lamp1["text"] + "\n" + lamp2["text"]
    elif kamer == "slaapkamer":
        groep_lampen_overzicht["text"] = lamp3["text"]
    elif kamer == "keuken":
        groep_lampen_overzicht["text"] = lamp4["text"] + "\n" + lamp5["text"]

    for naam in lampen_status:
        if naam.lower().split(" - ")[0] == kamer:
            groep_lampen_overzicht["text"] = groep_lampen_overzicht["text"] + "\n" + naam + ": " + lampen_status[naam]

def kies_woonkamer():
    gekozen_kamer["text"] = "Gekozen kamer: Woonkamer"
    groep_lampen_overzicht["text"] = lamp1["text"] + "\n" + lamp2["text"]

    for naam in lampen_status:
        if naam.lower().split(" - ")[0] == "woonkamer":
            groep_lampen_overzicht["text"] = groep_lampen_overzicht["text"] + "\n" + naam + ": " + lampen_status[naam]


woonkamer_knop = Button(master=groep_lampen_frame, text="Woonkamer", command=kies_woonkamer, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
woonkamer_knop.pack(anchor="w", padx=20, pady=10)

def kies_slaapkamer():
    gekozen_kamer["text"] = "Gekozen kamer: Slaapkamer"
    groep_lampen_overzicht["text"] = lamp3["text"]

    for naam in lampen_status:
        if naam.lower().split(" - ")[0] == "slaapkamer":
            groep_lampen_overzicht["text"] = groep_lampen_overzicht["text"] + "\n" + naam + ": " + lampen_status[naam]


slaapkamer_knop = Button(master=groep_lampen_frame, text="Slaapkamer", command=kies_slaapkamer, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
slaapkamer_knop.pack(anchor="w", padx=20, pady=10)


def kies_keuken():
    gekozen_kamer["text"] = "Gekozen kamer: Keuken"
    groep_lampen_overzicht["text"] = lamp4["text"] + "\n" + lamp5["text"]

    for naam in lampen_status:
        if naam.lower().split(" - ")[0] == "keuken":
            groep_lampen_overzicht["text"] = groep_lampen_overzicht["text"] + "\n" + naam + ": " + lampen_status[naam]


keuken_knop = Button(master=groep_lampen_frame, text="Keuken", command=kies_keuken, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
keuken_knop.pack(anchor="w", padx=20, pady=10)

groep_bekijk_knop = Button(master=groep_lampen_frame, text="Bekijk lampen", command=bekijk_groep_lampen, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
groep_bekijk_knop.pack(anchor="w", padx=20, pady=10)

def terug_naar_verlichting():
    alle_lampen_frame.pack_forget()
    verlichtingframe.pack(fill="both", expand=True)


alle_lampen_terug_knop = Button(master=alle_lampen_frame, text="Terug naar Verlichting", command=terug_naar_verlichting, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
alle_lampen_terug_knop.pack(anchor="w", padx=20, pady=10)

lamp1_rij = Frame(master=alle_lampen_frame, background="#FAF9F6")
lamp1_rij.pack(fill="x", padx=20, pady=10)

lamp1 = Label(master=lamp1_rij, text="Woonkamer - Lamp 1: Uit", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 13))
lamp1.pack(side=LEFT)

lamp2_rij = Frame(master=alle_lampen_frame, background="#FAF9F6")
lamp2_rij.pack(fill="x", padx=20, pady=10)

lamp2 = Label(master=lamp2_rij, text="Woonkamer - Lamp 2: Uit", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 13))
lamp2.pack(side=LEFT)

lamp3_rij = Frame(master=alle_lampen_frame, background="#FAF9F6")
lamp3_rij.pack(fill="x", padx=20, pady=10)

lamp3 = Label(master=lamp3_rij, text="Slaapkamer - Lamp 3: Uit", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 13))
lamp3.pack(side=LEFT)

lamp4_rij = Frame(master=alle_lampen_frame, background="#FAF9F6")
lamp4_rij.pack(fill="x", padx=20, pady=10)

lamp4 = Label(master=lamp4_rij, text="Keuken - Lamp 4: Uit", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 13))
lamp4.pack(side=LEFT)

lamp5_rij = Frame(master=alle_lampen_frame, background="#FAF9F6")
lamp5_rij.pack(fill="x", padx=20, pady=10)

lamp5 = Label(master=lamp5_rij, text="Keuken - Lamp 5: Uit", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 13))
lamp5.pack(side=LEFT)

nieuwe_lampen = Label(master=alle_lampen_frame, text="Toegevoegde lampen:", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 13))
nieuwe_lampen.pack(anchor="w", padx=20, pady=10)

lamp_bediening_rij = Frame(master=alle_lampen_frame, background="#FAF9F6")
lamp_bediening_rij.pack(fill="x", padx=20, pady=10)

lamp_kiezen = Entry(master=lamp_bediening_rij, font=("Arial", 13))
lamp_kiezen.pack(side=LEFT)

def verander_nieuwe_lamp():
    ingevoerd = lamp_kiezen.get().strip()

    for naam in lampen_status:
        if naam.replace(" ", "").lower() == ingevoerd.replace(" ", "").lower():
            if lampen_status[naam] == "Uit":
                lampen_status[naam] = "Aan"
                oude_tekst = naam + ": Uit"
                nieuwe_tekst = naam + ": Aan"
            else:
                lampen_status[naam] = "Uit"
                oude_tekst = naam + ": Aan"
                nieuwe_tekst = naam + ": Uit"

            nieuwe_lampen["text"] = nieuwe_lampen["text"].replace(oude_tekst, nieuwe_tekst)
            toegevoegde_lampen["text"] = toegevoegde_lampen["text"].replace(oude_tekst, nieuwe_tekst)
            nieuwe_lampen_home["text"] = nieuwe_lampen_home["text"].replace(oude_tekst, nieuwe_tekst)
            groep_lampen_overzicht["text"] = groep_lampen_overzicht["text"].replace(oude_tekst, nieuwe_tekst)

nieuwe_lamp_knop = Button(master=lamp_bediening_rij, text="Verander lamp", command=verander_nieuwe_lamp, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
nieuwe_lamp_knop.pack(side=RIGHT, padx=10)

def verander_lamp():
    if lamp1["text"] == "Woonkamer - Lamp 1: Uit":
        lamp1["text"] = "Woonkamer - Lamp 1: Aan"
        lamp_status["text"] = "Lamp 1: Aan"
        verander_knop["text"] = "Zet lamp 1 uit"
    else:
        lamp1["text"] = "Woonkamer - Lamp 1: Uit"
        lamp_status["text"] = "Lamp 1: Uit"
        verander_knop["text"] = "Zet lamp 1 aan"

    if gekozen_kamer["text"].lower() == "gekozen kamer: woonkamer":
        groep_lampen_overzicht["text"] = groep_lampen_overzicht["text"].replace("Woonkamer - Lamp 1: Uit", lamp1["text"]).replace("Woonkamer - Lamp 1: Aan", lamp1["text"])


verander_knop = Button(master=lamp1_rij, text="Zet lamp 1 aan", command=verander_lamp, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
verander_knop.pack(side=RIGHT, padx=10)



def verander_lamp2():
    if lamp2["text"] == "Woonkamer - Lamp 2: Uit":
        lamp2["text"] = "Woonkamer - Lamp 2: Aan"
        lamp2_status["text"] = "Lamp 2: Aan"
        verander_knop2["text"] = "Zet lamp 2 uit"
    else:
        lamp2["text"] = "Woonkamer - Lamp 2: Uit"
        lamp2_status["text"] = "Lamp 2: Uit"
        verander_knop2["text"] = "Zet lamp 2 aan"

    if gekozen_kamer["text"].lower() == "gekozen kamer: woonkamer":
        groep_lampen_overzicht["text"] = groep_lampen_overzicht["text"].replace("Woonkamer - Lamp 2: Uit", lamp2["text"]).replace("Woonkamer - Lamp 2: Aan", lamp2["text"])

verander_knop2 = Button(master=lamp2_rij, text="Zet lamp 2 aan", command=verander_lamp2, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
verander_knop2.pack(side=RIGHT, padx=10)


def verander_lamp3():
    if lamp3["text"] == "Slaapkamer - Lamp 3: Uit":
        lamp3["text"] = "Slaapkamer - Lamp 3: Aan"
        lamp3_status["text"] = "Slaapkamer - Lamp 3: Aan"
        verander_knop3["text"] = "Zet lamp 3 uit"
    else:
        lamp3["text"] = "Slaapkamer - Lamp 3: Uit"
        lamp3_status["text"] = "Slaapkamer - Lamp 3: Uit"
        verander_knop3["text"] = "Zet lamp 3 aan"

    if gekozen_kamer["text"].lower() == "gekozen kamer: slaapkamer":
        groep_lampen_overzicht["text"] = groep_lampen_overzicht["text"].replace("Slaapkamer - Lamp 3: Uit", lamp3["text"]).replace("Slaapkamer - Lamp 3: Aan", lamp3["text"])

verander_knop3 = Button(master=lamp3_rij, text="Zet lamp 3 aan", command=verander_lamp3, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
verander_knop3.pack(side=RIGHT, padx=10)


def verander_lamp4():
    if lamp4["text"] == "Keuken - Lamp 4: Uit":
        lamp4["text"] = "Keuken - Lamp 4: Aan"
        lamp4_status["text"] = "Keuken - Lamp 4: Aan"
        verander_knop4["text"] = "Zet lamp 4 uit"
    else:
        lamp4["text"] = "Keuken - Lamp 4: Uit"
        lamp4_status["text"] = "Keuken - Lamp 4: Uit"
        verander_knop4["text"] = "Zet lamp 4 aan"

    if gekozen_kamer["text"].lower() == "gekozen kamer: keuken":
        groep_lampen_overzicht["text"] = groep_lampen_overzicht["text"].replace("Keuken - Lamp 4: Uit", lamp4["text"]).replace("Keuken - Lamp 4: Aan", lamp4["text"])

verander_knop4 = Button(master=lamp4_rij, text="Zet lamp 4 aan", command=verander_lamp4, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
verander_knop4.pack(side=RIGHT, padx=10)


def verander_lamp5():
    if lamp5["text"] == "Keuken - Lamp 5: Uit":
        lamp5["text"] = "Keuken - Lamp 5: Aan"
        lamp5_status["text"] = "Keuken - Lamp 5: Aan"
        verander_knop5["text"] = "Zet lamp 5 uit"
    else:
        lamp5["text"] = "Keuken - Lamp 5: Uit"
        lamp5_status["text"] = "Keuken - Lamp 5: Uit"
        verander_knop5["text"] = "Zet lamp 5 aan"

    if gekozen_kamer["text"].lower() == "gekozen kamer: keuken":
        groep_lampen_overzicht["text"] = groep_lampen_overzicht["text"].replace("Keuken - Lamp 5: Uit", lamp5["text"]).replace("Keuken - Lamp 5: Aan", lamp5["text"])

verander_knop5 = Button(master=lamp5_rij, text="Zet lamp 5 aan", command=verander_lamp5, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
verander_knop5.pack(side=RIGHT, padx=10)


def toon_weer():
    homeframe.pack_forget()
    weerframe.pack(fill="both", expand=True)


def toon_alle_lampen():
    verlichtingframe.pack_forget()
    alle_lampen_frame.pack(fill="both", expand=True)


alle_lampen_knop = Button(master=verlichtingframe, text="Alle lampen", command=toon_alle_lampen, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
alle_lampen_knop.pack(anchor="w", padx=20, pady=10)

def toon_groep_lampen():
    verlichtingframe.pack_forget()
    groep_lampen_frame.pack(fill="both", expand=True)


groep_lampen_knop = Button(master=verlichtingframe, text="Groep lampen bekijken", command=toon_groep_lampen, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
groep_lampen_knop.pack(anchor="w", padx=20, pady=10)


def toon_kamer_toevoegen():
    verlichtingframe.pack_forget()
    kamer_toevoegen_frame.pack(fill="both", expand=True)


kamer_open_knop = Button(master=verlichtingframe, text="Kamer toevoegen", command=toon_kamer_toevoegen, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
kamer_open_knop.pack(anchor="w", padx=20, pady=10)

def toon_lamp_toevoegen():
    verlichtingframe.pack_forget()
    lamp_toevoegen_frame.pack(fill="both", expand=True)

lamp_open_knop = Button(master=verlichtingframe, text="Lamp toevoegen", command=toon_lamp_toevoegen, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
lamp_open_knop.pack(anchor="w", padx=20, pady=10)

weer_vak = Frame(master=homeframe, background="white")
weer_vak.pack(fill="x", padx=20, pady=10, ipady=15)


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
weer_titel.pack(anchor="w", padx=20, pady=20)

knop = Button(master=weerframe, text="Toon dagoverzicht", command=toon_dagoverzicht, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
knop.pack(anchor="w", padx=20, pady=10)

overzicht = Label(master=weerframe, text="", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 14))
overzicht.pack(anchor="w", padx=20)


def toon_home():
    weerframe.pack_forget()
    verlichtingframe.pack_forget()
    homeframe.pack(fill="both", expand=True)


terug_knop = Button(master=weerframe, text="Terug naar Home", command=toon_home, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
terug_knop.pack(anchor="w", padx=20, pady=10, before=knop)

verlichting_terug_knop = Button(master=verlichtingframe, text="Terug naar Home", command=toon_home, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
verlichting_terug_knop.pack(anchor="w", padx=20, pady=10, before=alle_lampen_knop)

kamer_toevoegen_titel = Label(master=kamer_toevoegen_frame, text="Kamer toevoegen", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 22, "bold"))
kamer_toevoegen_titel.pack(anchor="w", padx=20, pady=20)

kamer_naam = Entry(master=kamer_toevoegen_frame, font=("Arial", 13))
kamer_naam.pack(anchor="w", padx=20, pady=10)

kamers_overzicht = Label(master=kamer_toevoegen_frame, text="Toegevoegde kamers:", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 13))

def voeg_kamer_toe():
    naam = kamer_naam.get().strip()

    if naam != "" and naam.lower() not in ["woonkamer", "slaapkamer", "keuken"] and naam.lower() not in kamers_overzicht["text"].lower().split("\n"):
        kamers_overzicht["text"] = kamers_overzicht["text"] + "\n" + naam
        nieuwe_kamers["text"] = nieuwe_kamers["text"] + "\n" + naam
        groep_kamer_label["text"] = groep_kamer_label["text"] + "\n" + naam



kamer_toevoegen_knop = Button(master=kamer_toevoegen_frame, text="Kamer toevoegen", command=voeg_kamer_toe, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
kamer_toevoegen_knop.pack(anchor="w", padx=20, pady=10)

kamers_overzicht.pack(anchor="w", padx=20, pady=10)


def terug_van_kamer_toevoegen():
    kamer_toevoegen_frame.pack_forget()
    verlichtingframe.pack(fill="both", expand=True)


kamer_terug_knop = Button(master=kamer_toevoegen_frame, text="Terug naar Verlichting", command=terug_van_kamer_toevoegen, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
kamer_terug_knop.pack(anchor="w", padx=20, pady=10, before=kamer_naam)


lamp_toevoegen_frame = Frame(master=root, background="#FAF9F6")

lamp_toevoegen_titel = Label(master=lamp_toevoegen_frame, text="Lamp toevoegen", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 22, "bold"))
lamp_toevoegen_titel.pack(anchor="w", padx=20, pady=20)

kamer_label = Label(master=lamp_toevoegen_frame, text="Naam van de kamer:", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 13))
kamer_label.pack(anchor="w", padx=20, pady=5)

lamp_kamer_naam = Entry(master=lamp_toevoegen_frame, font=("Arial", 13))
lamp_kamer_naam.pack(anchor="w", padx=20, pady=10)

lamp_naam_label = Label(master=lamp_toevoegen_frame, text="Naam van de lamp:", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 13))
lamp_naam_label.pack(anchor="w", padx=20, pady=5)

lamp_naam = Entry(master=lamp_toevoegen_frame, font=("Arial", 13))
lamp_naam.pack(anchor="w", padx=20, pady=10)

toegevoegde_lampen = Label(master=lamp_toevoegen_frame, text="Toegevoegde lampen:", background="#FAF9F6", foreground="dark slate gray", font=("Arial", 13))

def voeg_lamp_toe():
    kamer = lamp_kamer_naam.get().strip()
    lamp = lamp_naam.get().strip()

    kamers = kamers_overzicht["text"].lower().split("\n")

    if kamer != "" and lamp != "":
        if kamer.lower() == "woonkamer" or kamer.lower() == "slaapkamer" or kamer.lower() == "keuken" or kamer.lower() in kamers:
            naam = kamer.lower() + " - " + lamp.lower().replace(" ", "")

            if naam not in lampen_status:
                lampen_status[naam] = "Uit"

                toegevoegde_lampen["text"] = toegevoegde_lampen["text"] + "\n" + naam + ": Uit"
                nieuwe_lampen["text"] = nieuwe_lampen["text"] + "\n" + naam + ": Uit"
                nieuwe_lampen_home["text"] = nieuwe_lampen_home["text"] + "\n" + naam + ": Uit"

                if gekozen_kamer["text"].lower() == "gekozen kamer: " + kamer.lower():
                    groep_lampen_overzicht["text"] += "\n" + naam + ": Uit"

lamp_toevoegen_knop = Button(master=lamp_toevoegen_frame, text="Lamp toevoegen", command=voeg_lamp_toe, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
lamp_toevoegen_knop.pack(anchor="w", padx=20, pady=10)

toegevoegde_lampen.pack(anchor="w", padx=20, pady=10)

def terug_van_lamp_toevoegen():
    lamp_toevoegen_frame.pack_forget()
    verlichtingframe.pack(fill="both", expand=True)

lamp_terug_knop = Button(master=lamp_toevoegen_frame, text="Terug naar Verlichting", command=terug_van_lamp_toevoegen, background="#284B43", foreground="white", font=("Arial", 12, "bold"))
lamp_terug_knop.pack(anchor="w", padx=20, pady=10, before=kamer_label)

root.mainloop()
