
# ████─████─█──█─████─███─█───████─█──█─█─█─███────█──█─███─████──████─████─█─█─████─████─███────████─████─████─████─████─████─█───█─█───█
# █──█─█──█─██─█─█──█─█───█───█──█─██─█─█─█─█──────██─█─█───█──██─█──█─█────█─█─█──█─█──█─█──────█──█─█──█─█──█─█────█──█─█──█─██─██─██─██
# ████─████─█─██─█──█─███─█───████─█─██─█─█─███────█─██─███─█──██─█──█─█─██─█─█─████─████─███────████─████─█──█─█─██─████─████─█─█─█─█─█─█
# █────█──█─█──█─█──█─█───█───█──█─█──█─█─█───█────█──█─█───█──██─█──█─█──█─█─█─█─█──█──────█────█────█─█──█──█─█──█─█─█──█──█─█───█─█───█
# █────█──█─█──█─████─███─███─█──█─█──█─███─███────█──█─███─████──████─████─███─█─█──█────███────█────█─█──████─████─█─█──█──█─█───█─█───█


import re
import random
import traceback
import sys
import os

from object import *

from PyQt5.QtWidgets import QApplication, QMainWindow, QFileDialog
from PyQt5 import QtWidgets, QtGui#, QtCore
from PUNP_v1_0_5 import Ui_PUNP 

from text import Ui_text
from skill import Ui_Form
from dice import Ui_dice
from max_prise import Ui_max_prise

from show_window import Ui_info_window
from invent_window import Ui_invent_window
from skill_show import Ui_Skill_show




