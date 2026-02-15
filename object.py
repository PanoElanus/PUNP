import pandas as pd
from numpy import float64, int64
# from asciimatics.screen import Screen


def sign(x):
    if x >= 0: return '+'
    else: return ''


class Skills():
    __slots__ = ('name', 'eng_name', 'skill', 'standart', 'mod', 'descript', 'max_count',)

    def __init__(self, n):
        file = open('./files/skil.txt', 'r', encoding='utf-8')
        file = file.read()
        x = str(file)
        x = x.split(r"¯\_(ツ)_/¯")
        i = x[n].split(f'\n')
        print('+')
        self.max_count = len(x)

        self.name = i[1]
        self.eng_name = i[2]
        # self.skill = None
        # self.standart = None
        # self.mod = None

        # skill_discripteon = ''
        # for j in i[1:-1]:
        #     skill_discripteon += f'{j}\n'
        # self.skill_discripteon = skill_discripteon
        
        if (i[3].split(' '))[0] == 'См.':
            self.descript = i[3:-1]

        else:
            self.skill = i[3]
            self.standart = i[4]
            if (i[len(i)-2].split(' '))[0] == "Модификаторы:":
                self.mod = i[len(i)-2]
                descript = ''
                for j in i[5:len(i)-2]:
                    descript = descript+j
                self.descript = descript
            else:
                descript = ''
                for j in i[5:len(i)-1]:
                    descript += f'{j}\n'
                self.descript = descript

    def show_skill(self):
        # print('+')
        a = (f'{self.name}\n{self.eng_name}')
        
        if hasattr(self, 'skill') and hasattr(self, 'standart'):
            a += (f'\n{self.skill}\n{self.standart}')
        a += (f'\n{self.descript}')

        if hasattr(self, 'mod'):
            a += (f'\n{self.mod}')
        # print(a)
        # print(self.skill_discripteon)
        return a
        # return self.skill_discripteon


    def show_atr(self, atr):
        if hasattr(self, atr):
            print(getattr(self, atr))
        else:
            print("Данной характеристики не существует")


    @staticmethod
    def open():
        n = (open('./files/preim_name.txt', 'r', encoding='utf-8')).read().split(f'\n')
        n = n[1].split(', ')
        res = []
        for i in n:
            n1 = i.split(': ')
            res.append(n1[0])
        return res

        # filehandle = open('./files/умения.html', encoding='utf-8')
        # c = pd.read_html(filehandle, encoding='utf-8')[0]
        # n = list(c['умение'])
        # return n

    @staticmethod
    def open_stat(number):
        n = (open('./files/preim_name.txt', 'r', encoding='utf-8')).read().split(f'\n')
        n = n[1].split(', ')
        n = n[number].split(': ')
        return n


    @staticmethod
    def good_stat(stat, n):
        stat = stat.split('/')

        list = [['IQ','ИНТ'], ['HT', 'ЗД'], ['ST','СИЛ'], ['DX', 'ЛОВ'], ['HP', 'ЕЖ'], ['FP', 'ЕУ'], ['WILL', 'Воля'], ['PER', 'Восп'], ['BS', 'БС']]
        for i in list:
            stat[0] = stat[0].replace(i[0], i[1])
        
        stat[1] = Skills.skill_prise(n, int(stat[1].replace('.', '')))
        if stat[1]:
            stat = f'{stat[0]}{stat[1]}'
            return stat
        else:
            return False


    @staticmethod
    def locate_skill(x):
        n = Skills.open()
        finish = ''
        finish1 = []
        sdvig = 0
        x = str(x).lower()


        # Ищет все подходящие навыки
        for i in n:
            ii = str(i).replace(' ', '').lower()

            if len(ii) >= len(x):
                for j in range(len(x)):
                    if ii[j] == x[j]:
                        finish += ii[j]
                    else:
                        finish = ''
                        break
                
            if finish.lower() == x:
                finish1.append(i)
                finish = ''
            if str(i).lower() == x:
                break
    
        if len(finish1) == 1:
            finish = finish1[0]
        else: finish = finish1

        # Выбирает единственный навык
        if type(finish) == str: finish = finish
        elif len(finish) == 0: return None
        else:
            # print(f'Найдены навыки {finish}')
            return finish
        

        file = (open('files/preim_name.txt', 'r', encoding='utf-8')).read().split('\n')[1].split(', ')
        # Ищет его номер
        if finish != None:
            number = None
            for i in range(len(file)):
                # f = Skills(i)
                # if (f.name).lower() == str(finish).lower():
                if file[i].split(': ')[0].lower() == str(finish).lower():
                    number = i
                    break
            return number

    @staticmethod
    def show_all():
        print(Skills.open())

    @staticmethod
    def locate_for_skils(x, sl):
        filehandle = open('./files/умения.html', encoding='utf-8')
        c = pd.read_html(filehandle, encoding='utf-8')[0]
        f = c[x].unique()
        n = []
        
        for i in f:
            if str(i).lower() == str(sl).lower():
                if sl == 'ин' or sl == 'лв':
                    c = c[c[x].isin([i, 'ИН/ЛВ'])]
                    # print('+++')
                    # print(c)
                else:
                    c = c.loc[c[x] == i]
                n = list(c['умение'])
                break
            

        if len(n) > 0:
            print(f'Список умений с {x} {str(sl).upper()}:')
            print(n)
        else:
            print(f'Навыки с {x} {str(sl).upper()} не найдены')
            ff = ''
            for i in f: ff += i + ', '
            ff = ff[1:-2] + '.'
            print(f'Чтобы найти нужные вам навыки введите один из данных: {ff}')


    @staticmethod
    def skill_prise(n, sl):
        if n == 1: res = 0 - sl
        elif n == 2: res = 1 - sl
        elif n == 4: res = 2 - sl
        elif n%4 == 0: res = int((n-4)/4-sl+2)
        else: return False

        return f'{sign(res)}{res}'


        # легкая сложность (sl = 0), тяжелая сложность (sl = 3)





