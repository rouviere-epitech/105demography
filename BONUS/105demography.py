import sys

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Drapeaux de pays en couleurs pour terminal Linux
Utilise les codes ANSI pour afficher les couleurs
"""

class Colors:
    """Codes couleurs ANSI pour le terminal"""
    RESET = '\033[0m'
    
    # Couleurs de base
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BLACK = '\033[90m'
    
    # Couleurs de fond
    BG_RED = '\033[101m'
    BG_GREEN = '\033[102m'
    BG_YELLOW = '\033[103m'
    BG_BLUE = '\033[104m'
    BG_MAGENTA = '\033[105m'
    BG_CYAN = '\033[106m'
    BG_WHITE = '\033[107m'
    BG_BLACK = '\033[100m'
    
    # Couleurs supplémentaires (256 colors)
    ORANGE = '\033[38;5;208m'
    BG_ORANGE = '\033[48;5;208m'
    DARK_BLUE = '\033[38;5;18m'
    BG_DARK_BLUE = '\033[48;5;18m'


class CountryFlags:
    """Collection de drapeaux de pays pour le terminal"""
    
    @staticmethod
    def france():
        """Drapeau de la France (FRA)"""
        flag = [
            f"{Colors.BG_BLUE}   {Colors.BG_WHITE}   {Colors.BG_RED}   {Colors.RESET}",
            f"{Colors.BG_BLUE}   {Colors.BG_WHITE}   {Colors.BG_RED}   {Colors.RESET}",
            f"{Colors.BG_BLUE}   {Colors.BG_WHITE}   {Colors.BG_RED}   {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def germany():
        """Drapeau de l'Allemagne (DEU)"""
        flag = [
            f"{Colors.BG_BLACK}         {Colors.RESET}",
            f"{Colors.BG_RED}         {Colors.RESET}",
            f"{Colors.BG_YELLOW}         {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def italy():
        """Drapeau de l'Italie (ITA)"""
        flag = [
            f"{Colors.BG_GREEN}   {Colors.BG_WHITE}   {Colors.BG_RED}   {Colors.RESET}",
            f"{Colors.BG_GREEN}   {Colors.BG_WHITE}   {Colors.BG_RED}   {Colors.RESET}",
            f"{Colors.BG_GREEN}   {Colors.BG_WHITE}   {Colors.BG_RED}   {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def spain():
        """Drapeau de l'Espagne (ESP)"""
        flag = [
            f"{Colors.BG_RED}         {Colors.RESET}",
            f"{Colors.BG_YELLOW}         {Colors.RESET}",
            f"{Colors.BG_RED}         {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def usa():
        """Drapeau des États-Unis (USA)"""
        flag = [
            f"{Colors.BG_BLUE}  {Colors.RESET}{Colors.BG_RED}       {Colors.RESET}",
            f"{Colors.BG_BLUE}  {Colors.RESET}{Colors.BG_WHITE}       {Colors.RESET}",
            f"{Colors.BG_RED}         {Colors.RESET}",
            f"{Colors.BG_WHITE}         {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def brazil():
        """Drapeau du Brésil (BRA)"""
        flag = [
            f"{Colors.BG_GREEN}         {Colors.RESET}",
            f"{Colors.BG_GREEN}   {Colors.BG_YELLOW} {Colors.BG_YELLOW} {Colors.BG_GREEN}    {Colors.RESET}",
            f"{Colors.BG_GREEN}         {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def japan():
        """Drapeau du Japon (JPN)"""
        flag = [
            f"{Colors.BG_WHITE}         {Colors.RESET}",
            f"{Colors.BG_WHITE}   {Colors.BG_RED} {Colors.BG_WHITE}   {Colors.RESET}",
            f"{Colors.BG_WHITE}         {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def china():
        """Drapeau de la Chine (CHN)"""
        flag = [
            f"{Colors.BG_RED}  {Colors.YELLOW}★{Colors.BG_RED}     {Colors.RESET}",
            f"{Colors.BG_RED}         {Colors.RESET}",
            f"{Colors.BG_RED}         {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def india():
        """Drapeau de l'Inde (IND)"""
        flag = [
            f"{Colors.BG_ORANGE}         {Colors.RESET}",
            f"{Colors.BG_WHITE}    {Colors.BLUE}◉{Colors.BG_WHITE}    {Colors.RESET}",
            f"{Colors.BG_GREEN}         {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def russia():
        """Drapeau de la Russie (RUS)"""
        flag = [
            f"{Colors.BG_WHITE}         {Colors.RESET}",
            f"{Colors.BG_BLUE}         {Colors.RESET}",
            f"{Colors.BG_RED}         {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def uk():
        """Drapeau du Royaume-Uni (GBR)"""
        flag = [
            f"{Colors.BG_BLUE}{Colors.WHITE}╱{Colors.RED}─{Colors.WHITE}╲{Colors.BG_BLUE}     {Colors.RESET}",
            f"{Colors.BG_BLUE} {Colors.RED}│ │{Colors.BG_BLUE}     {Colors.RESET}",
            f"{Colors.BG_BLUE}{Colors.WHITE}╲{Colors.RED}─{Colors.WHITE}╱{Colors.BG_BLUE}     {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def canada():
        """Drapeau du Canada (CAN)"""
        flag = [
            f"{Colors.BG_RED}   {Colors.BG_WHITE}   {Colors.BG_RED}   {Colors.RESET}",
            f"{Colors.BG_RED}   {Colors.BG_WHITE}{Colors.RED}🍁{Colors.BG_WHITE} {Colors.BG_RED}   {Colors.RESET}",
            f"{Colors.BG_RED}   {Colors.BG_WHITE}   {Colors.BG_RED}   {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def mexico():
        """Drapeau du Mexique (MEX)"""
        flag = [
            f"{Colors.BG_GREEN}   {Colors.BG_WHITE}   {Colors.BG_RED}   {Colors.RESET}",
            f"{Colors.BG_GREEN}   {Colors.BG_WHITE}   {Colors.BG_RED}   {Colors.RESET}",
            f"{Colors.BG_GREEN}   {Colors.BG_WHITE}   {Colors.BG_RED}   {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def argentina():
        """Drapeau de l'Argentine (ARG)"""
        flag = [
            f"{Colors.BG_CYAN}         {Colors.RESET}",
            f"{Colors.BG_WHITE}    {Colors.YELLOW}☼{Colors.BG_WHITE}    {Colors.RESET}",
            f"{Colors.BG_CYAN}         {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def australia():
        """Drapeau de l'Australie (AUS)"""
        flag = [
            f"{Colors.BG_BLUE}{Colors.WHITE}╱─╲{Colors.BG_BLUE}  {Colors.WHITE}★{Colors.BG_BLUE}  {Colors.RESET}",
            f"{Colors.BG_BLUE} {Colors.WHITE}│{Colors.BG_BLUE}  {Colors.WHITE}★{Colors.BG_BLUE}   {Colors.RESET}",
            f"{Colors.BG_BLUE}{Colors.WHITE}╲─╱{Colors.BG_BLUE}  {Colors.WHITE}★{Colors.BG_BLUE}  {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def netherlands():
        """Drapeau des Pays-Bas (NLD)"""
        flag = [
            f"{Colors.BG_RED}         {Colors.RESET}",
            f"{Colors.BG_WHITE}         {Colors.RESET}",
            f"{Colors.BG_BLUE}         {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def belgium():
        """Drapeau de la Belgique (BEL)"""
        flag = [
            f"{Colors.BG_BLACK}   {Colors.BG_YELLOW}   {Colors.BG_RED}   {Colors.RESET}",
            f"{Colors.BG_BLACK}   {Colors.BG_YELLOW}   {Colors.BG_RED}   {Colors.RESET}",
            f"{Colors.BG_BLACK}   {Colors.BG_YELLOW}   {Colors.BG_RED}   {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def poland():
        """Drapeau de la Pologne (POL)"""
        flag = [
            f"{Colors.BG_WHITE}         {Colors.RESET}",
            f"{Colors.BG_WHITE}         {Colors.RESET}",
            f"{Colors.BG_RED}         {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def sweden():
        """Drapeau de la Suède (SWE)"""
        flag = [
            f"{Colors.BG_BLUE}   {Colors.BG_YELLOW} {Colors.BG_BLUE}   {Colors.RESET}",
            f"{Colors.BG_YELLOW}         {Colors.RESET}",
            f"{Colors.BG_BLUE}   {Colors.BG_YELLOW} {Colors.BG_BLUE}   {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def switzerland():
        """Drapeau de la Suisse (CHE)"""
        flag = [
            f"{Colors.BG_RED}    {Colors.WHITE}│{Colors.BG_RED}    {Colors.RESET}",
            f"{Colors.BG_RED}  {Colors.WHITE}──┼──{Colors.BG_RED}  {Colors.RESET}",
            f"{Colors.BG_RED}    {Colors.WHITE}│{Colors.BG_RED}    {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def portugal():
        """Drapeau du Portugal (PRT)"""
        flag = [
            f"{Colors.BG_GREEN}    {Colors.BG_RED}     {Colors.RESET}",
            f"{Colors.BG_GREEN}    {Colors.BG_RED}     {Colors.RESET}",
            f"{Colors.BG_GREEN}    {Colors.BG_RED}     {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def greece():
        """Drapeau de la Grèce (GRC)"""
        flag = [
            f"{Colors.BG_BLUE}{Colors.WHITE}┼{Colors.BG_BLUE} {Colors.BG_WHITE}      {Colors.RESET}",
            f"{Colors.BG_BLUE}  {Colors.BG_WHITE}      {Colors.RESET}",
            f"{Colors.BG_BLUE}         {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def turkey():
        """Drapeau de la Turquie (TUR)"""
        flag = [
            f"{Colors.BG_RED}   {Colors.WHITE}★ ☾{Colors.BG_RED}  {Colors.RESET}",
            f"{Colors.BG_RED}         {Colors.RESET}",
            f"{Colors.BG_RED}         {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def south_korea():
        """Drapeau de la Corée du Sud (KOR)"""
        flag = [
            f"{Colors.BG_WHITE}   {Colors.RED}◉{Colors.BLUE}◉{Colors.BG_WHITE}   {Colors.RESET}",
            f"{Colors.BG_WHITE}         {Colors.RESET}",
            f"{Colors.BG_WHITE}         {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def south_africa():
        """Drapeau de l'Afrique du Sud (ZAF)"""
        flag = [
            f"{Colors.BG_RED}         {Colors.RESET}",
            f"{Colors.BG_GREEN}  {Colors.BG_YELLOW} {Colors.BG_BLUE}    {Colors.RESET}",
            f"{Colors.BG_BLUE}         {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def norway():
        """Drapeau de la Norvège (NOR)"""
        flag = [
            f"{Colors.BG_RED}   {Colors.BG_WHITE} {Colors.BG_BLUE} {Colors.BG_RED}  {Colors.RESET}",
            f"{Colors.BG_WHITE}   {Colors.BG_BLUE}     {Colors.RESET}",
            f"{Colors.BG_RED}   {Colors.BG_WHITE} {Colors.BG_BLUE} {Colors.BG_RED}  {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def denmark():
        """Drapeau du Danemark (DNK)"""
        flag = [
            f"{Colors.BG_RED}   {Colors.BG_WHITE} {Colors.BG_RED}     {Colors.RESET}",
            f"{Colors.BG_WHITE}         {Colors.RESET}",
            f"{Colors.BG_RED}   {Colors.BG_WHITE} {Colors.BG_RED}     {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def ireland():
        """Drapeau de l'Irlande (IRL)"""
        flag = [
            f"{Colors.BG_GREEN}   {Colors.BG_WHITE}   {Colors.BG_ORANGE}   {Colors.RESET}",
            f"{Colors.BG_GREEN}   {Colors.BG_WHITE}   {Colors.BG_ORANGE}   {Colors.RESET}",
            f"{Colors.BG_GREEN}   {Colors.BG_WHITE}   {Colors.BG_ORANGE}   {Colors.RESET}"
        ]
        return "\n".join(flag)

    @staticmethod
    def get_flag(country_code):
        """
        Retourne le drapeau d'un pays à partir de son code ISO
        
        Args:
            country_code: Code pays (ex: 'FRA', 'USA', 'BRA')
        
        Returns:
            str: Drapeau coloré ou message d'erreur
        """
        flags_map = {
            'FRA': CountryFlags.france,
            'DEU': CountryFlags.germany,
            'ITA': CountryFlags.italy,
            'ESP': CountryFlags.spain,
            'USA': CountryFlags.usa,
            'BRA': CountryFlags.brazil,
            'JPN': CountryFlags.japan,
            'CHN': CountryFlags.china,
            'IND': CountryFlags.india,
            'RUS': CountryFlags.russia,
            'GBR': CountryFlags.uk,
            'CAN': CountryFlags.canada,
            'MEX': CountryFlags.mexico,
            'ARG': CountryFlags.argentina,
            'AUS': CountryFlags.australia,
            'NLD': CountryFlags.netherlands,
            'BEL': CountryFlags.belgium,
            'POL': CountryFlags.poland,
            'SWE': CountryFlags.sweden,
            'CHE': CountryFlags.switzerland,
            'PRT': CountryFlags.portugal,
            'GRC': CountryFlags.greece,
            'TUR': CountryFlags.turkey,
            'KOR': CountryFlags.south_korea,
            'ZAF': CountryFlags.south_africa,
            'NOR': CountryFlags.norway,
            'DNK': CountryFlags.denmark,
            'IRL': CountryFlags.ireland,
        }
        
        flag_func = flags_map.get(country_code.upper())
        if flag_func:
            return flag_func()
        else:
            return f"Drapeau non disponible pour: {country_code}"
    
    # Mapping nom de pays -> code ISO
    COUNTRY_NAME_TO_CODE = {
        'France': 'FRA',
        'Allemagne': 'DEU',
        'Germany': 'DEU',
        'Italie': 'ITA',
        'Italy': 'ITA',
        'Espagne': 'ESP',
        'Spain': 'ESP',
        'États-Unis': 'USA',
        'United States': 'USA',
        'USA': 'USA',
        'Brésil': 'BRA',
        'Brazil': 'BRA',
        'Japon': 'JPN',
        'Japan': 'JPN',
        'Chine': 'CHN',
        'China': 'CHN',
        'Inde': 'IND',
        'India': 'IND',
        'Russie': 'RUS',
        'Russia': 'RUS',
        'Royaume-Uni': 'GBR',
        'United Kingdom': 'GBR',
        'Canada': 'CAN',
        'Mexique': 'MEX',
        'Mexico': 'MEX',
        'Argentine': 'ARG',
        'Argentina': 'ARG',
        'Australie': 'AUS',
        'Australia': 'AUS',
        'Pays-Bas': 'NLD',
        'Netherlands': 'NLD',
        'Belgique': 'BEL',
        'Belgium': 'BEL',
        'Pologne': 'POL',
        'Poland': 'POL',
        'Suède': 'SWE',
        'Sweden': 'SWE',
        'Suisse': 'CHE',
        'Switzerland': 'CHE',
        'Portugal': 'PRT',
        'Grèce': 'GRC',
        'Greece': 'GRC',
        'Turquie': 'TUR',
        'Turkey': 'TUR',
        'Corée du Sud': 'KOR',
        'South Korea': 'KOR',
        'Afrique du Sud': 'ZAF',
        'South Africa': 'ZAF',
        'Norvège': 'NOR',
        'Norway': 'NOR',
        'Danemark': 'DNK',
        'Denmark': 'DNK',
        'Irlande': 'IRL',
        'Ireland': 'IRL',
    }
    
    @staticmethod
    def get_flag_by_name(country_name):
        """
        Retourne le drapeau d'un pays à partir de son nom
        
        Args:
            country_name: Nom du pays (ex: 'France', 'Brazil', 'Germany')
        
        Returns:
            str: Drapeau coloré ou message d'erreur
        """
        # Recherche insensible à la casse
        code = CountryFlags.COUNTRY_NAME_TO_CODE.get(country_name)
        
        if not code:
            # Essayer avec une recherche flexible
            for name, iso_code in CountryFlags.COUNTRY_NAME_TO_CODE.items():
                if country_name.lower() in name.lower() or name.lower() in country_name.lower():
                    code = iso_code
                    break
        
        if code:
            return CountryFlags.get_flag(code)
        else:
            return f"Drapeau non disponible pour: {country_name}"
    
    @staticmethod
    def list_available():
        """Liste tous les pays disponibles"""
        countries = {
            'FRA': 'France',
            'DEU': 'Allemagne',
            'ITA': 'Italie',
            'ESP': 'Espagne',
            'USA': 'États-Unis',
            'BRA': 'Brésil',
            'JPN': 'Japon',
            'CHN': 'Chine',
            'IND': 'Inde',
            'RUS': 'Russie',
            'GBR': 'Royaume-Uni',
            'CAN': 'Canada',
            'MEX': 'Mexique',
            'ARG': 'Argentine',
            'AUS': 'Australie',
            'NLD': 'Pays-Bas',
            'BEL': 'Belgique',
            'POL': 'Pologne',
            'SWE': 'Suède',
            'CHE': 'Suisse',
            'PRT': 'Portugal',
            'GRC': 'Grèce',
            'TUR': 'Turquie',
            'KOR': 'Corée du Sud',
            'ZAF': 'Afrique du Sud',
            'NOR': 'Norvège',
            'DNK': 'Danemark',
            'IRL': 'Irlande',
        }
        
        print("Pays disponibles:")
        for code, name in sorted(countries.items()):
            print(f"  {code} - {name}")

def check_usage():
    if len(sys.argv) <= 1:
        exit(84)
    if sys.argv[1] == "-h":
        print("USAGE\n  ./105demography [code]+\n\nDESCRIPTION\n    code country code")
        exit(0)

def get_data():
    with open('105demography_data.csv', 'r') as f:
        csv = (f.read())
    data = csv.split("\n")
    for i in range(len(data)):
        data[i] = data[i].split(";")
    return data

def found_country(data:list):
    a = 1
    country = list()
    while (a < len(sys.argv)):
        for i in range(len(data) - 1):
            if sys.argv[a] == data[i][1]:
                country.append(data[i][0])
        a+=1
    country.sort()
    return country

def get_dico(data:list, country:list, i:int):
    dico, code = dict(), 0
    while country[i] != data[code][0]:
        code+=1
    y, year = 2, 1960
    while y < 60:
        dico[year] = data[code][y]
        y+=1
        year+=1
    return dico

def root_mean_squared(dicos:list, a:int, b:int, t:int):
    sum_squared, pos, n = 0, 1960, 0
    while pos < 2018:
        population_millions = 0
        for dico in dicos:
            population_millions += int(dico[pos]) / 1000000
        if t == 1:
            prediction = a * pos + b
            residual = population_millions - prediction
        else:
            prediction = (pos - b ) / a
            residual = population_millions - prediction
        sum_squared+=residual * residual
        pos+=1
        n+=1
    return (sum_squared / n) ** 0.5

def calc_y(data:list, country:list):
    data1, data2, data3, data4, data5 = 0, 0, 0, 0, 0
    dicos = list()
    for i in range(len(country)):
        dicos.append(get_dico(data, country, i))
    pos = 1960
    while pos < 2018:
        population_millions = 0
        for i in dicos:
            population_millions += int(i[pos]) / 1000000
        data1+=population_millions
        data2+=pos
        data3+=population_millions * pos
        data4+=pos * pos
        data5+=1
        pos+=1
    a = (data5 * data3 - data1 * data2) / (data5 * data4 - data2 * data2)
    b = (data1 - a * data2) / data5
    return (data1, data2, data3, data4, data5, dicos, a, b)

def calc_x(data:list, country:list):
    data1, data2, data3, data4, data5 = 0, 0, 0, 0, 0
    dicos = list()
    for i in range(len(country)):
        dicos.append(get_dico(data, country, i))
    pos = 1960
    while pos < 2018:
        population_millions = 0
        for i in dicos:
            population_millions += int(i[pos]) / 1000000
        data1+=population_millions
        data2+=pos
        data3+=population_millions * pos
        data4+=population_millions * population_millions
        data5+=1
        pos+=1
    a = (data5 * data3 - data1 * data2) / (data5 * data4 - data1 * data1)
    b = (data2 - a * data1) / data5
    return data4, dicos, a, b

def calc_correlation(sum_y:int, sum_x:int, sum_xy:int, sum_x2:int, n:int, sum_y2:int):
    numerator = n * sum_xy - sum_x * sum_y
    denominator = ((n * sum_x2 - sum_x * sum_x) * (n * sum_y2 - sum_y * sum_y)) ** 0.5
    return numerator / denominator

def print_fit(a:int, b:int, r:int, p:int, n:int):
    print("Fit", end="")
    print(n)
    if n == 1:
        print("    Y =", "%.2f" % a, end="X ")
    else:
        print("    X =", "%.2f" % a, end="Y ")
    if b > 0:
        print("+", "%.2f" % b)
    elif b < 0:
        print("-", "%.2f" % -b)
    else:
        print("+ 0.00")
    print("    Root-mean-square deviation:", "%.2f" % r)
    print("    Population in 2050:", "%.2f" %p)

def print_all(a_y:int, b_y:int, r_y:int, a_x:int, b_x:int, r_x:int, cor:int, country:list):
    if len(country) == 0:
        exit(84)
    print("Country: ", end="")
    print(country)
    # country = "France"
    for i in range(len(country) - 1):
        print(country[i], end=", ")
        print("")
        print(CountryFlags.get_flag_by_name(str(country[i])))
    print(country[len(country) - 1])
    print(CountryFlags.get_flag_by_name(str(country[len(country) - 1])))

    # for c in country:
    #     print(CountryFlags.get_flag_by_name(str(c)))
    p_y = (a_y*2050+b_y)
    p_x = ((2050 - b_x) / a_x)
    print_fit(a_y, b_y, r_y, p_y, 1)
    print_fit(a_x, b_x, r_x, p_x, 2)
    print("Correlation:", "%.4f" %cor)

def calc_data(data:list, country:list):
    sum_y, sum_x, sum_xy, sum_x2, n, dicos, a_y, b_y = calc_y(data, country)
    r_y = root_mean_squared(dicos, a_y, b_y, 1)
    sum_y2, dicos, a_x, b_x = calc_x(data, country)
    r_x = root_mean_squared(dicos, a_x, b_x, 2)
    cor = calc_correlation(sum_y, sum_x, sum_xy, sum_x2, n, sum_y2)
    print_all(a_y, b_y, r_y, a_x, b_x, r_x, cor, country)

def main():
    check_usage()
    data = get_data()
    country = found_country(data)
    calc_data(data, country)

main()
