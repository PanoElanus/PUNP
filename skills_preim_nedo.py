def sign(x):
    if x >= 0: return '+'
    else: return ''

# Родительский класс
class Base_skill():
    __slots__ = ('name', 'eng_name', 'skill', 'max_count')
    
    def __init__(self, n, file):
        file = open(file, 'r', encoding='utf-8').read()
        file = str(file)
        file = file.split(r"¯\_(ツ)_/¯")
        i = file[n].split(f"\n")

        self.max_count = len(file)
        self.name = i[1]
        self.eng_name = i[2]
        self.text = file[n][1:]
    

    # Возвращает полный текст умения
    def show_all_text(self):
        return self.text

    # Выводит полный список навыков
    @staticmethod
    def show_all(string):
        n = (open("./files/preim_name.txt", 'r', encoding='utf-8')).read().replace("'", '').split(f"\n")
        n = n[string].split(", ")
        n1 = []
        for i in n:
            n1.append(i.split(": ")[0])
        return n1

    # Выводит список умений
    @staticmethod
    def open(string):
        n = (open("./files/preim_name.txt", 'r', encoding='utf-8')).read().split(f"\n")
        n = n[string].split(", ")
        res = []
        for i in n:
            n1 = i.split(": ")
            res.append(n1[0])
        return res


    # Возвращает название, атрибут и сложность умения
    @staticmethod
    def open_stat(number, string, file = r"./files/preim_name.txt"):
        print(number, string, file)
        n = (open(file, 'r', encoding='utf-8')).read().split(f"\n")
        n = n[string].split(", ")
        n = n[number].split(": ")
        print('-', n)
        if n[1].find("[") != -1:
            n[1] = n[1].replace("[", '').replace(']', '').split(",")
            for i in range(len(n[1])):
                print(n[1][i], n[1][i].isdigit())
                if n[1][i].isdigit(): n[1][i] = int(n[1][i])
        
        # print("+", n)
        return n
    

    # Поиск навыка
    @staticmethod
    def locate(name, string):
        all_skills_name = Base_skill.open(string)
        name = str(name).lower().replace(" ", "")
        finish = []
        number = 0


        # Ищет все подходящие навыки
        for i in all_skills_name:
            name_i = i
            i = str(i).lower().replace(" ", "")

            if len(i) >= len(name):
                if i.find(name) != -1:
                    finish.append({name_i: number})

                    if i == name:
                        finish = {name_i: number}
                        break
            
            number += 1


        # Обработка результата
        if len(finish) == 0: return None
        # elif type(finish) == str: pass
        elif type(finish) == list and len(finish) == 1: finish = finish[0]
        
        return finish     # возвращает list с навыками


    # Поиск номера (если finish - str)
    @staticmethod
    def number_locate(name, string):
        file = (open("files/preim_name.txt", 'r', encoding='utf-8')).read().split("\n")[string].split(', ')

        for number in range(len(file)):
            if file[number].split(': ')[0].lower().replace(" ", '') == str(name).lower().replace(" ", ''): return number




# Умения
class Skills(Base_skill):
    __slots__ = ('name', 'eng_name', 'text', 'max_count',)

    def __init__(self, n):
        super().__init__(n, "./files/skil.txt")


    # Возвращает название, атрибут и сложность умения
    @staticmethod
    def open_stat(number, string = 1):
        res = Base_skill.open_stat(number, string)
        return res

    # Выводит полный список умений
    @staticmethod
    def show_all():
        res = Base_skill.show_all(1)
        return res

    # Возвращает атрибут и коэфициент (пр. ЛОВ-1)
    # stat_name - название атрибут; n - цена
    @staticmethod
    def good_stat(stat_name, prise): 
        print(stat_name, prise)
        stat_name = stat_name.split('/')

        list = [['IQ','ИНТ'], ['HT', 'ЗД'], ['ST','СИЛ'], ['DX', 'ЛОВ'], ['HP', 'ЕЖ'], ['FP', 'ЕУ'], ['WILL', 'Воля'], ['PER', 'Восп'], ['BS', 'БС']]
        for i in list:
            stat_name[0] = stat_name[0].replace(i[0], i[1])
        
        stat_name[1] = Skills.skill_prise(prise, int(stat_name[1].replace('.', '')))
        if stat_name[1]:
            stat_name = f'{stat_name[0]}{stat_name[1]}'
            return stat_name
        else:
            return False

    # Поиск навыка
    @staticmethod
    def locate_skill(name):
        res = Base_skill.locate(name, 1)
        return res


    # Высчитывает стоимость умения; легкая сложность (sl = 0), очень тяжелая сложность (sl = 3)
    @staticmethod
    def skill_prise(n, sl):
        if n == 1: res = 0 - sl
        elif n == 2: res = 1 - sl
        elif n == 4: res = 2 - sl
        elif n%4 == 0: res = int((n-4)/4-sl+2)
        else: return False

        return f'{sign(res)}{res}'




# Преимущества
class Preim(Base_skill):
    __slots__ = ('name', 'eng_name', 'text', 'max_count', 'string')

    def __init__(self, n):
        super().__init__(n, "./files/preim.txt")
        # string = 0


    @staticmethod
    def locate_preim(name):
        res = Base_skill.locate(name, 0)
        return res

    # Выводит полный список умений
    @staticmethod
    def show_all():
        res = Base_skill.show_all(1)
        return res
    


    @staticmethod
    def open_stat(number, string = 0):
        res = Base_skill.open_stat(number, string)
        return res

    