class Preim():
    __slots__ = ('name', 'eng_name', 'preim', 'descript', 'all_preim', 'max_count',)

    def __init__(self, n):
        file = (open('./files/preim.txt', 'r', encoding='utf-8')).read().split(r"¯\_(ツ)_/¯")
        i = file[n].split(f'\n')
        self.max_count = len(file)

        
        self.all_preim = file[n][1:len(file[n])-1]

        self.name = i[1]
        self.eng_name = i[2]

        
        if (i[3].split(' '))[0] == 'см.' or (i[3].split(' '))[0] == 'Cм.':
            self.descript = i[3:-1]

        else:
            self.preim = i[3]
            # if (i[len(i)-2].split(' '))[0] == "Модификаторы:":
            #     self.mod = i[len(i)-2]
            #     descript = ''
            #     for j in i[5:len(i)-2]:
            #         descript = descript+j
            #     self.descript = descript
            # else:
            descript = ''
            for j in i[4:len(i)-1]:
                descript += j
            self.descript = descript



    def show_preim(self):
        # a = (f'{self.name}\n{self.eng_name}')
        
        # if hasattr(self, 'preim'):# and hasattr(self, 'standart'):
        #     a += (f'\n{self.preim}\n')#{self.standart}')
        # a += (f'\n{self.descript}')

        # # if hasattr(self, 'mod'):
        # #     a += (f'\n{self.mod}')
        
        # return a
        return self.all_preim



    @staticmethod
    def locate_preim(x):
        n = Preim.show_all()
        
        finish = ''
        num = []
        finish1 = []
        x = str(x).replace(' ', '').lower()

        # Ищет все подходящие преимущества
        for i in range(len(n)):
            ii = str(n[i]).replace(' ', '').lower()

            if len(ii) >= len(x):
                for j in range(len(x)):
                    if ii[j] == x[j]:
                        finish += ii[j]
                    else:
                        finish = ''
                        break
                if len(finish) == len(x):
                    num.append(i)

            if finish.lower() == x:
                finish1.append(n[i])
                finish = ''
            if str(i).lower() == x:
                break
    
        if len(finish1) == 1:
            finish = finish1[0]
        else: finish = finish1


        # Выбирает единственный навык
        if type(finish) == str: finish = finish
        elif len(finish) == 0: return None
        else:
            # print(f'Найдены навыки {finish}')
            return finish
        


        # Ищет его номер
        # number = None
        # for i in range(259):
        #     f = Preim(i)
        #     if (f.name).lower() == str(finish).lower():
        #         number = i
        #         break
        # return number
        return num[0]



    @staticmethod
    def show_all():
        n = (open('./files/preim_name.txt', 'r', encoding='utf-8')).read().replace("'", '').split(f'\n')
        n = n[0].split(', ')
        n1 = []
        for i in n:
            n1.append(i.split(': ')[0])
        return n1


    @staticmethod
    def open_stat(number):
        n = (open('./files/preim_name.txt', 'r', encoding='utf-8')).read().split(f'\n')
        n = n[0].split(', ')
        n = n[number].split(': ')
        n = n[1].replace('[', '').replace(']', '').split(',')
        for i in range(len(n)):
            if n[i].isdigit():
                n[i] = int(n[i])
        return n

    




