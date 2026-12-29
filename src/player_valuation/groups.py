COUNTRY_GROUPS = {
    # Elite
    "England": "Elite",
    "Spain": "Elite",
    "Germany": "Elite",
    "France": "Elite",
    "Italy": "Elite",

    # South America
    "Brazil": "South America",
    "Argentina": "South America",
    "Uruguay": "South America",

    # Europe
    "Portugal": "Europe",
    "Netherlands": "Europe",
    "Belgium": "Europe",
    "Croatia": "Europe",
    "Serbia": "Europe",
    "Switzerland": "Europe",
    "Austria": "Europe",
    "Denmark": "Europe",
    "Norway": "Europe",
    "Sweden": "Europe",
    "Poland": "Europe",
    "Czech Republic": "Europe",
    "Slovakia": "Europe",
    "Hungary": "Europe",
    "Turkey": "Europe",
    "Ukraine": "Europe",
    "Romania": "Europe",

    # Africa
    "Egypt": "Africa",
    "Morocco": "Africa",
    "Nigeria": "Africa",
    "Senegal": "Africa",
    "Algeria": "Africa",
    "Tunisia": "Africa",
    "Ghana": "Africa",
    "Cameroon": "Africa",
    "Ivory Coast": "Africa",
    "Mali": "Africa",
    "South Africa": "Africa",

    # Asia
    "Japan": "Asia",
    "South Korea": "Asia",
    "Saudi Arabia": "Asia",
    "Iran": "Asia",
    "Qatar": "Asia",
    "United Arab Emirates": "Asia",
    "China": "Asia",
    "Australia": "Asia",

    # North America
    "United States": "North America",
    "USA": "North America",
    "Canada": "North America",
    "Mexico": "North America",
}

CLUB_GROUPS = {
    **dict.fromkeys([
        "Real Madrid", "FC Barcelona", "Manchester City", "Manchester United",
        "Liverpool FC", "Arsenal FC", "Chelsea FC", "Bayern Munich",
        "Paris Saint-Germain", "Inter Milan", "AC Milan", "Juventus FC",
    ], "Elite"),
    **dict.fromkeys([
        "Borussia Dortmund", "RB Leipzig", "Tottenham Hotspur", "Newcastle United",
        "Aston Villa", "SSC Napoli", "AS Roma", "SS Lazio", "Sevilla FC",
        "SL Benfica", "FC Porto", "Sporting CP", "Ajax Amsterdam", "PSV Eindhoven", "Bayer 04 Leverkusen", "Atlético de Madrid",
    ], "Strong"),
    **dict.fromkeys([
        "Brighton & Hove Albion", "Brentford FC", "Fulham FC", "Crystal Palace",
        "ACF Fiorentina", "Torino FC", "Real Sociedad", "Villarreal CF",
        "Real Betis Balompié", "Olympique Marseille", "Olympique Lyon", "AS Monaco",
    ], "Medium"),
    **dict.fromkeys(["Inter Miami CF", "Los Angeles FC", "Los Angeles Galaxy"], "MLS"),
    **dict.fromkeys([
    "Al-Hilal SFC", "Al-Nassr FC", "Al-Ahli SFC", "Al-Ittihad Club", "Al-Shabab FC",
    ], "Saudi"),
    **dict.fromkeys(["Al Ahly FC", "Zamalek SC", "Pyramids FC"], "Egypt"),
    "Without Club": "Free agent",
}
