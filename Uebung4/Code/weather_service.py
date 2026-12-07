"""
Implementierung: Weather-API Service
====================================

TODO: Team A - Implementiert get_weather_category() hier!

Die Funktion soll:
1. Weather-API aufrufen (in Tests gemockt)
2. Temperatur extrahieren
3. Kategorie zurückgeben

Hinweise:
- Nutzt requests.get() für API-Aufrufe
- API-URL: https://api.weather.com/current?city={city}
- Response-Format: {"temperature": 20}
- Startet mit minimalster Implementierung!
"""

import requests


def categorize_temperature(temperature: int | float) -> str:
    if temperature < 0:
        return "frostgefahr"
    if temperature <= 10:
        return "kalt"
    if temperature <= 15:
        return "kühl"
    if temperature <= 24:
        return "angenehm"
    if temperature <= 30:
        return "warm"
    return "heiß"


def get_weather_category(city: str) -> str:
    """
    Ruft Weather-API auf und gibt Temperatur-Kategorie zurück
    
    Args:
        city: Stadt, für die das Wetter abgefragt wird
        
    Returns:
        Temperatur-Kategorie als String:
        - "frostgefahr" (< 0°C)
        - "kalt" (0-10°C)
        - "kühl" (11-15°C)
        - "angenehm" (16-24°C)
        - "warm" (25-30°C)
        - "heiß" (> 30°C)
    """
    url = f"https://api.weather.com/current?city={city}"
    response = requests.get(url, timeout=5)
    response.raise_for_status()

    data = response.json()
    temperature = data.get("temperature")
    if isinstance(temperature, bool) or not isinstance(temperature, (int, float)):
        raise ValueError("Ungültige Temperatur")

    return categorize_temperature(temperature)