# Недостатки
class Nedo(Base_skill):
    __slots__ = ('name', 'eng_name', 'text', 'max_count', 'string')

    def __init__(self, n):
        super().__init__(n, "./files/nedo.txt")
        # string = 2


    @staticmethod
    def locate_nedo(name):
        res = Base_skill.locate(name, 2)
        return res


    # Выводит полный список умений
    @staticmethod
    def show_all():
        res = Base_skill.show_all(1)
        return res


    @staticmethod
    def open_stat(number, string = 2):
        res = Base_skill.open_stat(number, string)
        return res




class Pasxalca():
    def PanoElanus():
        return 'Где патроны?'

    @staticmethod
    def witred():
        return 'HAEC UBI PLANTA AEDIFICANDA EST'
    

    @staticmethod
    def D3():
        # return '@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@\n@@@@@@@@@@@@@@5?&@@@@@@@@@@@@@\n@@@@@@@@@@@@@J75!#@@@@@@@@@@@@\n@@@@@@@@@@@@7J@@G~B@@@@@@@@@@@\n@@@@@@@@@@&75@@@@#!P@@@@@@@@@@\n@@@@@@@@@B~Y&####&B~Y@@@@@@@@@\n@@@@@@@@G~^GBBBBBBB7^J@@@@@@@@\n@@@@@@@5!#B?#@@@@@YY@J7&@@@@@@\n@@@@@@J7@@@#7G@@&7P@@@5!#@@@@@\n@@@@&?J@@@@@&?P#?B@@@@@G!B@@@@\n@@@@Y~5YYYYYYY!!J5YYYYY5?!&@@@\n@@@@@@&&&&&&&@@@@&&&&&&&@@@@@@'
        # return f'@@@@@@@@B@@@@@@@@\n@@@@@@@PYY&@@@@@@@\n@@@@@5G@#Y&5@@@@@@@\n@@@@&?Y#B#P7#7Y@@@@@\n@@@&YBP#@&5BYBBYH@@@@\n@@#JB&#YPYB&#JGJG@@@@\n@@BGBGBGPGBGBGGGBBG@@@'
        # return r'@@@@@@BP@@@@@@@@@@@@@@@P@@&@@@@@@@@@@@@@5G@@Y&5@@@@@@@@@@@#BY#B#P7#7Y@@@@@@@@@&YBP#@@5BYBBYH@@@@@@@#JB&#YPY@&#JGJG@@@@@@@BGBGBGPGBGBGGGBBG@@@@'
        return 'Короче, Меченый, я тебя спас и в благородство играть не буду: выполнишь для меня пару заданий — и мы в расчете.\n\n*Список дел обнавлен*\n1.Установить диктатуру\n2.Взять корабль в кредит\n3.Подбросить двух страных личностей в другой край вселеной\n4.Разбится на какой-то планете в жопе мира\n5.Понять, кого именно ты подобрал\n6.Просить рельсы\n7.Утопить подводную лодку\n8.Расказать, что помнишь те времена, когда подлодки были квадратными\n9.Стать фурри\n10.......\n\n\n\n\n\n\nСтоп, ты еще это читаешь?\nЛадно...\n\n\n\n\n\n\n\n\n\n\n\n...\n\n\n\n\n\n\n\n\n\n\n\nЛадно, как хочешь'

    @staticmethod
    def PUNP():
        try:
            file = (open(r".\README.txt", 'r', encoding='utf-8')).read()
            file = file.replace(f"8 888888888o   8 8888      88 88b.             8 8 888888888o\n8 8888    `88. 8 8888      88 88888o.          8 8 8888    `88.\n8 8888     `88 8 8888      88 88Y88888o.       8 8 8888     `88\n8 8888     ,88 8 8888      88 88.`Y888888o.    8 8 8888     ,88\n8 8888.   ,88' 8 8888      88 888o. `Y888888o. 8 8 8888.   ,88'\n8 888888888P'  8 8888      88 888`Y8o. `Y88888o8 8 888888888P'\n8 8888         8 8888      88 888   `Y8o. `Y8888 8 8888\n8 8888         ` 8888     ,8P 888      `Y8o. `Y8 8 8888\n8 8888           8888   ,d8P  888         `Y8o.` 8 8888\n8 8888            `Y88888P'   888            `Yo 8 8888", '████─█─█─█──█─████\n█──█─█─█─██─█─█──█\n████─█─█─█─██─████\n█────█─█─█──█─█───\n█────███─█──█─█───')
            return file
        
        except BaseException  as error:
            print(error)
            return ""


# from matplotlib import pyplot as plt
# import numpy as np

# Ro = 400
# R1 = 200

# Ro = 600
# R1 = 100

# Ro = 200
# R1 = 600
# R = 500
# L = 0.05
# x, y = [], []
# x1, y1 = [], []
# w = np.linspace(0, (R/L), 1000)

# for omega in w:
#     res_re = (1+Ro/R1)*(3*(omega*R*L)**2)/((R**2-(omega*L)**2)**2 + (3*omega*R*L)**2)
#     res_im = (1+Ro/R1)*(omega*R**3*L-omega**3*R*L**3)/((R**2-(omega*L)**2)**2 + (3*omega*R*L)**2)
#     x.append(res_re)
#     x1.append(-res_re)
#     y.append(res_im)
#     y1.append(-res_im)

# plt.plot(x, y, '.r')
# plt.plot(x, y1, '.r')
# plt.plot(1,0, ".b")
# plt.grid(True)
# plt.xlabel("Вещественная часть коэффициента петлевого усиления")
# plt.ylabel("Мнимая часть коэффициента петлевого усиления")

# plt.show()
# print(Base_skill.open_stat(0, 0, r"./files/castom_skill_name.skill"))