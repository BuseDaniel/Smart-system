Daniël Busé  
Emre Aykul  
Ammar Alakel  
Dima Alakel

## EcoSmartHome

EcoSmartHome is een dashboard voor een slim huis. Met het dashboard kan de gebruiker de verlichting bekijken en bedienen.

Het dashboard toont ook de eerste voorspelde buitentemperatuur uit `weather.json`. De weergegevens komen van Open-Meteo. Met de knop 'Toon dagoverzicht' zie je de laagste en hoogste voorspelde buitentemperatuur uit de weergegevens.

## Applicatie starten

1. Open het project `Smart-system` in PyCharm.
2. Controleer of `weather.json` naast `main.py` staat.
3. Open `main.py` en kies **Run 'main'**.
4. Klik op **Bekijk verlichting** om de verlichting te bekijken en te bedienen.
5. Klik op **Bekijk weer** en daarna op **Toon dagoverzicht** om de laagste en hoogste voorspelde buitentemperatuur te zien.

## SD – Software Development

Voor het SD-onderdeel heb ik gewerkt aan de GUI met Python en Tkinter.

In de GUI kan de gebruiker vijf bestaande lampen apart aan- en uitzetten. Ook kan de gebruiker nieuwe kamers en lampen toevoegen.

De gebruiker kan lampen per kamer bekijken en alle lampen in een kamer tegelijk aan- of uitzetten. De lampstatus wordt op de verschillende schermen bijgewerkt.

### Verbeteringen SD

Ik heb de volgende onderdelen toegevoegd en verbeterd:

- Terugknoppen onder de titels van de schermen geplaatst.
- De lampstatus van lamp 1 tot en met 5 wordt automatisch bijgewerkt in het groepsoverzicht.
- Dubbele kamers worden voorkomen, ook bij Woonkamer, Slaapkamer en Keuken.
- Nieuwe lampen worden automatisch toegevoegd aan het groepsoverzicht als de kamer al is gekozen.
- Nieuwe lampen kunnen worden toegevoegd aan bestaande en nieuwe kamers.

### Testen SD

Ik heb de GUI handmatig getest.

- Lamp 1 tot en met 5 aan- en uitzetten en de status in het groepsoverzicht controleren: geslaagd.
- Een nieuwe kamer toevoegen en controleren of dezelfde kamer niet twee keer wordt toegevoegd: geslaagd.
- Nieuwe lampen toevoegen aan een bestaande kamer: geslaagd.
- Controleren of een nieuwe lamp automatisch in het groepsoverzicht verschijnt: geslaagd.
- Alle lampen van Woonkamer tegelijk aan- en uitzetten: geslaagd.
- Controleren of de lampstatus ook in Alle lampen klopt: geslaagd.
- Controleren of Lamp 3 in Slaapkamer aan blijft wanneer de lampen van Woonkamer worden uitgezet: geslaagd.
- Controleren of lege invoer en onbekende kamers niet worden toegevoegd: geslaagd.
- De weergegevens uit `weather.json` bekijken: geslaagd.

Alle hierboven genoemde tests zijn geslaagd.

### Huidige versie

De verlichting wordt op dit moment in de GUI gesimuleerd. Nieuwe kamers, lampen en wijzigingen worden nog niet opgeslagen als de applicatie wordt afgesloten.