# ГЛАВНОЕ ОКНО
class MainWindow(QMainWindow):
    person = Attribute()

    def __init__(self):
        super().__init__()
        self.ui = Ui_PUNP()         # Создаем экземпляр класса из design.py
        self.ui.setupUi(self)       # Инициализируем интерфейс

        # сбор данных
        self.errors_file = open(r'./files/errors.txt', 'a', encoding='utf-8') 
        self.work_bekap = open(r'./files/history.txt', 'w', encoding='utf-8')

        self.new_person()           # Создает нового персонажа
        self.skill_list = []        # Лист из навыков для окна поиска 
        self._URL = QFileDialog().directoryUrl().toString()  # Вычисляет url текущей папки

        # дополнительные окна
        self.info_true = False
        self.invent_true = False
        self.preim_stat = False
        self.menu = True

        self.info = ''
        self.info_title = ''

        self._kegel = 10              # Значение текущего кегеля
        self.new_kegel(0)             # Ставит стандартный кегель
        self.show_skill_count()       # Прячет skill_box



        # ДЕЙСТВИЯ В ЛИСТЕ
        # изменение основных данных о персонаже
        self.ui.person_name.textChanged.connect(self.new_person_name)   # имя персонажа
        self.ui.player_name.textChanged.connect(self.new_player_name)   # игрок

        # изменение основных характеристик
        self.ui.ST_box.valueChanged.connect(self.new_text_ST)           # СИЛ
        self.ui.DX_box.valueChanged.connect(self.new_text_DX)           # ЛОВ
        self.ui.IQ_box.valueChanged.connect(self.new_text_IQ)           # ИНТ
        self.ui.HT_box.valueChanged.connect(self.new_text_HT)           # ЗД

        # изменение вторичных характеристик
        self.ui.HP_box.valueChanged.connect(self.new_text_HP)           # ЕЖ (ХП)
        self.ui.FP_box.valueChanged.connect(self.new_text_FP)           # ЕУ
        self.ui.WILL_box.valueChanged.connect(self.new_text_WILL)       # воля
        self.ui.PER_box.valueChanged.connect(self.new_text_PER)         # воспр
        self.ui.BS_box.valueChanged.connect(self.new_text_BS)           # БС
        self.ui.MOVE_box.valueChanged.connect(self.new_text_MOVE)       # БД

        self.ui.DMG_box.valueChanged.connect(self.new_text_DMG)

        # изменение цены
        self.ui.skill_box.valueChanged.connect(self.skill_value)        # умения
        self.ui.preim_box.valueChanged.connect(self.preim_value)        # преимущества
        self.ui.nedo_box.valueChanged.connect(self.nedo_value)          # недостатки
        self.ui.spel_box.valueChanged.connect(self.new_spel)            # заклинания

        # нажатие кнопок
        self.ui.skill_show_button.clicked.connect(self.info_locate)        # поиск навыков
        # self.ui.weight_button.clicked.connect(self.weight_manage)           # нагрузка

        self.ui.new_skill_button.clicked.connect(self.new_skill)
        self.ui.person_skill_show_button.clicked.connect(self.info_skill_locate)

        self.ui.new_preim_button.clicked.connect(self.new_preim)
        self.ui.person_preim_show_button.clicked.connect(self.info_preim_locate)

        self.ui.new_nedo_button.clicked.connect(self.new_nedo)
        self.ui.person_nedo_show_button.clicked.connect(self.info_nedo_locate)

        # ползунки
        self.ui.HP_slider.valueChanged.connect(self.new_HP_now)             # ЕЖ (ХП)
        self.ui.FP_slider.valueChanged.connect(self.new_FP_now)             # ЕУ

        # изменение бонусных элементов интерфейса
        self.ui.skill_show.textChanged.connect(self.new_info_title)
        self.ui.weight_box.valueChanged.connect(self.weight_change)

        #RANDOM
        self.ui.actiorand_dice.triggered.connect(self.rand_dice)
        self.ui.action_rand_pers.triggered.connect(self.rand_person)

        self.ui.action_rand_skill.triggered.connect(self.rand_skills)
        self.ui.action_rand_preim.triggered.connect(self.rand_preims)
        self.ui.action_rand_nedo.triggered.connect(self.rand_nedos)
        self.ui.action_rand_atrs.triggered.connect(self.rand_atrs)

        self.ui.action1_20.triggered.connect(self.rand_dice_20)
        self.ui.action3_6.triggered.connect(self.rand_dice_3_6)
        self.ui.action1_4.triggered.connect(self.rand_dice_4)
        self.ui.action1_6.triggered.connect(self.rand_dice_6)
        self.ui.action1_10.triggered.connect(self.rand_dice_10)
        self.ui.action1_12.triggered.connect(self.rand_dice_12)
        self.ui.action1_100.triggered.connect(self.rand_dice_100)
        self.ui.action1_8.triggered.connect(self.rand_dice_8)



        # МЕНЮ
        # файл
        self.ui.actionOpen.triggered.connect(self.open)
        self.ui.actionSave.triggered.connect(self.save)
        self.ui.actionSave_as.triggered.connect(self.save_as)
        self.ui.actionNew.triggered.connect(self.new_person)
        self.ui.action_to_txt.triggered.connect(self.to_txt)

        self.ui.action_kegl_plus.triggered.connect(self.plus)
        self.ui.action_kegl_minus.triggered.connect(self.minus)

        # settings
        # выбираемые
        self.ui.action_mag.toggled.connect(self.magichnost)
        self.ui.action_cange_DMG.toggled.connect(self.cange_DMG)
        self.ui.action_weight.toggled.connect(self.show_weight)
        self.ui.action_preim_stat.toggled.connect(self.cange_prise_stat)
        self.ui.show_skill_count.toggled.connect(self.show_skill_count)

        self.ui.action_info.toggled.connect(self.show_info)
        self.ui.action_invent.toggled.connect(self.show_invent)
        self.ui.show_skill.triggered.connect(self.show_skill_ivent)

        # изменение значений
        self.ui.action_valuta.triggered.connect(self.set_valuta)
        self.ui.money_box.valueChanged.connect(self.new_money)
        self.ui.action_max_prise.triggered.connect(self.new_max_prise)
        self.ui.action_rename_notes_1.triggered.connect(self.notes_1)
        self.ui.action_rename_notes_2.triggered.connect(self.notes_2)





    # РАБОТА С ФАЙЛОМ
    def new_person(self):
        try:
            self.person = Attribute()

            self.__OPEN = False
            self.opens()

        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')


    def open(self):
        try:
            Save = self.save_cheak()
            if not(Save):
                reply = QtWidgets.QMessageBox.question(self, 'Сохранение персонажа', "Персонаж не был сохранен. Сохранить?", QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No | QtWidgets.QMessageBox.Cancel)
                if reply == QtWidgets.QMessageBox.Yes:
                    self.save()
                if reply == QtWidgets.QMessageBox.Cancel:
                    return False


            self.__OPEN = False
            file = QFileDialog.getOpenFileName(self, "Open file", self._URL, "(*.punp)")
            
            if file == ('', ''): return False

            self._URL = QFileDialog().directoryUrl().toString()
            self.file = list(file)[0]
            file = (open(file[0], 'r', encoding='utf-8')).read()


            a = re.findall(r'.+[{][\S][^}]+[}]', file)
            b = re.findall(r'.+[{][0-9A-zА-я ][]+[}]', file)

            for n in a, b:
                for i in n:
                    j = str(i).split(" = ")
                    s = ''
                    for n in range(len(j)-1):
                        if n > 0 and j[-1] != j[n]: s += ' = '
                        s += j[n+1]

                    j[1] = s
                    if j[1] == '{ }': j[1] = '{}'
                    setattr(self.person, j[0], j[1].replace('{', '').replace('}', ''))


            self.__OPEN = True
            self.opens()

            self.person.to_int()
            self.save()
            print(self.person.__dict__)


        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')


    def open_as(self, file):
        try:
            self.__OPEN = False
            print('file:', file)

            self._URL = QFileDialog().directoryUrl().toString()
            self.file = list(file)[0]
            file = (open(file, 'r', encoding='utf-8')).read()
            print('self._URL', self._URL)

            a = re.findall(r'.+[{][\S][^}]+[}]', file)
            b = re.findall(r'.+[{][0-9A-zА-я ][]+[}]', file)

            for n in a, b:
                for i in n:
                    j = str(i).split(" = ")
                    s = ''
                    for n in range(len(j)-1):
                        if n > 0 and j[-1] != j[n]: s += ' = '
                        s += j[n+1]

                    j[1] = s
                    if j[1] == '{ }': j[1] = '{}'
                    setattr(self.person, j[0], j[1].replace('{', '').replace('}', ''))


            self.__OPEN = True
            self.opens()

            self.person.to_int()
            self.save()
            print(self.person.__dict__)


        except Exception as error:
            print(error)
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')


    def save(self):
        try:
            self.person.to_int()

            if self.__OPEN == True:
                file = self.file
            else:
                file = QFileDialog.getSaveFileName(self, "Save file", self._URL, "(*.punp)")
                if file == ('', ''): return False

            self._URL = QFileDialog().directoryUrl().toString()

            result = self.save_event()
            
            if self.__OPEN == True:
                file = open(file, 'w', encoding='utf-8')
            else:
                self.file = list(file)[0]
                file = open(list(file)[0], 'w', encoding='utf-8')      
                self.__OPEN = True

        
            file.write(result)
            print('- person was save')

        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')


    def save_event(self):
        # try:
            keys = list(vars(self.person))
            
            self.person.inventary = self.ui.inventaty_list.toPlainText()
            self.person.note1 = self.ui.notes_list.toPlainText()
            self.person.note2 = self.ui.notes_list_2.toPlainText()
            self.person.spel = self.ui.spel_list.toPlainText()

            self.person.skill = self.ui.skills_list.toPlainText()
            self.person.preim = self.ui.preim_list.toPlainText()
            self.person.nedo = self.ui.nedo_list.toPlainText()

            result = ""
            for i in keys:
                setattr(self.person, i, str(getattr(self.person, i)).replace('{', '❴').replace('}','❵'))
                if len(getattr(self.person, i)) == 0:
                    infa = f'{i} = ' + '{ }' + f'\n'
                else:
                    if type(getattr(self.person, i)) != str and i != self.person.BS:
                        infa = f'{i} = ' + '{' + str(int(getattr(self.person, i))) + '}' + f'\n'
                    else:
                        infa = f'{i} = ' + '{' + str(getattr(self.person, i)) + '}' + f'\n'
                result += infa

            return result

        # except Exception as error:
        #     self.errors_file.write(f' - {traceback.format_exc()}\n\n')


    def save_as(self):
        self.__OPEN = False
        self.save()
        

    def opens(self):
        try:
            self.person.to_int()

            self.ui.player_name.setText(self.person.player)
            self.ui.person_name.setText(self.person.name)

            self.ui.ST_box.setValue(int(self.person.ST))
            # self.person.ST_prise = 0
            self.ui.DX_box.setValue(int(self.person.DX))
            self.ui.IQ_box.setValue(int(self.person.IQ))
            self.ui.HT_box.setValue(int(self.person.HT))

            self.ui.ST_prise_label.setText(f'[{self.person.ST_prise}]')
            self.ui.DX_prise_label.setText(f'[{self.person.DX_prise}]')
            self.ui.IQ_prise_label.setText(f'[{self.person.IQ_prise}]')
            self.ui.HT_prise_label.setText(f'[{self.person.HT_prise}]')


            # ST
            self.ui.DMG_prise_label.setText(self.person.DMG)
            self.ui.HP_box.setValue(int(self.person.HP)) 
            self.ui.HP_prise_label.setText(f'[{int(self.person.HP_prise)}]')

            # HT
            self.ui.FP_box.setValue(int(self.person.FP))
            self.ui.FP_prise_label.setText(f'[{int(self.person.FP_prise)}]')
            # IQ
            self.ui.PER_box.setValue(int(self.person.PER))
            self.ui.PER_prise_label.setText(f'[{int(self.person.PER_prise)}]')
            self.ui.WILL_box.setValue(int(self.person.WILL))
            self.ui.WILL_prise_label.setText(f'[{int(self.person.WILL_prise)}]')
            # HT+DX
            self.ui.BS_box.setValue(float(str(self.person.BS).replace(',', '.')))
            self.ui.BS_prise_label.setText(f'[{int(self.person.BS_prise)}]')
            # BS
            self.ui.MOVE_box.setValue(int(self.person.MOVE))
            self.ui.MOVE_prise_label.setText(f'[{int(self.person.MOVE_prise)}]')



            self.ui.inventaty_list.setText(self.person.inventary)
            self.ui.notes_list.setText(self.person.note1)
            self.ui.notes_list_2.setText(self.person.note2)
            self.ui.spel_list.setText(self.person.spel)

            self.ui.skills_list.setText(self.person.skill)
            self.ui.preim_list.setText(self.person.preim)
            self.ui.nedo_list.setText(self.person.nedo)

            self.ui.person_skill_show.addItems(self.person.skill_list.split(', '))
            self.ui.person_preim_show.addItems(self.person.preim_list.split(', '))
            self.ui.person_nedo_show.addItems(self.person.nedo_list.split(', '))
            

            self.ui.skill_box.setValue(int(self.person.skill_prise))
            self.ui.skill_atrs.setText(f'[{self.person.skill_prise}]')
            self.ui.preim_box.setValue(int(self.person.preim_prise))
            self.ui.preim_atrs.setText(f'[{self.person.preim_prise}]')
            self.ui.nedo_box.setValue(int(self.person.nedo_prise))
            self.ui.nedo_atrs.setText(f'[{self.person.nedo_prise}]')

            self.ui.person_skill_show.clear()
            self.ui.person_skill_show.addItems(self.person.skill_list.split('\n')[0:-1])
            self.ui.person_preim_show.clear()
            self.ui.person_preim_show.addItems(self.person.preim_list.split('\n')[0:-1])
            self.ui.person_nedo_show.clear()
            self.ui.person_nedo_show.addItems(self.person.nedo_list.split('\n')[0:-1])


            self.ui.person_attrs.setText(f'[{int(self.person.prise)}/{int(self.person.max_prise)}]')


            self.ui.HP_slider.setValue(self.person.HP_now)
            self.ui.FP_slider.setValue(self.person.FP_now)

            self.ui.HP_value.setText(f'{self.person.HP_now}/{int(self.person.HP)}')
            self.ui.FP_value.setText(f'{self.person.FP_now}/{int(self.person.FP)}')


            self.ui.money_box.setValue(self.person.money)
            self.ui.money_label.setText(self.person.valuta)

            self.ui.spel_atrs.setText(f'[{self.person.spel_prise}]')
            self.ui.spel_box.setValue(self.person.spel_prise)

            self.ui.notes_label.setText(self.person.note1_name)
            self.ui.notes_label_2.setText(self.person.note2_name)

            self.ui.weight_label.setText(f'{self.ui.weight_box.value()}/{self.person.BL}')


            if str(self.person.mag) == 'False':
                self.ui.spel_label.setText('Заметки')
                self.ui.spel_atrs.hide()
                self.ui.spel_box.hide()
            else:
                self.ui.spel_label.setText('Заклинания')
                self.ui.spel_atrs.show()
                self.ui.spel_box.show()
            if str(self.person.mag) != str(self.ui.action_mag.isChecked()):
                self.ui.action_mag.trigger()


            if str(self.person.cange_DMG) == 'False':
                self.ui.DMG_box.hide()
            else:
                self.ui.DMG_box.show()
            if str(self.person.cange_DMG) != str(self.ui.action_cange_DMG.isChecked()):
                self.ui.action_cange_DMG.trigger()


            if str(self.person.weight) == 'False':
                # self.ui.weight_button.hide()
                self.ui.weight_label.hide()
                self.ui.weight_box.hide()
            else:
                # self.ui.weight_button.show()
                self.ui.weight_label.show()
                self.ui.weight_box.show()
            if str(self.person.weight) != str(self.ui.action_weight.isChecked()):
                self.ui.action_weight.trigger()
        
        
        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')


    def to_txt(self):
        try:
            if self.__OPEN:
                file = QFileDialog.getSaveFileName(self, "Save file", self.file.replace('.punp', ''), "(*.txt)")
            else:
                file = QFileDialog.getSaveFileName(self, "Save file", self._URL + '/.txt', "(*.txt)")
            if file == ('', ''): return False

            self._URL = QFileDialog().directoryUrl().toString()
            file = open(list(file)[0], 'w', encoding='utf-8')


            text = f'{self.person.name} [{self.person.prise}/{self.person.max_prise}]\n'
            text += f'        атрибуты [{int(self.person.main_praise+self.person.bonus_prise)}]:\n'
            if self.person.DMG_prise != 0:
                text += f'СИЛ {self.person.ST} [{int(self.person.ST_prise)}]        ЕЖ {self.person.HP_now}/{self.person.HP} [{int(self.person.HP_prise)}]	  повр {self.person.DMG} {int(self.person.DMG_prise)}\n'
            else:
                text += f'СИЛ {self.person.ST} [{int(self.person.ST_prise)}]        ЕЖ {self.person.HP_now}/{self.person.HP} [{int(self.person.HP_prise)}]	  повр {self.person.DMG}\n'
            text += f'ЛОВ {self.person.DX} [{int(self.person.DX_prise)}]        БC {self.person.BS} [{int(self.person.BS_prise)}]        БД {self.person.MOVE} [{int(self.person.MOVE_prise)}]\n'
            text += f'ИН {self.person.IQ} [{int(self.person.IQ_prise)}]        воля {self.person.WILL} [{int(self.person.WILL_prise)}]      восп {self.person.PER} [{int(self.person.PER_prise)}]\n'
            text += f'ЗД {self.person.HT} [{int(self.person.HT_prise)}]        ЕУ {self.person.FP_now}/{self.person.FP} [{int(self.person.FP_prise)}]\n\n'
        
            text += f'        преимущества[{self.person.preim_prise}]:\n'
            text += f'{self.ui.preim_list.toPlainText()}\n\n'
            text += f'        недостатки[{self.person.nedo_prise}]:\n'
            text += f'{self.ui.nedo_list.toPlainText()}\n\n'
            text += f'        умения[{self.person.skill_prise}]:\n'
            text += f'{self.ui.skills_list.toPlainText()}\n\n'


            if str(self.person.weight) == "True":
                text += f'        Инвентарь [{self.person.now_weight}/{self.person.BL}]:\n'
            else:
                text += f'        Инвентарь:\n'
            text += f'{self.ui.inventaty_list.toPlainText()}\n\n'

            if self.ui.notes_list.toPlainText() != "":
                text += f'        {self.person.note1_name}:\n'
                text += f'{self.ui.notes_list.toPlainText()}\n\n'

            if self.ui.notes_list_2.toPlainText() != "":
                text += f'        {self.person.note2_name}:\n'
                text += f'{self.ui.notes_list_2.toPlainText()}\n\n'

            if self.ui.spel_list.toPlainText() != "":
                if str(self.person.mag) == 'True':
                    text += f'        Заклинания [{self.person.spel_prise}]:\n'
                else:
                    text += f'        Заметки:\n'
                text += f'{self.ui.spel_list.toPlainText()}\n\n'

            # print(text)
            file.write(text)

        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')


    # ИЗМЕНИНИЕ ПОЛЕЙ
    def new_person_name(self):
        self.person.name = self.ui.person_name.text()

    def new_player_name(self):
        self.person.player = self.ui.player_name.text()

    def new_info_title(self):
        self.info_title = self.ui.skill_show.text()



    # ЦЕНА ПЕРСОНАЖА
    def all_prise(self):
        self.ui.person_attrs.setText(f'[{int(self.person.prise)}/{int(self.person.max_prise)}]')
        self.person.to_int()

    def skill_value(self):
        self.person.skill_prise = self.ui.skill_box.value()
        self.person.reset_prise()
        self.ui.skill_atrs.setText(f'[{self.person.skill_prise}]')
        
        self.all_prise()

    def preim_value(self):
        self.person.preim_prise = self.ui.preim_box.value()
        self.person.reset_prise()
        self.ui.preim_atrs.setText(f'[{self.person.preim_prise}]')
        
        self.all_prise()

    def nedo_value(self):
        self.person.nedo_prise = self.ui.nedo_box.value()
        self.person.reset_prise()
        self.ui.nedo_atrs.setText(f'[{self.person.nedo_prise}]')
        
        self.all_prise()

    # основные характеристики
    def new_text_ST(self):
        HP_now = self.person.HP_now
        HP = self.person.HP
        
        self.ui.ST_prise_label.setText(f'[{self.person.main_atr_prise('ST', self.ui.ST_box.value())}]')
        self.ui.DMG_prise_label.setText(f'[{self.person.DMG}]')
        # self.ui.HP_prise_label.setText(f'[{self.person.HP_prise}]')
        self.ui.HP_box.setValue(int(self.person.HP))
        self.person.ST_prise = int((self.ui.ST_box.value()-10)*10)
        self.weight_change()

        self.ui.HP_slider.setMaximum(self.person.HP)
        self.person.HP_now = HP_now + (self.person.HP - HP)
        self.ui.HP_slider.setValue(self.person.HP_now)
        if self.person.ST == 10:
            self.person.ST_prise = 0

        self.all_prise()

    def new_text_DX(self):
        self.ui.DX_prise_label.setText(f'[{self.person.main_atr_prise('DX', self.ui.DX_box.value())}]')
        self.ui.BS_box.setValue(self.person.BS)
        # self.ui.BS_prise_label.setText(f'[{int(self.person.BS_prise)}]')
        # self.ui.MOVE_box.setValue(int(self.person.MOVE))
        # self.ui.MOVE_prise_label.setText(f'[{int(self.person.MOVE_prise)}]')

        self.all_prise()

    def new_text_IQ(self):
        self.ui.IQ_prise_label.setText(f'[{self.person.main_atr_prise('IQ', self.ui.IQ_box.value())}]')
        self.ui.PER_box.setValue(int(self.person.PER))
        self.ui.WILL_box.setValue(int(self.person.WILL))

        self.all_prise()

    def new_text_HT(self):
        FP_now = self.person.FP_now
        FP = self.person.FP

        self.ui.HT_prise_label.setText(f'[{self.person.main_atr_prise('HT', self.ui.HT_box.value())}]')
        self.ui.FP_prise_label.setText(f'[{int(self.person.FP_prise)}]')
        self.ui.FP_box.setValue(int(self.person.FP))
        self.ui.BS_box.setValue(self.person.BS)

        self.ui.FP_slider.setMaximum(int(self.person.FP))
        self.person.FP_now = int(FP_now + (self.person.FP - FP))
        self.ui.FP_slider.setValue(self.person.FP_now)

        self.all_prise()
        
    # вторичные характеристики
    def new_text_MOVE(self):
        self.ui.MOVE_prise_label.setText(f'[{self.person.reset_atr_prise('MOVE', self.ui.MOVE_box.value())}]')
        self.all_prise()

    def new_text_BS(self):
        self.ui.BS_prise_label.setText(f'[{self.person.reset_atr_prise('BS', self.ui.BS_box.value())}]')
        self.person.MOVE = int(self.person.BS//1 + self.person.MOVE_prise/5)
        self.ui.MOVE_box.setValue(self.person.MOVE)

        self.all_prise()

    def new_text_PER(self):
        self.ui.PER_prise_label.setText(f'[{self.person.reset_atr_prise('PER', self.ui.PER_box.value())}]')
        self.all_prise()

    def new_text_WILL(self):
        self.ui.WILL_prise_label.setText(f'[{self.person.reset_atr_prise('WILL', self.ui.WILL_box.value())}]')
        self.all_prise()

    def new_text_FP(self):
        FP_now = self.person.FP_now
        FP = self.person.FP

        self.ui.FP_prise_label.setText(f'[{(self.person.reset_atr_prise('FP', self.ui.FP_box.value()))}]')
        self.ui.FP_slider.setMaximum(self.person.FP)
        self.person.FP_now = int(FP_now + (self.person.FP - FP))
        self.ui.FP_slider.setValue(self.person.FP_now)

        self.all_prise()

    def new_text_HP(self):
        HP_now = self.person.HP_now
        HP = self.person.HP

        self.ui.HP_prise_label.setText(f'[{self.person.reset_atr_prise('HP', self.ui.HP_box.value())}]')
        self.ui.HP_slider.setMaximum(self.person.HP)
        self.person.HP_now = HP_now + (self.person.HP - HP)
        self.ui.HP_slider.setValue(self.person.HP_now)

        self.all_prise()

    def new_text_DMG(self):
        self.person.bonus_DMG = self.ui.DMG_box.value()
        self.person.DMG = Attribute.thrust_dmg(self.person.ST + self.person.bonus_DMG) + '/' + Attribute.swing_dmg(self.person.ST + self.person.bonus_DMG)
        self.ui.DMG_prise_label.setText(self.person.DMG)

    def new_spel(self):
        self.person.spel_prise = self.ui.spel_box.value()
        self.ui.spel_atrs.setText(f'[{self.person.spel_prise}]')
        self.person.reset_prise()

        self.all_prise()



    # ИЗМЕНЕНИЕ ЗНАЧЕНИЙ
    # ползунки
    def new_HP_now(self):
        self.person.HP_now = self.ui.HP_slider.value()
        self.ui.HP_value.setText(f'{self.person.HP_now}/{self.person.HP}')

    def new_FP_now(self):
        self.person.FP_now = self.ui.FP_slider.value()
        self.ui.FP_value.setText(f'{self.person.FP_now}/{int(self.person.FP)}')

    # деньги
    def new_money(self):
        self.person.money = self.ui.money_box.value()
    
    # вес
    def weight_change(self):
        self.person.now_weight = self.ui.weight_box.value()
        self.ui.weight_label.setText(f'{self.ui.weight_box.value()}/{self.person.BL}')

        if self.invent_true:
            self.invent_name.weight_change()



    # ПОИСК НАВЫКОВ
    def text_lower(self, num):
        try:
            if num == 1:
                com = self.ui.skill_show.text()
            elif num == 2:
                com = self.ui.new_skill.text()
            elif num == 3:
                com = self.ui.new_preim.text()
            elif num == 4:
                com = self.ui.new_nedo.text()
            else: return None

            com = re.findall('[А-я]|[/†💪🏼🧠🤝👽↯*()]|[A-z]|[0-9]', com)
            
            com1 = ''
            for j in com:
                if re.findall('[А-Я]|[A-Z]', j): com1 += j[0].lower()
                else: com1 += j
            return com1
        
        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')
        

    def pasxalca_work(self, name):
        print(f' - info_locate finish works\n     pasxalca "{name}" located')
        self.work_bekap.write(f' - info_locate finish works\n     pasxalca "{name}" located\n\n')

    def info_locate(self, dop = False):
        try:
            com = self.text_lower(1)
            print(f' - info_locate start works: {com}')
            self.work_bekap.write(f' - info_locate start works: {com}\n')

            com1 = com.replace('/', '').replace('†', '')
            if com1 == 'witred':
                self.info = Pasxalca.witred()
                self.pasxalca_work(com1)
                self.new_info()
            elif com1 == 'panoelanus':
                self.info = Pasxalca.PanoElanus()
                self.pasxalca_work(com1)
                self.new_info()
            elif com1 == 'd3':
                self.info = Pasxalca.D3()
                self.pasxalca_work(com1)
                self.new_info()
            elif com1 == 'punp':
                    self.info = Pasxalca.PUNP()
                    self.pasxalca_work(com1)
                    self.new_info()
                # elif com == 'exterminatus':
                #     Pasxalca.Exterminatus()
            

            else:
                i = self.skill_locate(com)
                j = self.preim_locate(com)
                u = self.nedo_locate(com)

                # Обработка исключений
                if type(i) == int and Skills(i).name == dop: j, u = None, None
                elif type(j) == int and Preim(j).name == dop: i, u = None, None
                elif type(u) == int and Nedo(u).name == dop: i, j = None, None

                if j == None and i == None and u == None: 
                    self.info = 'Навык не найден'
                elif type(j) == int and i == None and u == None:
                    f = Preim(j)
                    self.info = f'Преимущество\n{f.show_preim()}'
                elif type(i) == int and j == None and u == None:
                    f = Skills(i)
                    self.info = f'Умение\n{f.show_skill()}'
                elif type(u) == int and j == None and i == None:
                    f = Nedo(u)
                    self.info = f'Недостаток\n{f.show_nedo()}'


                skill_list = []
                if type(i) == list or type(j) == list or type(u) == list:
                    for n in i, j, u:
                        if type(n) == int:
                            if n == i:
                                skill_list.append(Skills(n).name)
                            elif n == j:
                                skill_list.append(Preim(n).name)
                            else:
                                skill_list.append(Nedo(n).name)
                        elif type(n) == list:
                            skill_list += n
                else:
                    num = 0
                    for n in i,j,u:
                        if type(n) == int: num +=1
                    if num == 1: skill_list = int((str(i) + str(j) + str(u)).replace('None', ''))
                    else:
                        if i != None:
                            skill_list.append(Skills(i).name)
                        if j != None:
                            skill_list.append(Preim(j).name)
                        if u != None:
                            skill_list.append(Nedo(u).name)


                if type(skill_list) == list and len(skill_list) > 0:
                    self.skill_window = Skill_form()
                    self.skill_window.show()
                    self.skill_list = skill_list
                    self.skill_window.show_txt(Skill_form.txt())

                
                if self.info_true: self.info_name.new_info()
                else: self.new_info()

                print(f' - info_locate finish works\n      result: "{self.ui.skill_browse.toPlainText()}"')
            self.work_bekap.write(f' - info_locate finish works\n      result: "{self.ui.skill_browse.toPlainText()}"\n\n')

        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')


    def skill_locate(self, com):
        i = Skills.locate_skill(com)
        return i
    
    def preim_locate(self, com):
        j = Preim.locate_preim(com)
        return j
    
    def nedo_locate(self, com):
        j = Nedo.locate_nedo(com)
        return j
            

    def new_info(self):
        if self.info_true:
            self.info_name.new_info()
        else:
            self.ui.skill_browse.setPlainText(self.info)

    # УМЕНИЯ
    def new_skill(self):
        try:
            self.start_messenge('skill')
            com = self.text_lower(2)
            i = self.skill_locate(com)
            
            if type(i) == int:
                f = Skills(i)
                prise = self.ui.new_skill_box.value()
                stat = Skills.open_stat(i)
                stat = Skills.good_stat(stat[1], prise)
                if stat == False: return False
                name = f.name
            else: return None


            if self.ui.skills_list.toPlainText().count(name) > 0:
                text = self.ui.skills_list.toPlainText().split('\n')
                text.sort()
                for i in range(len(text)):
                    if text[i].count(name) > 0:
                        prise_old = int(text[i].split('[')[1].split(']')[0])
                        dop_text = (text[i].split('[')[1].replace(f'{prise_old}]', ''))
                        self.ui.skill_box.setValue(self.ui.skill_box.value() - prise_old + prise)
                        text[i] = '-_-'
                        break

                text1 = ''
                for i in range(len(text)):
                    if text[i] == '': text1 += ''
                    elif text[i] != '-_-':
                        text1 += f'{text[i]}\n'
                    else:
                        if prise != 0:
                            text1 += f'{name} {stat} [{prise}]{dop_text}\n'
                        else:
                            i = self.ui.person_skill_show.findText(name)
                            self.ui.person_skill_show.removeItem(i)

                            self.person.skill_list = self.person.skill_list.replace(f'{name}\n', '')
                            
                text = text1
                self.ui.skills_list.setText(text)


            else:
                if prise == 0: return False
                text = self.ui.skills_list.toPlainText().split('\n')
                text.append(f'{name} {stat} [{prise}]')
                text.sort()
                
                text1 = ''
                for i in range(len(text)):
                    if text[i] == '': text1 += ''
                    else:
                        text1 += f'{text[i]}\n'
                text = text1
                self.ui.skills_list.setText(text)
                self.ui.skill_box.setValue(self.ui.skill_box.value() + prise)
                self.ui.person_skill_show.removeItem(self.ui.person_skill_show.findText(''))

                self.ui.person_skill_show.addItem(name)
                self.ui.person_skill_show.model().sort(0)

                self.person.skill_list += f'{name}\n'

            self.list_change('skills', self.ui.skills_list.toPlainText())

        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')


    def info_skill_locate(self):
        text = self.ui.skill_show.text()
        self.ui.skill_show.setText(self.ui.person_skill_show.currentText())
        self.info_locate(self.ui.person_skill_show.currentText())
        self.ui.skill_show.setText(text)

    # ПРЕИМУЩЕСТВА
    def new_preim(self):
        try:
            self.start_messenge('preim')
            com = self.text_lower(3)
            i = self.preim_locate(com)
            
            if type(i) == int:
                f = Preim(i)
                prise = self.ui.new_preim_box.value()
                name = f.name
            else: return None

            
            if self.ui.preim_list.toPlainText().count(name) > 0:
                if not(self.preim_stat) and prise != 0:
                    stat = Preim.open_stat(i)
                    res = False
                    for n in stat:
                        if type(n) == int:
                            if self.ui.new_preim_box.value() == n:
                                res = True
                        if type(n) == str:
                            n = int(n.replace('+', ''))
                            if self.ui.new_preim_box.value() % n == 0:
                                res = True
                    if not(res): return False

                text = self.ui.preim_list.toPlainText().split('\n')
                text.sort()
                for i in range(len(text)):
                    if text[i].count(name) > 0:
                        prise_old = int(text[i].split('[')[1].split(']')[0])
                        dop_text = (text[i].split('[')[1].replace(f'{prise_old}]', ''))
                        self.ui.preim_box.setValue(self.ui.preim_box.value() - prise_old + prise)
                        text[i] = '-_-'
                        break

                text1 = ''
                for i in range(len(text)):
                    if text[i] == '': text1 += ''
                    elif text[i] != '-_-':
                        text1 += f'{text[i]}\n'
                    else:
                        if prise != 0:
                            text1 += f'{name} [{prise}]{dop_text}\n'
                        else:
                            i = self.ui.person_preim_show.findText(name)
                            self.ui.person_preim_show.removeItem(i)

                            self.person.preim_list = self.person.preim_list.replace(f'{name}\n', '')
                            
                text = text1
                self.ui.preim_list.setText(text)


            else:
                if prise == 0: return False
                text = self.ui.preim_list.toPlainText().split('\n')
                text.append(f'{name} [{prise}]')
                text.sort()
                
                text1 = ''
                for i in range(len(text)):
                    if text[i] == '': text1 += ''
                    else:
                        text1 += f'{text[i]}\n'
                text = text1
                self.ui.preim_list.setText(text)
                self.ui.preim_box.setValue(self.ui.preim_box.value() + prise)
                self.ui.person_preim_show.removeItem(self.ui.person_preim_show.findText(''))

                self.ui.person_preim_show.addItem(name)
                self.ui.person_preim_show.model().sort(0)

                self.person.preim_list += f'{name}\n'

                self.list_change('preim', self.ui.preim_list.toPlainText())
        
        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')
        

    def info_preim_locate(self):
        text = self.ui.skill_show.text()
        self.ui.skill_show.setText(self.ui.person_preim_show.currentText())
        self.info_locate(self.ui.person_preim_show.currentText())
        self.ui.skill_show.setText(text)

    def cange_prise_stat(self):
        self.preim_stat = not(self.preim_stat)

    def show_skill_count(self):
        if self.ui.show_skill_count.isChecked():
            self.ui.skill_box.show()
            self.ui.preim_box.show()
            self.ui.nedo_box.show()
        else:
            self.ui.skill_box.hide()
            self.ui.preim_box.hide()
            self.ui.nedo_box.hide()

    # НЕДОСТАТКИ
    def new_nedo(self):
        try:
            self.start_messenge('nedo')
            com = self.text_lower(4)
            i = self.nedo_locate(com)
            
            if type(i) == int:
                f = Nedo(i)
                prise = self.ui.new_nedo_box.value()
                name = f.name
            else: return None

            
            if self.ui.nedo_list.toPlainText().count(name) > 0:
                if not(self.preim_stat) and prise != 0:
                    stat = Nedo.open_stat(i)
                    res = False

                    for n in stat:
                        if type(n) == int:
                            if self.ui.new_nedo_box.value() == n:
                                res = True
                        if type(n) == str:
                            n = int(n.replace('+', ''))
                            if self.ui.new_nedo_box.value() % n == 0:
                                res = True
                    if not(res): return False

                text = self.ui.nedo_list.toPlainText().split('\n')
                text.sort()
                for i in range(len(text)):
                    if text[i].count(name) > 0:
                        prise_old = int(text[i].split('[')[1].split(']')[0])
                        dop_text = (text[i].split('[')[1].replace(f'{prise_old}]', ''))
                        self.ui.nedo_box.setValue(self.ui.nedo_box.value() - prise_old + prise)
                        text[i] = '-_-'
                        break

                text1 = ''
                for i in range(len(text)):
                    if text[i] == '': text1 += ''
                    elif text[i] != '-_-':
                        text1 += f'{text[i]}\n'
                    else:
                        if prise != 0:
                            text1 += f'{name} [{prise}]{dop_text}\n'
                        else:
                            i = self.ui.person_nedo_show.findText(name)
                            self.ui.person_nedo_show.removeItem(i)

                            self.person.nedo_list = self.person.nedo_list.replace(f'{name}\n', '')
                            
                text = text1
                self.ui.nedo_list.setText(text)


            else:
                if prise == 0: return False
                text = self.ui.nedo_list.toPlainText().split('\n')
                text.append(f'{name} [{prise}]')
                text.sort()
                
                text1 = ''
                for i in range(len(text)):
                    if text[i] == '': text1 += ''
                    else:
                        text1 += f'{text[i]}\n'
                text = text1
                self.ui.nedo_list.setText(text)
                self.ui.nedo_box.setValue(self.ui.nedo_box.value() + prise)
                self.ui.person_nedo_show.removeItem(self.ui.person_nedo_show.findText(''))

                self.ui.person_nedo_show.addItem(name)
                self.ui.person_nedo_show.model().sort(0)

                self.person.nedo_list += f'{name}\n'

            self.list_change('nedo', self.ui.nedo_list.toPlainText())

        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')


    def info_nedo_locate(self):
        text = self.ui.skill_show.text()
        self.ui.skill_show.setText(self.ui.person_nedo_show.currentText())
        self.info_locate(self.ui.person_nedo_show.currentText())
        self.ui.skill_show.setText(text)


    def list_change(self, name, text):
        print(f' - {name}_list chaneged\n       new {name}_list:\n"{text}"')
        self.work_bekap.write(f' - {name}_list chaneged\n       new {name}_list:\n"{text}"\n\n')

    def start_messenge(self, name):
        print(f' - new_{name} start works')
        self.work_bekap.write(f' - new_{name} start works\n')


    # НЕСТАНДАРТНЫЕ ФОРМЫ
    # магичность
    def magichnost(self):
        self.person.mag = self.ui.action_mag.isChecked()
        
        if self.person.mag:
            self.ui.spel_label.setText('Заклинания')
            self.ui.spel_atrs.show()
            self.ui.spel_box.show()
        else:
            self.ui.spel_label.setText('Заметки')
            self.ui.spel_atrs.hide()
            self.ui.spel_box.hide()

    # нестандартное повр
    def cange_DMG(self):
        try:
            self.person.cange_DMG = self.ui.action_cange_DMG.isChecked()
            
            if self.person.cange_DMG:
                self.ui.DMG_box.show()
                self.new_text_DMG()
            else:
                self.ui.DMG_box.hide()
                self.person.DMG = Attribute.thrust_dmg(self.person.ST) + '/' + Attribute.swing_dmg(self.person.ST)
                self.ui.DMG_prise_label.setText(self.person.DMG)

        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')


    # вес
    def show_weight(self):
        self.person.weight = self.ui.action_weight.isChecked()
        if self.invent_true:
            self.invent_name.show_weight()    
        else:            
            if self.person.weight:
                self.ui.weight_box.show()
                # self.ui.weight_button.show()
                self.ui.weight_label.show()
            else:
                self.ui.weight_box.hide()
                # self.ui.weight_button.hide()
                self.ui.weight_label.hide()


    # НОВЫЕ ОКНА
    def set_valuta(self):
        try:
            self.valuta_window = Valuta_form()
            self.valuta_window.show()

        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')

    # переиминовать заметки 1
    def notes_1(self):
        try:
            self.notes_1_name = Note_1_form()
            self.notes_1_name.show()

        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')

    # переиминовать заметки 2
    def notes_2(self):
        try:
            self.notes_2_name = Note_2_form()
            self.notes_2_name.show()

        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')

    # новая максимальная цена
    def new_max_prise(self):
        try:
            self.max_prise_window = Max_prise_form()
            self.max_prise_window.show()

        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')

    # переносит поиск навыков в отдельное окно
    def show_info(self):
        try:
            self.info_name = Info_form()
            self.info_true = self.ui.action_info.isChecked()
            
            if self.info_true:
                self.ui.skill_show.hide()
                self.ui.skill_show_button.hide()
                self.ui.skill_browse.hide()
                self.ui.line_4.hide()

                self.info_name.show()
            else:
                self.ui.skill_show.show()
                self.ui.skill_show_button.show()
                self.ui.skill_browse.show()
                self.ui.line_4.show()

        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')

    # переносит инвентарь в отдельное окно
    def show_invent(self):
        try:
            self.invent_name = Invent_form()
            self.invent_true = self.ui.action_invent.isChecked()
            
            if self.invent_true:
                self.ui.inventaty_list.hide()
                self.ui.inventary_label.hide()
                self.ui.weight_box.hide()
                self.ui.weight_label.hide()

                self.invent_name.show()
            else:
                self.ui.inventaty_list.show()
                self.ui.inventary_label.show()
                
                self.show_weight()

        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')

    # вызывает окно для броска кубиков
    def rand_dice(self):
        try:
            self.dice_window = Dice_form()
            self.dice_window.show()
        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')

    # вызывает окно с описаниями навыков
    def show_skill_ivent(self):
        try:
            self.show_skill_ivent_window = Skill_show_form()
            self.show_skill_ivent_window.show()
        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')



    # RANDOM
    def rand_person(self):
        try:
            self.person.to_int()
            max_prise = self.person.max_prise
            self.new_person()
            self.person.max_prise = max_prise
            
            self.rand_nedo()
            
            percent = 20
            per = percent
            a = [0, 0, 0]
            i = 0
            # 
            while percent != 0:
                i += 1
                res = random.randint(0, percent)
                percent -= res
                a[(i-1)%3] += res
            
                # print(percent, a, res, (i-1)%3)

            proc = (self.person.max_prise - self.ui.nedo_box.value()) // per
            ost = (self.person.max_prise - self.ui.nedo_box.value()) - proc*per
            print(f"proc: {proc}, ost: {ost}, a: {a}")

            skill_prise = a[0] * proc + ost
            preim_prise = a[1] * proc
            atr_prise = a[2] * proc

            print(f'max_prise: {max_prise}, skill_prise: {skill_prise}, preim_prise: {preim_prise}, atr_prise: {atr_prise}')

            if atr_prise != 0:
                self.rand_atr(atr_prise)
                print(self.person.prise)
            if skill_prise != 0:
                self.rand_skill(skill_prise)
                print(self.person.prise)
            if preim_prise != 0:
                self.rand_preim(preim_prise)
                print(self.person.prise)
            self.rand_name()
        
        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')


    def rand_name(self):
        try:
            file = (open('./files/preim_name.txt', 'r', encoding='utf-8')).read().split('\n')
            name = f'{file[6].split(', ')[random.randint(0, len(file[6].split(', '))-1)]} {file[7].split(', ')[random.randint(0, len(file[7].split(', '))-1)]}'

            self.ui.person_name.setText(name)

        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')


    def rand_atr(self, atr_prise):
        try:
            self.person.to_int()
            atr = []
            max_prise = atr_prise
            atr_name = ['ST', 'DX', 'IQ', 'HT', 'HP', 'BS', 'WILL', 'FP', 'MOVE', 'PER']
            atr_prise_list = [10, 20, 20, 10, 2, 5, 5, 3, 5, 5]

            i = 0
            while atr_prise > 1 and i < 50:
                i += 1
                num = random.randint(0, len(atr_name)-1)

                if atr_prise // atr_prise_list[num] > 0:
                    prise = random.randint(1, int(atr_prise//atr_prise_list[num])) * atr_prise_list[num]
                    atr_prise -= prise

                    setattr(self.person, f'{atr_name[num]}_prise', prise + getattr(self.person, f'{atr_name[num]}_prise'))
                    if atr_name[num] == 'BS':
                        setattr(self.person, f'{atr_name[num]}', getattr(self.person, f'{atr_name[num]}') + prise//atr_prise_list[num]*0.25)
                    else:
                        setattr(self.person, f'{atr_name[num]}', getattr(self.person, f'{atr_name[num]}') + prise//atr_prise_list[num])

            
            self.person.to_int()
            
            nedo = self.ui.nedo_list.toPlainText()

            self.opens()
            self.ui.nedo_list.setText(nedo)
            
            self.person.new__main_bonus_prise()
            self.new_text_ST()

            self.ui.FP_slider.setValue(int(self.person.FP))
            self.ui.HP_slider.setValue(int(self.person.HP))

        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')
        



    def rand_skill(self, skill_prise):
        try:
            file = (open('./files/preim_name.txt', 'r', encoding='utf-8')).read().split('\n')[1].split(', ')
            skill = []
            n, i = 0, 0
            while skill_prise > 0 and i < len(file)//3*2:
                i += 1
                number = random.randint(0, len(file)-1)
                skill.append(file[number])
                file.pop(number)

                prise = random.randint(1, 16)
                while not(prise == 1 or prise == 2 or prise % 4 == 0):
                    prise = random.randint(1, 16)
                    while skill_prise - prise < 0: prise = random.randint(1, 16)
                skill_prise -= prise

                if skill_prise < 0:
                    skill_prise += prise
                else:
                    self.ui.new_skill.setText(skill[n].split(': ')[0])
                    self.ui.new_skill_box.setValue(prise)
                    self.new_skill()
                    n += 1
                
            self.ui.new_skill.clear()
            self.ui.new_skill_box.setValue(0)

        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')


    def rand_preim(self, preim_prise):
        try:
            file = (open('./files/preim_name.txt', 'r', encoding='utf-8')).read().split('\n')[0].split(', ')
            preim = []

            n, i = 0, 0
            while preim_prise > 0 and i < len(file)//3*2:
                i += 1
                number = random.randint(0, len(file)-1)
                preim.append(file[random.randint(0, len(file)-1)])
                file.pop(number)
            
        
                prise_num = preim[n].split(': ')[1].split(',')[random.randint(0, len(preim[n].split(': ')[1].split(','))-1)].replace('[', '').replace(']', '')    
                if prise_num.count('+') > 0:
                    prise_num = int(prise_num.replace('+', '')) * random.randint(0, 10)
                prise = int(prise_num)
                
                num = 0
                while preim_prise - prise < 0:
                    num += 1
                    prise_num = preim[n].split(': ')[1].split(',')[random.randint(0, len(preim[n].split(': ')[1].split(','))-1)].replace('[', '').replace(']', '')    
                    if prise_num.count('+') > 0:
                        prise_num = int(prise_num.replace('+', '')) * random.randint(0, 10)
                    prise = int(prise_num)
                    if num > 3: break
                
                
                preim_prise -= prise
                if preim_prise < 0:
                    preim_prise += prise
                else:        
                    self.ui.new_preim.setText(preim[n].split(': ')[0])
                    self.ui.new_preim_box.setValue(prise)
                    self.new_preim()
                n += 1
                
            self.ui.new_preim.clear()
            self.ui.new_preim_box.setValue(0)

        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')

    
    def rand_nedo(self):
        try:
            file = (open('./files/preim_name.txt', 'r', encoding='utf-8')).read().split('\n')[2].split(', ')

            nedo_count = random.randint(0, 10)
            nedo_prise = 0

            nedo = []
            n = 0
            for i in range(nedo_count):
                number = random.randint(0, len(file)-1)
                nedo.append(file[number])
                print('- - - - - - - - -  - - - - -', file[number])
                file.pop(number)
                prise = ((nedo[n].split(': ')[1].replace('[', '').replace(']', '').split(',')[random.randint(0, len(nedo[n].split(': ')[1].split(','))-1)]))
                print(prise)
                if prise.count('+') > 0:
                    prise = int(prise.replace('+', '')) * random.randint(0, 10)
                prise = int(prise)
                nedo_prise += prise

                if nedo_prise*(-1) > self.person.max_prise*(2/3):
                    break

                self.ui.new_nedo.setText(nedo[n].split(': ')[0])
                self.ui.new_nedo_box.setValue(prise)
                self.new_nedo()
                n += 1

            self.ui.new_nedo.clear()
            self.ui.new_nedo_box.setValue(0)

        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')


    def rand_skills(self):
        max_prise = self.person.max_prise
        self.new_person()
        self.person.max_prise = max_prise
        self.rand_skill(self.person.max_prise)

    def rand_preims(self):
        max_prise = self.person.max_prise
        self.new_person()
        self.person.max_prise = max_prise
        self.rand_preim(self.person.max_prise)

    def rand_nedos(self):
        max_prise = self.person.max_prise
        self.new_person()
        self.person.max_prise = max_prise
        self.rand_nedo()

    def rand_atrs(self):
        max_prise = self.person.max_prise
        self.new_person()
        self.person.max_prise = max_prise
        print(self.person.max_prise)
        self.rand_atr(self.person.max_prise)


    def rand_dice_20(self):
        self.rand_dice_n(1, 20)

    def rand_dice_3_6(self):
        self.rand_dice_n(3, 6)

    def rand_dice_4(self):
        self.rand_dice_n(1, 4)

    def rand_dice_6(self):
        self.rand_dice_n(1, 6)

    def rand_dice_8(self):
        self.rand_dice_n(1, 8)

    def rand_dice_10(self):
        self.rand_dice_n(1, 10)

    def rand_dice_12(self):
        self.rand_dice_n(1, 12)

    def rand_dice_100(self):
        self.rand_dice_n(1, 100)

    # кидает стандартные кубики
    def rand_dice_n(self, num, dice):
        res = 0
        text = ''

        if num > 1:
            for i in range(num):
                dn = random.randint(1, dice)
                text += f'На кубике к{dice} выпало: {dn}\n'
                res += dn
            self.info = f'{text}\nРезультат броска {res}'
            self.new_info()

        else:
            self.info = f'На кубике к{dice} выпало: {random.randint(1, dice)}'
            self.new_info()




    # ИЗМЕНЕНИЕ ТЕКСТА
    def new_kegel(self, n):
        try:
            if self._kegel + n > 0:
                self._kegel += n
                font = QtGui.QFont()
                font.setPointSize(int(self._kegel))
                
                #normal
                name = [self.ui.skills_list, self.ui.preim_list, self.ui.nedo_list, self.ui.inventaty_list, self.ui.notes_list, self.ui.notes_list_2, self.ui.spel_list, self.ui.skill_browse, self.ui.person_name, self.ui.player_name, self.ui.person_attrs, self.ui.spel_atrs, self.ui.weight_label, self.ui.skill_atrs, self.ui.preim_atrs, self.ui.nedo_atrs, self.ui.ST_prise_label, self.ui.DX_prise_label, self.ui.IQ_prise_label, self.ui.HP_prise_label, self.ui.HT_prise_label, self.ui.BS_prise_label, self.ui.HP_prise_label, self.ui.WILL_prise_label, self.ui.FP_prise_label, self.ui.DMG_prise_label, self.ui.MOVE_prise_label, self.ui.PER_prise_label, self.ui.new_skill, self.ui.new_nedo, self.ui.new_preim, self.ui.spel_box, self.ui.money_box, self.ui.weight_box, self.ui.new_nedo_box, self.ui.new_skill_box, self.ui.new_preim_box, self.ui.nedo_box, self.ui.skill_box, self.ui.preim_box, self.ui.ST_box, self.ui.DX_box, self.ui.IQ_box, self.ui.HP_box, self.ui.HT_box, self.ui.BS_box, self.ui.HP_box, self.ui.WILL_box, self.ui.FP_box, self.ui.DMG_box, self.ui.MOVE_box, self.ui.PER_box, self.ui.HP_value, self.ui.FP_value, self.ui.skill_show, self.ui.skill_show_button, self.ui.person_skill_show, self.ui.person_nedo_show, self.ui.person_preim_show, self.ui.person_skill_show_button, self.ui.person_preim_show_button, self.ui.person_nedo_show_button, self.ui.new_skill_button, self.ui.new_preim_button, self.ui.new_nedo_button]
                for i in name:
                    i.setFont(font)
            
                #bold
                font.setBold(True)

                name = [self.ui.name, self.ui.player, self.ui.ST_label, self.ui.DX_label, self.ui.IQ_label, self.ui.HP_label, self.ui.HT_label, self.ui.BS_label, self.ui.HP_label, self.ui.WILL_label, self.ui.FP_label, self.ui.DMG_label, self.ui.MOVE_label, self.ui.PER_label, self.ui.inventary_label, self.ui.notes_label, self.ui.notes_label_2, self.ui.spel_label, self.ui.nedo_label, self.ui.preim_label, self.ui.skill_label, self.ui.money_label]
                for i in name:
                    i.setFont(font)
                    
                    
        

        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')

    # увеличивает кегель текста
    def plus(self):
        self.new_kegel(1)
        
    # уменьшает кегель текста
    def minus(self):
        self.new_kegel(-1)



    # ЗАКРЫТИЕ ПРОГРАММЫ
    def save_cheak(self):
        try:
            Save = False

            if self.person.__dict__ == Attribute().__dict__:
                Save = True

            elif self.__OPEN == True:
                file = self.file
                result = self.save_event()
                

                save_file = open(file, 'r', encoding='utf-8')
                save_file = save_file.read()

                print(result, '\n', save_file, sep='')
                print(len(result), len(save_file))
                if save_file == result:
                    print('- file was saved')
                    Save = True
                    
            return Save

        except Exception as error:
            self.errors_file.write(f' - {traceback.format_exc()}\n\n')


    def closeEvent(self, event):
        Save = self.save_cheak()

        if not(Save):
            reply = QtWidgets.QMessageBox.question(self, 'Сохранение персонажа', "Персонаж не был сохранен. Сохранить?", QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No | QtWidgets.QMessageBox.Cancel)
            if reply == QtWidgets.QMessageBox.Yes:
                self.save()
                print('- list is saved')
            elif reply == QtWidgets.QMessageBox.No:
                print('ну и ладно')
            else:
                event.ignore()

        self.work_bekap.close()
        QApplication.closeAllWindows()









# ДОПОЛНИТЕЛЬНЫЕ ОКНА
class Skill_form(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super(Skill_form, self).__init__(parent)
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.information_window = Ui_Form() # если передать родителя, и установить Modality = True, окно будет модальным

        self.ui.skill_number_button.clicked.connect(self.show_one_skill)
        
        self.ui.listWidget.itemDoubleClicked.connect(self.show_one_skill)

    @staticmethod
    def txt():
        i = window.skill_list
        return i

    def show_txt(self, text):
        self.ui.listWidget.addItems(text)

    def show_one_skill(self):
        j = self.ui.listWidget.currentRow()
        text = window.ui.skill_show.text()
        window.ui.skill_show.setText(window.skill_list[j])
        window.info_locate(window.skill_list[j])
        window.ui.skill_show.setText(text)
        self.close()



class Valuta_form(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super(Valuta_form, self).__init__(parent)
        self.ui = Ui_text()
        self.ui.setupUi(self)

        self.information_window = Ui_text() # если передать родителя, и установить Modality = True, окно будет модальным
        
        self.ui.buttonBox.accepted.connect(self.text)
        self.ui.buttonBox.rejected.connect(self.canel)

        self.ui.lineEdit.returnPressed.connect(self.text)


    def text(self):
        text = self.ui.lineEdit.text()
        window.ui.money_label.setText(text)
        window.person.valuta = text
        self.close()

    def canel(self):
        self.close()



class Note_1_form(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super(Note_1_form, self).__init__(parent)
        self.ui = Ui_text()
        self.ui.setupUi(self)

        self.ui.label.setText('Введите название поля:')
        self.ui.lineEdit.setText(window.person.note1_name)
        self.ui.lineEdit.selectAll()

        self.information_window = Ui_text() # если передать родителя, и установить Modality = True, окно будет модальным
        
        self.ui.buttonBox.accepted.connect(self.text)
        self.ui.buttonBox.rejected.connect(self.canel)

        self.ui.lineEdit.returnPressed.connect(self.text)


    def text(self):
        text = self.ui.lineEdit.text()
        window.ui.notes_label.setText(text)
        window.person.note1_name = text
        self.close()

    def canel(self):
        self.close()



class Note_2_form(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super(Note_2_form, self).__init__(parent)
        self.ui = Ui_text()
        self.ui.setupUi(self)

        self.ui.label.setText('Введите название поля:')
        self.ui.lineEdit.setText(window.person.note2_name)
        self.ui.lineEdit.selectAll()

        self.information_window = Ui_text() # если передать родителя, и установить Modality = True, окно будет модальным
        
        self.ui.buttonBox.accepted.connect(self.text)
        self.ui.buttonBox.rejected.connect(self.canel)

        self.ui.lineEdit.returnPressed.connect(self.text)


    def text(self):
        text = self.ui.lineEdit.text()
        window.ui.notes_label_2.setText(text)
        window.person.note2_name = text
        self.close()

    def canel(self):
        self.close()



class Dice_form(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super(Dice_form, self).__init__(parent)
        self.ui = Ui_dice()
        self.ui.setupUi(self)

        self.information_window = Ui_dice() # если передать родителя, и установить Modality = True, окно будет модальным
        
        self.ui.rand_dice_button.clicked.connect(self.rand)


    def rand(self):
        dice_number = self.ui.rand_dice_number_box.value()
        dice = self.ui.rand_dice_box.value()
        res = 0
        text = ''

        for i in range(dice_number):
            dn = random.randint(1, dice)
            text += f'На кубике к{dice} выпало: {dn}\n'
            res += dn

        self.ui.rand_dice_browse.setPlainText(text)
        self.ui.rand_dice_result_label.setText(f'Результат броска: {res}')
        


class Max_prise_form(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super(Max_prise_form, self).__init__(parent)
        self.ui = Ui_max_prise()
        self.ui.setupUi(self)

        self.information_window = Ui_max_prise() # если передать родителя, и установить Modality = True, окно будет модальным
        self.ui.spinBox.setValue(window.person.max_prise)

        self.ui.buttonBox.accepted.connect(self.text)
        self.ui.buttonBox.rejected.connect(self.canel)



    def text(self):
        prise = self.ui.spinBox.value()
        window.ui.person_attrs.setText(f'{window.person.prise}/{prise}')
        window.person.max_prise = prise
        self.close()

    def canel(self):
        self.close()



class Info_form(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super(Info_form, self).__init__(parent)
        self.ui = Ui_info_window()
        self.ui.setupUi(self)

        self.information_window = Ui_info_window() # если передать родителя, и установить Modality = True, окно будет модальным

        self.ui.skill_browse.setPlainText(window.info)
        self.ui.skill_show.setText(window.info_title)
        
        self.ui.clear_button.clicked.connect(self.clear)
        self.ui.back_button.clicked.connect(self.back)

        self.ui.skill_show_button.clicked.connect(self.skill_locate)
        self.ui.skill_show.textChanged.connect(self.new_info_title)


    def closeEvent(self, event):
        self.back()
        # event.accept()

    def clear(self):
        window.info = ''
        self.ui.skill_browse.clear()
        window.info_title = ''
        self.ui.skill_show.clear()

    def back(self):
        window.ui.skill_show.setText(window.info_title)
        window.ui.skill_browse.setPlainText(window.info)
        window.ui.action_info.toggle()


    def new_info_title(self):
        window.info_title = self.ui.skill_show.text()

    def new_info(self):
        self.ui.skill_browse.setPlainText(window.info)

    def skill_locate(self):
        window.ui.skill_show.setText(self.ui.skill_show.text())
        window.info_locate()
        


class Invent_form(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super(Invent_form, self).__init__(parent)
        self.ui = Ui_invent_window()
        self.ui.setupUi(self)

        self.information_window = Ui_invent_window() # если передать родителя, и установить Modality = True, окно будет модальным

        self.inventary = window.ui.inventaty_list.toPlainText()
        self.ui.textEdit.setText(self.inventary)
        self.ui.weight_box.setValue(window.person.now_weight)
        self.ui.weight_label.setText(f'{self.ui.weight_box.value()}/{window.person.BL}')
        self.show_weight()

        self.ui.back_button.clicked.connect(self.back)
        self.ui.weight_box.valueChanged.connect(self.weight_change)

        self.ui.textEdit.textChanged.connect(self.new_invent)


        

    def closeEvent(self, event):
        self.back()
        # event.accept()

    def back(self):
        window.ui.inventaty_list.setText(self.inventary)
        window.ui.action_invent.toggle()
        window.show_weight()
        window.ui.weight_box.setValue(window.person.now_weight)


    def weight_change(self):
        window.person.now_weight = self.ui.weight_box.value()
        self.ui.weight_label.setText(f'{self.ui.weight_box.value()}/{window.person.BL}')


    def new_invent(self):
        self.inventary = self.ui.textEdit.toPlainText()
        window.ui.inventaty_list.setText(self.inventary)


    def show_weight(self):
        window.person.weight = window.ui.action_weight.isChecked()
        
        if window.person.weight:
            self.ui.weight_box.show()
            # self.ui.weight_button.show()
            self.ui.weight_label.show()
        else:
            self.ui.weight_box.hide()
            # self.ui.weight_button.hide()
            self.ui.weight_label.hide()


    def cange_weight(self):
        self.ui.weight_box.value()

    # def weight_manage(self):
    #     window.weight_manage()



class Skill_show_form(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super(Skill_show_form, self).__init__(parent)
        self.ui = Ui_Skill_show()
        self.ui.setupUi(self)

        self.information_window = Ui_Skill_show() # если передать родителя, и установить Modality = True, окно будет модальным

        self.ui.comboBox.currentTextChanged.connect(self.change_skill)
        self.change_skill()

        self.ui.back.clicked.connect(self.back)
        self.ui.next.clicked.connect(self.next)
        # self.ui.
   

    def change_skill(self):
        self.i = 0
        if self.ui.comboBox.currentText() == 'Умения': f = Skills(self.i)
        elif self.ui.comboBox.currentText() == 'Преимущества': f = Preim(self.i)
        else: f = Nedo(self.i)

        self.max_number = f.max_count
        self.change_skill_show(self.i)


    def change_skill_show(self, i):
        try:
            if self.ui.comboBox.currentText() == 'Умения':
                f = Skills(i)
                # self.info = f'Умение\n{f.show_skill()}'
                self.info = f.show_skill()
                
            elif self.ui.comboBox.currentText() == 'Преимущества':
                f = Preim(i)
                # self.info = f'Преимущество\n{f.show_preim()}'
                self.info = f.show_preim()
                
            else:
                f = Nedo(i)
                # self.info = f'Недостаток\n{f.show_nedo()}'
                self.info = f.show_nedo()

            self.ui.text_edit.setPlainText(self.info)

        except Exception as error:
            window.errors_file.write(f' - {traceback.format_exc()}\n\n')


    def back(self):
        if 0 < self.i:
            print(self.i)
            self.i -= 1
            self.change_skill_show(self.i)

    def next(self):
        if self.i < self.max_number:
            self.i += 1
            self.change_skill_show(self.i)



# ЗАПУСК ОКНА
try:
    file_path = os.path.abspath(__file__)
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
    
    if getattr(sys, 'frozen', False) and file_path[-3:] != '.py':
        application_path = os.path.dirname(sys.executable)
        Open = True
        print(getattr(sys, 'frozen', False), 'file +')

    elif file_path[-3:] != '.py':
        application_path = os.path.dirname(sys.executable)
        Open = False
        print(getattr(sys, 'frozen', False), 'file -')

    else:
        application_path = os.path.dirname(os.path.abspath(__file__))
        Open = False
        print(getattr(sys, 'frozen', False), 'file -py')

    application_path = application_path.replace(r'\_internal', '')
    print('file_path:', file_path)
    print('application_path:', application_path)

    os.chdir(application_path)
    app = QApplication(sys.argv)
    window = MainWindow()

    app.setWindowIcon(QtGui.QIcon('/icon/icon.ico'))
    app.setStyle('Fusion')

    if Open == True:
        window.open_as(file_path)
    
    window.show()
    sys.exit(app.exec())


except Exception as error:
    print('f')
    try:
        file = open('./files/errors.txt', 'a', encoding='utf-8')
        # file.write(f' - {repr(error)}\n')
        file.write(f' - {traceback.format_exc()}\n')
        file.close()
    except Exception as file_error:
        print(file_error)
        file = open('./files/errors.txt', 'w', encoding='utf-8')
        file.close()
    
    # print(f' - {error}')
    traceback.print_exc()

finally:
    print(' - PanoElanus Universal Nedogurps Program end works')
    file_res = open('./files/history.txt', 'a', encoding='utf-8')
    file_res.write(' - PanoElanus Universal Nedogurps Program end works')