class Nedo():
    __slots__ = ('name', 'eng_name', 'nedo', 'descript', 'all_nedo', 'max_count',)

    def __init__(self, n):
        file = (open('./files/nedo.txt', 'r', encoding='utf-8')).read().split(r"¯\_(ツ)_/¯")
        i = file[n].split(f'\n')
        self.max_count = len(file)

        
        self.all_nedo = file[n][1:len(file[n])-1]

        self.name = i[1]
        self.eng_name = i[2]

        
        if (i[3].split(' '))[0] == 'см.' or (i[3].split(' '))[0] == 'Cм.':
            self.descript = i[3:-1]

        else:
            self.nedo = i[3]
            # if (i[len(i)-2].split(' '))[0] == "Модификаторы:":
            #     self.mod = i[len(i)-2]
            #     descript = ''
            #     for j in i[5:len(i)-2]:
            #         descript = descript+j
            #     self.descript = descript
            # else:
            descript = ''
            for j in i[4:len(i)-1]:
                descript += j
            self.descript = descript



    def show_nedo(self):
        return self.all_nedo

    @staticmethod
    def locate_nedo(x):
        n = Nedo.show_all()
        
        finish = ''
        num = []
        finish1 = []
        x = str(x).replace(' ', '').lower()

        # Ищет все подходящие недостатки
        for i in range(len(n)):
            ii = str(n[i]).replace(' ', '').lower()

            if len(ii) >= len(x):
                for j in range(len(x)):
                    if ii[j] == x[j]:
                        finish += ii[j]
                    else:
                        finish = ''
                        break
                if len(finish) == len(x):
                    num.append(i)

            if finish.lower() == x:
                finish1.append(n[i])
                finish = ''
            if str(i).lower() == x:
                break
    
        if len(finish1) == 1:
            finish = finish1[0]
        else: finish = finish1


        # Выбирает единственный навык
        if type(finish) == str: finish = finish
        elif len(finish) == 0: return None
        else:
            # print(f'Найдены навыки {finish}')
            return finish
        

        # Ищет его номер
        # number = None
        # for i in range(259):
        #     f = Preim(i)
        #     if (f.name).lower() == str(finish).lower():
        #         number = i
        #         break
        # return number
        return num[0]



    @staticmethod
    def show_all():
        n = (open('./files/preim_name.txt', 'r', encoding='utf-8')).read().replace("'", '').split(f'\n')
        n = n[2].split(', ')
        n1 = []
        for i in n:
            n1.append(i.split(': ')[0])
        return n1


    @staticmethod
    def open_stat(number):
        n = (open('./files/preim_name.txt', 'r', encoding='utf-8')).read().split(f'\n')
        n = n[2].split(', ')
        n = n[number].split(': ')
        n = n[1].replace('[', '').replace(']', '').split(',')
        for i in range(len(n)):
            if n[i].isdigit():
                n[i] = int(n[i])
        return n





