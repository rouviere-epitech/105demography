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
            f"{Colors.BG_BLUE}  {Colors.RESET}{Colors.BG_RED}      {Colors.RESET}",
            f"{Colors.BG_BLUE}  {Colors.RESET}{Colors.BG_WHITE}      {Colors.RESET}",
            f"{Colors.BG_RED}         {Colors.RESET}",
            f"{Colors.BG_WHITE}         {Colors.RESET}"
        ]
        return "\n".join(flag)
    
    @staticmethod
    def brazil():
        """Drapeau du Brésil (BRA)"""
        flag = [
            f"{Colors.BG_GREEN}         {Colors.RESET}",
            f"{Colors.BG_GREEN}   {Colors.BG_YELLOW} {Colors.BG_GREEN}   {Colors.RESET}",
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
            f"{Colors.BG_RED}   {Colors.BG_WHITE} {Colors.BG_RED}   {Colors.RESET}",
            f"{Colors.BG_WHITE}         {Colors.RESET}",
            f"{Colors.BG_RED}   {Colors.BG_WHITE} {Colors.BG_RED}   {Colors.RESET}"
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


# Exemples d'utilisation
if __name__ == "__main__":
    print("=== DRAPEAUX DE PAYS ===\n")
    
    # Afficher quelques drapeaux
    print("France (FRA):")
    print(CountryFlags.france())
    print()
    
    print("États-Unis (USA):")
    print(CountryFlags.usa())
    print()
    
    print("Brésil (BRA):")
    print(CountryFlags.brazil())
    print()
    
    print("Japon (JPN):")
    print(CountryFlags.japan())
    print()
    
    print("Allemagne (DEU):")
    print(CountryFlags.germany())
    print()
    
    # Utilisation avec get_flag()
    print("=== Utilisation de get_flag() ===\n")
    for code in ['ITA', 'ESP', 'CHN', 'IND', 'KOR']:
        print(f"{code}:")
        print(CountryFlags.get_flag(code))
        print()
    
    # Liste des pays disponibles
    print("\n")
    CountryFlags.list_available()
