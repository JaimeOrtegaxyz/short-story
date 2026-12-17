#!/usr/bin/env python3
"""Draws what the story must not choose for itself. The model only ever sees the result, never the lists."""
import datetime, random

COUNTRIES = """Afghanistan|Albania|Algeria|Andorra|Angola|Antigua and Barbuda|Argentina|Armenia|Australia|Austria|Azerbaijan|Bahamas|Bahrain|Bangladesh|Barbados|Belarus|Belgium|Belize|Benin|Bhutan|Bolivia|Bosnia and Herzegovina|Botswana|Brazil|Brunei|Bulgaria|Burkina Faso|Burundi|Cabo Verde|Cambodia|Cameroon|Canada|Central African Republic|Chad|Chile|China|Colombia|Comoros|Congo (Brazzaville)|Congo (Kinshasa)|Costa Rica|Côte d'Ivoire|Croatia|Cuba|Cyprus|Czechia|Denmark|Djibouti|Dominica|Dominican Republic|Ecuador|Egypt|El Salvador|Equatorial Guinea|Eritrea|Estonia|Eswatini|Ethiopia|Fiji|Finland|France|Gabon|Gambia|Georgia|Germany|Ghana|Greece|Grenada|Guatemala|Guinea|Guinea-Bissau|Guyana|Haiti|Honduras|Hungary|Iceland|India|Indonesia|Iran|Iraq|Ireland|Israel|Italy|Jamaica|Japan|Jordan|Kazakhstan|Kenya|Kiribati|Kosovo|Kuwait|Kyrgyzstan|Laos|Latvia|Lebanon|Lesotho|Liberia|Libya|Liechtenstein|Lithuania|Luxembourg|Madagascar|Malawi|Malaysia|Maldives|Mali|Malta|Marshall Islands|Mauritania|Mauritius|Mexico|Micronesia|Moldova|Monaco|Mongolia|Montenegro|Morocco|Mozambique|Myanmar|Namibia|Nauru|Nepal|Netherlands|New Zealand|Nicaragua|Niger|Nigeria|North Korea|North Macedonia|Norway|Oman|Pakistan|Palau|Palestine|Panama|Papua New Guinea|Paraguay|Peru|Philippines|Poland|Portugal|Qatar|Romania|Russia|Rwanda|Saint Kitts and Nevis|Saint Lucia|Saint Vincent and the Grenadines|Samoa|San Marino|São Tomé and Príncipe|Saudi Arabia|Senegal|Serbia|Seychelles|Sierra Leone|Singapore|Slovakia|Slovenia|Solomon Islands|Somalia|South Africa|South Korea|South Sudan|Spain|Sri Lanka|Sudan|Suriname|Sweden|Switzerland|Syria|Taiwan|Tajikistan|Tanzania|Thailand|Timor-Leste|Togo|Tonga|Trinidad and Tobago|Tunisia|Turkey|Turkmenistan|Tuvalu|Uganda|Ukraine|United Arab Emirates|United Kingdom|United States|Uruguay|Uzbekistan|Vanuatu|Vatican City|Venezuela|Vietnam|Yemen|Zambia|Zimbabwe""".split("|")

PEOPLE = """a family that has been comfortable for generations
people who came into money in their own lifetime
professionals with good careers and full calendars
an ordinary, secure household where the bills are paid
people with rank or a public name
people who get by from month to month""".split("\n")

STAKE = """a reputation|a friendship|a romance|a promise|a rivalry|a secret|a place in a group|authority over someone|a piece of work someone is proud of|a belief|someone's health|a talent|a home|a truth only one person knows|the freedom to leave|a sum of money|a mistake|a matter of justice|desire|pride|a game|a tradition|a child's trust|an ambition""".split("|")

def when(rng, this_year):
    era = rng.choice(["present", "present", "past", "future"])  # half present, a quarter each way
    if era == "past":
        return f"the past, {rng.randint(1900, this_year - 20)}"
    if era == "future":
        return f"the future, {rng.randint(this_year + 10, this_year + 100)}"
    return f"the present, {this_year}"

if __name__ == "__main__":
    rng = random.SystemRandom()
    print(f"- Country: {rng.choice(COUNTRIES)}")
    print(f"- Time: {when(rng, datetime.date.today().year)}")
    print(f"- People: {rng.choice(PEOPLE)}")
    print(f"- Narrator's age: {rng.randint(8, 90)}")
    print(f"- At stake: {rng.choice(STAKE)}")
