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

def get_dico(data:list, country:list, i:int):
    dico = dict()
    code = 0
    while country[i] != data[code][0]:
        code+=1
    y = 2
    year = 1960
    while y < 60:
        dico[year] = data[code][y]
        y+=1
        year+=1
    return dico

def print_result(a:int, b:int, c:str, r:int):
    print("%.2f" % (a), end=" ")
    print(c, end=" ")
    if b > 0:
        print("+", "%.2f" % (b))
    elif b < 0:
        print("-", "%.2f" % (-b))
    else:
        print("+ 0.00")
    print("    Root-mean-square deviation:", "%.2f" % (r))

def root_mean_squared(dicos:list, a:int, b:int, c:int):
    sum_squared = 0
    pos = 1960
    n = 0
    while pos < 2018:
        population_millions = 0
        for dico in dicos:
            population_millions += int(dico[pos]) / 1000000
        if c == 1:
            prediction = a * pos + b
            residual = population_millions - prediction
        else:
            prediction = (pos - b ) / a
            residual = population_millions - prediction
        sum_squared+=residual * residual
        pos+=1
        n+=1
    rmsd = (sum_squared / n) ** 0.5
    return rmsd

def calc_y(data:list, country:list):
    data1=0
    data2=0
    data3=0
    data4=0
    data5=0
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
    r = root_mean_squared(dicos, a, b, 1)
    print_result(a, b, "X", r)

def calc_x(data:list, country:list):
    data1=0
    data2=0
    data3=0
    data4=0
    data5=0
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
    r = root_mean_squared(dicos, a, b, 2)
    print_result(a, b, "Y", r)

def calc_data(data:list, country:list):
    print("Fit1")
    print("    Y = ", end="")
    calc_y(data, country)
    print("    Population in 2050: ")
    print("Fit2")
    print("    X = ", end ="")
    calc_x(data, country)
    print("    Population in 2050: ")
    print("Correlation:")

def main():
    check_usage()
    data = get_data()
    country = found_country(data)
    print_country(country)
    calc_data(data, country)

main()
