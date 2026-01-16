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
    for i in range(len(country) - 1):
        print(country[i], end=", ")
    print(country[len(country) - 1])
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
