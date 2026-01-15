#!/usr/bin/env python3
import sys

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

def print_data(data:list):
    for x in range(len(data)):
        for y in range(len(data[x])):
            print(data[x][y], end="    ")
        print("\n")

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

def print_country(country:list):
    if len(country) == 0:
        print("No country")
        exit(84)
    print("Country: ", end="")
    for i in range(len(country) - 1):
        print(country[i], end=", ")
    print(country[len(country) - 1])

def calc_data(data:list, country:list):
    print("Fit1")
    print("    Y = ")
    print("    Root-mean-square deviation: ")
    print("    Population in 2050: ")
    print("Fit2")
    print("    X = ")
    print("    Root-mean-square deviation: ")
    print("    Population in 2050: ")
    print("Correlation: \n")
    dico = dict()
    for i in range(len(country)):
        code = 0
        while country[i] != data[code][0]:
            code+=1
        y = 2
        year = 1960
        while y < 60:
            # print(data[code][y], end="    ")
            dico[year] = data[code][y]
            y+=1
            year+=1
    print(dico)
    data1=0
    data2=0
    data3=0
    data4=0
    data5=0
    pos = 1960
    while pos < 2018:
        data1+=int(dico[pos])
        data2+=pos
        data3+=int(dico[pos]) * pos
        data4+=int(dico[pos]) * int(dico[pos])
        data5+=1
        pos+=1
    print(data1)
    print(data2)
    print(data3)
    print(data4)
    print(data5)
    a = ( data5 * data3 - data1 * data2 ) / (data5 * data4 - data1*data1)
    b = (data2 - a * data1) / data5
    print(a)
    print(b)

def main():
    check_usage()
    data = get_data()
    country = found_country(data)
    print_country(country)
    calc_data(data, country)

main()
