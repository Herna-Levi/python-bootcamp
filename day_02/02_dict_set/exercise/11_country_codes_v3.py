# TODO: Add more country codes
country_codes = {
    "PH": "Philippines",
    "US": "United States",
    "CH": "Switzerland",
    "DE": "Germany",
    "AT": "Austria",
    "TW": "Taiwan",
    "JP": "Japan",
    "UK": "United Kingdom",
    "PL": "Poland",
    "CZ": "Czech Republic",
}

# TODO: If the key is not found, print Unknown
country_name = input("Enter country code:")
print(country_codes.get(country_name))