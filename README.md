# Hakola Password Generator

Kevyt, tumman teeman Windows-työpöytäsovellus kryptografisesti turvallisten salasanojen luomiseen (`customtkinter` + `secrets`).

## Ominaisuudet

* **Turvallinen arvonta:** Käyttää Pythonin `secrets`-moduulia merkkien valintaan ja sekoittamiseen.
* **Pituuden säätö:** Liukukytkin salasanan pituudelle (6–64 merkkiä).
* **Merkkivalinnat:** Isot kirjaimet (`A-Z`), pienet kirjaimet (`a-z`), numerot (`0-9`), erikoismerkit (`!@#$%^&*()-_=+[]{}:,.?`) sekä mahdollisuus jättää helposti sekoittuvat merkit (`0`, `O`, `o`, `1`, `l`, `I`) pois.
* **Usean salasanan generointi:** Luo kerralla `1`, `5` tai `10` vaihtoehtoa. Klikkaamalla listan riviä saat sen siirrettyä ylimmäksi kopioitavaksi, tai voit kopioida kaikki kerralla.
* **Vahvuusmittari:** Arvioi salasanan entropian bitteinä pituuden ja merkkivalikoiman perusteella.
* **Piilotus ja kopiointi:** Pääsalasanan voi piilottaa (`*`) tai näyttää ja kopioida yhdellä klikkauksella leikepöydälle.

## Käyttö

### Valmis Windows-sovellus (`.exe`)
Lataa valmis `HakolaPasswordGenerator.exe` tämän repositorion **Releases**-osiosta ja käynnistä se kaksoisklikkaamalla – Python-asennusta ei tarvita.

### Ajo Pythonista
Varmista, että `customtkinter` on asennettuna, ja käynnistä:

```bash
python passwordgenerator.py
