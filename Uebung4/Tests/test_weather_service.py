# TNSS
# NOVE

"""
TDD-Template für Weather-API Service
====================================

TODO: Team A - Implementiert get_weather_category() testgetrieben!

Aufgabe:
- Funktion ruft Weather-API auf (mocken!)
- Extrahiert Temperatur aus JSON
- Gibt Kategorie zurück basierend auf Temperatur

Temperatur-Kategorien:
- < 0°C:      "frostgefahr"
- 0-10°C:     "kalt"
- 11-15°C:    "kühl"
- 16-24°C:    "angenehm"
- 25-30°C:    "warm"
- > 30°C:     "heiß"

TDD-Prozess: RED → GREEN → REFACTOR → wiederholen!

Dokumentiert eure Autorschaft: Wer hat welchen TDD-Schritt gemacht?
"""

import pytest
from unittest.mock import patch

from Uebung4.Code.weather_service import get_weather_category


class TestWeatherService:
    # TDD-Zyklus 1: RED von NOVE
    # TDD-Zyklus 1: GREEN von TNSS
    # TDD-Zyklus 1: REFACTOR von NOVE & TNSS
    def test_angenehm(self):
        with patch("requests.get") as mock_get:
            mock_get.return_value.json.return_value = {"temperature": 20}

            result = get_weather_category("Berlin")

            assert result == "angenehm"

    @pytest.mark.parametrize(
        ("temperature", "expected"),
        [
            (-5, "frostgefahr"),
            (0, "kalt"),
            (10, "kalt"),
            (11, "kühl"),
            (15, "kühl"),
            (16, "angenehm"),
            (24, "angenehm"),
            (25, "warm"),
            (30, "warm"),
            (31, "heiß"),
        ],
    )
    # TDD-Zyklus 2: RED/GREEN/REFACTOR von NOVE & TNSS
    def test_all_temperature_boundaries(self, temperature, expected):
        with patch("requests.get") as mock_get:
            mock_get.return_value.json.return_value = {
                "temperature": temperature}

            assert get_weather_category("Berlin") == expected

    # TDD-Zyklus 3: RED/GREEN/REFACTOR von NOVE & TNSS
    def test_api_url_and_timeout(self):
        with patch("requests.get") as mock_get:
            mock_get.return_value.json.return_value = {"temperature": 20}

            get_weather_category("Berlin")

            mock_get.assert_called_once_with(
                "https://api.weather.com/current?city=Berlin",
                timeout=5,
            )

    @pytest.mark.parametrize("temperature", [None, "warm", True])
    # TDD-Zyklus 4: RED/GREEN/REFACTOR von NOVE & TNSS
    def test_invalid_temperature(self, temperature):
        with patch("requests.get") as mock_get:
            mock_get.return_value.json.return_value = {
                "temperature": temperature}

            with pytest.raises(ValueError, match="Ungültige Temperatur"):
                get_weather_category("Berlin")