class Attribute():
    def __init__(self, name = "", ST=10, DX=10, IQ=10, HT=10, max = 100):
        self.name = name
        self.max_prise: int = max
        self.player = ''
        
        # основные атрибуты
        self.ST: int = ST
        self.DX: int = DX
        self.IQ: int = IQ
        self.HT: int = HT

        # вычисление стоимости
        self.ST_prise: int = (ST - 10)*10 # СИЛ
        self.DX_prise: int = (DX - 10)*20 # ЛОВ
        self.IQ_prise: int = (IQ - 10)*20 # ИНТ
        self.HT_prise: int = (HT - 10)*10 # ЗД

        # вычисление полной стоимости
        self.nedo_prise: int = 0
        self.skill_prise: int = 0
        self.preim_prise: int = 0
        self.spel_prise: int = 0
        self.bonus_prise: int = 0
        self.prise: int = self.ST_prise + self.DX_prise + self.IQ_prise + self.HT_prise
        self.main_praise: int = self.prise


        # вторичные атрибуты
        self.DMG = Attribute.thrust_dmg(ST) + '/' + Attribute.swing_dmg(ST)
        self.BL: int = int(ST**2/5)
        self.HP: int = ST                # ±2 очка за ±1 ЕЖ
        self.FP: int = HT                # ±3 очков за ±1 ЕУ 
        self.WILL: int = IQ              # ±5 очков за ±1 Воли
        self.PER: int = IQ               # ±5 очков за ±1 Восп
        self.BS = (HT + DX)/4       # ±5 очков за ±0,25 к БС
        self.MOVE: int = int(self.BS//1)      # ±5 очков за ±1 ярд/с

        self.text_name()
        self.text_prise()
        self.text_bonus_prise()

        # дополнительные настройки
        self.weight = False
        self.mag = False
        self.cange_DMG = False

    
    # поля данных
    def text_name(self):
        self.inventary = ''
        self.note1 = ''
        self.note2 = ''
        self.spel = ''

        self.skill = ''
        self.preim = ''
        self.nedo = ''
        
        self.skill_list = ''
        self.preim_list = ''
        self.nedo_list = ''

        self.valuta = 'Деньги'
        self.note1_name = 'Заметки'
        self.note2_name = 'Заметки'


    # цены вторичных атрибутов
    def text_prise(self):
        self.HP_prise = 0           
        self.FP_prise = 0         
        self.WILL_prise = 0        
        self.PER_prise = 0 
        self.BS_prise = 0 
        self.MOVE_prise = 0
        self.DMG_prise = 0


    # текущие значения
    def text_bonus_prise(self):
        self.bonus_DMG = 0
        self.HP_now = self.HP
        self.FP_now = self.FP
        self.now_weight = 0
        self.money = 0


    # Переводит все характеристики в нужный тип данных
    def to_int(self):
        atr = ['IQ', 'HT', 'DX', 'ST', 'ST_prise', 'DX_prise', 'IQ_prise', 'HT_prise', 'nedo_prise', 'spel_prise', 'skill_prise', 'preim_prise', 'prise', 'max_prise', 'main_praise', 'bonus_prise', 'BL', 'HP', 'FP', 'WILL', 'PER', 'MOVE', 'DMG_prise', 'HP_prise', 'FP_prise', 'WILL_prise', 'PER_prise', 'BS_prise', 'MOVE_prise', 'FP_now', 'HP_now', 'money', 'now_weight', 'bonus_DMG']

        for i in atr:
            setattr(self, i, int(float(getattr(self, i))))

        self.BS = float(str(self.BS).replace(',', '.'))



    # Меняет значение вторичной характеристики + считает ее стоимость
    def reset_atr_prise(self, name, value):

        self.to_int()
        j = pd.DataFrame({'name': ['WILL', 'PER', 'BS', 'MOVE', 'HP', 'FP'], 'self': [self.IQ, self.IQ, (self.HT+self.DX)/4, self.BS//1, self.ST, self.HT], 'prise': [5, 5, 20, 5, 2, 3]})


        for i in range(len(j)):
            if name == (j.iloc[i])['name']:
                prise = (value - (j.iloc[i])['self'])*(j.iloc[i])['prise']
                setattr(self, name, value)
                setattr(self, f'{name}_prise', float(prise))

                self.new_bonus_prise()
                return int(getattr(self, f'{name}_prise'))

    # Меняет значение основной характеристики
    def main_atr_prise(self, name, value):
        j = pd.DataFrame({'name': ['ST', 'DX', 'IQ', 'HT'], 'self': [self.ST, self.DX, self.IQ, self.HT], 'prise': [10, 20, 20, 10]})

        for i in range(len(j)):
            if name == (j.iloc[i])['name']:
                prise = (value - 10)*(j.iloc[i])['prise']
                setattr(self, name, value)
                setattr(self, f'{name}_prise', float(prise))
                break
        
        self.reset_atr()
        self.new__main_bonus_prise()
        return getattr(self, f"{name}_prise")


    # Пересчитывает вторичные характеристики (при изменение основных)
    def reset_atr(self):
        self.DMG = Attribute.thrust_dmg(self.ST) + '/' + Attribute.swing_dmg(self.ST)
        self.BL = int(self.ST)**2/5
        
        
        j = pd.DataFrame({'name': ['WILL', 'PER', 'BS', 'MOVE', 'HP', 'FP'], 'self': [self.WILL, self.PER, (self.DX+self.HT)/4, self.MOVE, self.HP, self.FP], 'prise': [5, 5, 20, 5, 2, 3], 'pr0': [0, 0, 0, 0, 0, 0]})
        g = []
    

        for i in range(len(j)):
            if hasattr(self, f'{(j.iloc[i])['name']}_prise'):
                n = getattr(self, f'{(j.iloc[i])['name']}_prise')/((j.iloc[i])['prise'])
                (j.loc[j.name == (j.iloc[i])['name'], 'pr0']) = int64(n*100)
                g.append((j.iloc[i])['name'])
        j['pr0'] = j['pr0']/100
        

        self.HP = self.ST                # ±2 очка за ±1 ЕЖ
        self.FP = self.HT                # ±3 очков за ±1 ЕУ 
        self.WILL = self.IQ              # ±5 очков за ±1 Воли
        self.PER = self.IQ               # ±5 очков за ±1 Восп
        self.BS = (int(self.HT) + int(self.DX))/4  # ±5 очков за ±0,25 к БС
        self.MOVE = (self.BS + float(((j.loc[j['name'] == 'BS'])['pr0']).iloc[0]))//1           # ±5 очков за ±1 ярд/с

        for i in g:
            n = float(((j.loc[j['name'] == i])['pr0']).iloc[0]) + float(getattr(self, i))
            self.reset_atr_prise(i, n)
        


    #Считает цену вторичных характиристик 
    def new_bonus_prise(self):
        self.bonus_prise = 0
        for i in ['WILL', 'PER', 'BS', 'MOVE', 'HP', 'FP']:    
            self.bonus_prise += getattr(self, f'{i}_prise')
            
        self.reset_prise()


    # Считает цену основных характеристие
    def new__main_bonus_prise(self):
        self.main_praise = self.ST_prise + self.DX_prise + self.IQ_prise + self.HT_prise
        self.reset_prise()

    # Считает цену персонажа
    def reset_prise(self):
        self.prise = int(self.main_praise) + int(float(self.bonus_prise)) + int(self.nedo_prise) + int(self.skill_prise) + int(self.preim_prise) + int(self.spel_prise)


    # Изменяет максимум
    def new_max_prise(self, prise):
        if str(prise).find('+') == 0:
            prise = int(str(prise).replace('+', ''))
            self.max_prise += prise
        else:
            self.max_prise = prise


    @staticmethod
    def thrust_dmg(n):
        y = '+0'
        n = int(n)

        if 0 < n <= 18: 
            x = "1к"
            y = sign((-7)+((n+1)//2)) + str((-7)+((n+1)//2))

        elif 18 < n <= 26:
            x = "2к"
            y = sign((-11)+((n+1)//2)) + str((-11)+((n+1)//2))

        elif 26 < n <= 34: 
            x = "3к"
            y = sign((-15)+((n+1)//2)) + str((-15)+((n+1)//2))

        elif 34 < n <= 40: 
            x = "4к"
            y = sign((-19)+((n+1)//2)) + str((-19)+((n+1)//2))

        elif 40 < n < 45: x = "4к+1"

        elif 45 <= n < 55:
            x = '5к'
            y = sign(((n-45)//5)*2) + str(((n-45)//5)*2)

        elif 55 <= n < 60: x = '6к'
        elif 60 <= n < 65: x = '7к-1'
        elif 65 <= n < 70: x = '7к+1'

        elif 70 <= n < 80:
            x = '8к'
            y = sign(((n-70)//5)*2) + str(((n-70)//5)*2)

        elif 80 <= n < 90: 
            x = '9к'
            y = sign(((n-80)//5)*2) + str(((n-80)//5)*2)

        elif 90 <= n < 100:
            x = '10к'
            y = sign(((n-90)//5)*2) + str(((n-90)//5)*2)

        elif n == 100: x = '11к'
        elif n > 100: return str(11+(n-100)//10)+'к'


        if y != '+0': return x+y
        elif y == '+0': return x


    @staticmethod
    def swing_dmg(n):
        y = '+0'
        n = int(n)

        if 0 < n <= 8: 
            x = "1к"
            y = sign((-6)+((n+1)//2)) + str((-6)+((n+1)//2))

        if 8 < n <= 26:
            x = str((n-5)//4) + "к"
            y = sign((n-10)-(n-9)//4*4) + str((n-10)-(n-9)//4*4)

        elif 26 < n <= 30:
            x ="5к"
            y = sign((-13)+((n+1)//2)) + str(-13+((n+1)//2))

        elif 30 < n <= 40:
            x = str((n-7)//8+3)+"к"
            y = sign(((n-33)//2)-((n-31)//8*4))+str(((n-33)//2)-((n-31)//8*4))

        elif 41 <= n < 50: x = '7к+1'
        elif 50 <= n < 55: x = '8к-1'
        elif 55 <= n < 60: x = '8к+1'
        elif 60 <= n < 65: x = '9к'
        elif 65 <= n < 70: x = '9к+2'
        elif 70 <= n < 75: x = '10к'
        elif 75 <= n < 80: x = '10к+2'
        elif 80 <= n < 85: x = '11к'
        elif 85 <= n < 90: x = '11к+2'
        elif 90 <= n < 95: x = '12к'
        elif 95 <= n < 100: x = '12к+2'
        elif n == 100: x = '13к'
        elif n > 100: return str(13+(n-100)//10)+'к'


        if y != '+0': return x+y
        elif y == '+0': return x



    # Показывает характеристики персонажа
    def show_person(self):
        df = pd.DataFrame({' ': ['СИЛ', 'ЛОВ', 'ИНТ', 'ЗД'],
                            '  ': [f'{self.ST} [{int(self.ST_prise)}]', f'{self.DX} [{int(self.DX_prise)}]', f'{self.IQ} [{int(self.IQ_prise)}]', f'{self.HT} [{int(self.HT_prise)}]'],
                                '          ': ['ЕЖ', 'БС', 'воля', 'ЕУ'],
                            '    ': [f'{self.HP} [{int(self.HP_prise)}]', f'{(self.BS)} [{int(self.BS_prise)}]', f'{self.WILL} [{int(self.WILL_prise)}]', f'{self.FP} [{int(self.FP_prise)}]'],
                                '           ': ['повр', 'БД', 'восп', ''],
                            '      ': [self.DMG, f'{int(self.MOVE)} [{int(self.MOVE_prise)}]', f'{self.PER} [{int(self.PER_prise)}]', '']})
        
        df = df.to_string(index=False)

        print(f'{self.name} [{int(self.prise)}/{int(self.max_prise)}] {df} \n', sep='')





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
        file = (open('README.txt', 'r', encoding='utf-8')).read()
        file = file.replace(f"8 888888888o   8 8888      88 88b.             8 8 888888888o\n8 8888    `88. 8 8888      88 88888o.          8 8 8888    `88.\n8 8888     `88 8 8888      88 88Y88888o.       8 8 8888     `88\n8 8888     ,88 8 8888      88 88.`Y888888o.    8 8 8888     ,88\n8 8888.   ,88' 8 8888      88 888o. `Y888888o. 8 8 8888.   ,88'\n8 888888888P'  8 8888      88 888`Y8o. `Y88888o8 8 888888888P'\n8 8888         8 8888      88 888   `Y8o. `Y8888 8 8888\n8 8888         ` 8888     ,8P 888      `Y8o. `Y8 8 8888\n8 8888           8888   ,d8P  888         `Y8o.` 8 8888\n8 8888            `Y88888P'   888            `Yo 8 8888", '████─█─█─█──█─████\n█──█─█─█─██─█─█──█\n████─█─█─█─██─████\n█────█─█─█──█─█───\n█────███─█──█─█───')
        return file




    # @staticmethod
    # def Exterminatus():
    #     os.system('"./anim v0_2/anim.exe"')



    # @@@@@@@@B@@@@@@@@
    # @@@@@@@PYY&@@@@@@
    # @@@@@@5G@#Y&@@@@@
    # @@@@&?Y#B#P7#@@@@
    # @@@&YBP#@&5BYB@@@
    # @@#JB&#YPYB&#JG@@
    # @@BGBGBGPGBGBGG@@



