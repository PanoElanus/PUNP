
# Импорт библиотее
import re
import traceback
import sys
import os
import random

# # Импорт классов
# from old.skills_preim_nedo import *
# from old.attribute import *
# from old.info_locate import Locate_skill


# Импорт библеотеки pyqt5
from PyQt5.QtWidgets import QApplication, QMainWindow, QFileDialog
from PyQt5 import QtWidgets, QtGui, QtCore
from PyQt5.QtMultimedia import QSound

# Импорт сборки PUNPа
from Ui_PUNP import Ui_PUNP 

# # Импорт сборок допокон
# from old.wiget_window import Ui_text, Ui_Skill_Form, Dice_form, Ui_info_window, Ui_invent_window, Ui_Skill_show, Ui_Create_skill_menu, Ui_Dark_theme
# from old.DM_list import Ui_DM_list
# from old.help import Help_show_form, Start_list
from old.attribute import Attribute

from PUNP_menubar import PUNP_menu_file, PUNP_menu_person, PUNP_menu_settings, PUNP_toolBar, PUNP_menu_random


# ГЛАВНОЕ ОКНО
class PUNP_window(QMainWindow):
    person = Attribute()

    def __init__(self):
        super().__init__()

        # сбор данных
        self._errors_file = open(r"./files/errors.txt", 'a', encoding='utf-8') 
        self._work_bekap = open(r"./files/history.txt", 'w', encoding='utf-8')

        # интерфейс
        self.ui = Ui_PUNP(lambda x='standart': self._ERROR(x))         # Создаем экземпляр класса из design.py
        self.ui.setupUi(self)       # Инициализируем интерфейс


        # дополнительные окна
        self.info_true = False
        self.invent_true = False
        self.preim_stat = False
        self.menu = True

        self.info = ''
        self.info_title = ''

        self._kegel = 10                            # Значение текущего кегеля
        self._font = QtGui.QFont()
        self.new_kegel(0)                           # Ставит стандартный кегель
        self.ui.action_show_skill_count.toggle()    # Прячет skill_box
        self.ui.action_skill_redact.toggle()        # Прячет форму свободной редактуры навыков

        # Устанавливает тему
        self.icon = False
        self.theme_setting_open(True)

        self.menu_fail      = PUNP_menu_file.PUNP_menu_FILE(self)
        self.menu_settings  = PUNP_menu_settings.PUNP_menu_SETTINGS(self)
        self.menu_random    = PUNP_menu_random.PUNP_menu_RANDOM(self)
        self.toolBar        = PUNP_toolBar.PUNP_ToolBar(self)





    # ОБРАБОТКА ОШИБОК
    def _ERROR(self, type="standart"):
        print(f"- {type}_error")
        self._errors_file.write(f' - {traceback.format_exc()}\n\n')
        print(f' - {traceback.format_exc()}\n\n')
        # self.error()




    # вес
    def show_weight(self):
        try:
            self.person.weight = self.ui.action_weight.isChecked()
            if self.invent_true:
                self.invent_name.show_weight()    
            else:            
                if self.person.weight:
                    self.ui.weight_box.show()
                    self.ui.weight_label.show()
                else:
                    self.ui.weight_box.hide()
                    self.ui.weight_label.hide()

        except BaseException:
            self._ERROR("show_weight")




    def skill_show_self(self):
        try:
            if self.ui.action_skill_redact.isChecked():
                for j in ["skill", "preim", "nedo"]:
                    text = ""
                    name = getattr(self.ui, f"one_{j}_label").text().split("\n")
                    skill_value = self.ui.one_skill_skill_label.text().split("\n")
                    prise = getattr(self.ui, f"one_{j}_prise").text().split("\n")

                    comment = getattr(self.ui, f"one_{j}_description").toPlainText().split("\n")
                    while len(comment) < len(name): comment.append("")

                    for i in range(len(name)):
                        if j == "skill": text_i = [name[i], skill_value[i], prise[i], comment[i]]
                        else: text_i = [name[i], prise[i], comment[i]]

                        text += " ".join(text_i) + "\n"

                    getattr(self.ui, f"{j}_list").setText(text)

            else:
                for j in ["skill", "preim", "nedo"]:
                    text = getattr(self.ui, f"{j}_list").toPlainText().split("\n")
                    skill = {}
                    prise = {}
                    comment = {}

                    for i in range(len(text)):
                        if text[i].find(" ") > 1:
                            text[i] = text[i].split('[')
                            if j == "skill": 
                                name = ' '.join(text[i][0].split(" ")[0:-2])
                                skill_value = text[i][0].split(" ")[-2]
                                prise_i = int(text[i][1].split("]")[0])
                                comment_i = text[i][1].replace(f"{prise_i}] ", "").replace(f"{prise_i}]", "")

                            else:
                                name = ' '.join(text[i][0].split(" ")[0:-1])
                                prise_i = int(text[i][1].split("]")[0])
                                comment_i = text[i][1].replace(f"{prise_i}] ", "").replace(f"{prise_i}]", "")
                            

                            skill[name] = skill_value
                            prise[name] = f"[{str(prise_i)}]"
                            comment[name] = comment_i


                    name = list(skill.keys())
                    skill_value = list(skill.values())
                    prise = list(prise.values())
                    comment = list(comment.values())
                    # print(prise, "\n".join(prise))

                    getattr(self.ui, f"one_{j}_label").setText("\n".join(name))
                    if j == "skill": getattr(self.ui, f"one_{j}_skill_label").setText("\n".join(skill_value))
                    getattr(self.ui, f"one_{j}_prise").setText("\n".join(prise))
                    getattr(self.ui, f"one_{j}_description").setText("\n".join(comment))


        except BaseException:
            self._ERROR("skill_show_self")


        
        # # try:
        # #     if os.path.isfile("./files/theme_setting.txt"):
        # #         file = open("./files/theme_setting.txt", 'r', encoding='utf-8').read().split('\n')
        # #         if len(file) >= 7: #тема
        # #             for i in file[0:7]:
        # #                 setattr(self, i.split(" = ")[0], i.split(" = ")[1])
        # #             self.theme_change(self.main_background_color, self.text_color, self.line_color, self.dop_background_color, self.list_background_color, self.tool_bar_color, self.selection_color) 
                
        # #             if len(file) >= 8:  # шрифт
        # #                 self.ui.kegel_box.setEditText(file[7].split(" = ")[1])
        # #                 self.castom_font(file[7].split(" = ")[1])

        # #                 if len(file) >= 9: # кегель
        # #                     self.ui.kegel_combo_box.setValue(float(file[8].split(" = ")[1]))
        # #                     self.new_box_kagel()

        # #     else: self.standart_theme()

        # # except BaseException  as error:
        # #     self._ERROR

        # # Звук для ошибок
        # try:
        #     self.error_sound = QSound("sounds/error_sound.wav")
        # except BaseException  as error:
        #     self.error_sound = None
        #     self._ERROR


        # self.new_person()           # Создает нового персонажа
        # self.skill_list = []        # Лист из навыков для окна поиска 
        # self._URL = QFileDialog().directoryUrl().toString()  # Вычисляет url текущей папки


        # self.start_list = Start_list()
        # if self.start_list.text[0] == "-": 
        #     self.start_list.show()
        #     self.start_list.castom_color(self.main_background_color, self.text_color, self.line_color, self.dop_background_color, self.list_background_color, self.tool_bar_color, self.selection_color)
        #     self.start_list.castom_font(self._font, self._kegel)
        # else: delattr(self, "start_list")


        # ДЕЙСТВИЯ В ЛИСТЕ




        # # # ДЕЙСТВИЯ В ЛИСТЕ
        # # # изменение основных данных о персонаже
        # self.ui.person_name.textChanged.connect(self.new_person_name)   # имя персонажа
        # self.ui.player_name.textChanged.connect(self.new_player_name)   # игрок

        # # изменение основных характеристик
        # self.ui.ST_box.valueChanged.connect(self.new_text_ST)           # СИЛ
        # self.ui.DX_box.valueChanged.connect(self.new_text_DX)           # ЛОВ
        # self.ui.IQ_box.valueChanged.connect(self.new_text_IQ)           # ИНТ
        # self.ui.HT_box.valueChanged.connect(self.new_text_HT)           # ЗД

        # # изменение вторичных характеристик
        # self.ui.HP_box.valueChanged.connect(self.new_text_HP)           # ЕЖ (ХП)
        # self.ui.FP_box.valueChanged.connect(self.new_text_FP)           # ЕУ
        # self.ui.WILL_box.valueChanged.connect(self.new_text_WILL)       # воля
        # self.ui.PER_box.valueChanged.connect(self.new_text_PER)         # воспр
        # self.ui.BS_box.valueChanged.connect(self.new_text_BS)           # БС
        # self.ui.MOVE_box.valueChanged.connect(self.new_text_MOVE)       # БД

        # self.ui.DMG_box.valueChanged.connect(self.new_text_DMG)
        # self.ui.kegel_combo_box.editingFinished.connect(self.new_box_kagel)
        # self.ui.kegel_combo_box.GiveUsASight.connect(self.new_box_kagel)

        
        # # изменение цены
        # self.ui.skill_box.valueChanged.connect(self.skill_value)        # умения
        # self.ui.preim_box.valueChanged.connect(self.preim_value)        # преимущества
        # self.ui.nedo_box.valueChanged.connect(self.nedo_value)          # недостатки
        # self.ui.spel_box.valueChanged.connect(self.new_spel)            # заклинания
        

        # # нажатие кнопок
        # self.ui.skill_show_button.clicked.connect(self.info_locate)        # поиск навыков
        # self.ui.skill_show.returnPressed.connect(self.info_locate)

        # self.ui.new_skill_button.clicked.connect(self.new_skill)
        # self.ui.new_skill.returnPressed.connect(self.new_skill)
        # self.ui.new_skill_box.returnPressed.connect(self.new_skill)
        # self.ui.person_skill_show.activated.connect(self.info_skill_locate)

        # self.ui.new_preim_button.clicked.connect(self.new_preim)
        # self.ui.new_preim.returnPressed.connect(self.new_preim)
        # self.ui.new_preim_box.returnPressed.connect(self.new_preim)
        # self.ui.person_preim_show.activated.connect(self.info_preim_locate)


        # self.ui.new_nedo_button.clicked.connect(self.new_nedo)
        # self.ui.new_nedo.returnPressed.connect(self.new_nedo)
        # self.ui.new_nedo_box.returnPressed.connect(self.new_nedo)
        # self.ui.person_nedo_show.activated.connect(self.info_nedo_locate)


        # # ползунки
        # self.ui.HP_slider.valueChanged.connect(self.new_HP_now)             # ЕЖ (ХП)
        # self.ui.FP_slider.valueChanged.connect(self.new_FP_now)             # ЕУ

        # # изменение бонусных элементов интерфейса
        # self.ui.skill_show.textChanged.connect(self.new_info_title)
        # self.ui.weight_box.valueChanged.connect(self.weight_change)

        # #RANDOM
        # self.ui.action_rand_dice.triggered.connect(self.rand_dice)
        # self.ui.action_rand_pers.triggered.connect(self.rand_person)

        # self.ui.action_rand_name.triggered.connect(self.rand_name)
        # self.ui.action_rand_skill.triggered.connect(self.rand_skills)
        # self.ui.action_rand_preim.triggered.connect(self.rand_preims)
        # self.ui.action_rand_nedo.triggered.connect(self.rand_nedos)
        # self.ui.action_rand_atrs.triggered.connect(self.rand_atrs)

        # for i in "1_20", "3_6", "1_4", "1_6", "1_8", "1_10", "1_12", "1_100":
        #     getattr(self.ui, f"action{i}").triggered.connect(lambda _, val = i: self.rand_dice_n(int(val[0]), int(val[2:])))
        

        # # МЕНЮ
        # # файл
        # self.ui.actionOpen.triggered.connect(self._open)
        # self.ui.actionSave.triggered.connect(self.save)
        # self.ui.actionSave_as.triggered.connect(self.save_as)
        # self.ui.actionNew.triggered.connect(self.new_person)
        # self.ui.action_to_txt.triggered.connect(self.to_txt)

        # self.ui.action_kegel_plus.triggered.connect(self.plus)
        # self.ui.action_kegel_minus.triggered.connect(self.minus)

        # # settings
        # # выбираемые
        # self.ui.action_mag.toggled.connect(self.magichnost)
        # self.ui.action_cange_DMG.toggled.connect(self.cange_DMG)
        # self.ui.action_weight.toggled.connect(self.show_weight)
        # self.ui.kegel_box.currentFontChanged.connect(self.castom_font)
        # self.ui.action_open_theme.triggered.connect(self.theme_setting_open)
        # self.ui.action_save_theme.triggered.connect(self.theme_setting_save)

        # self.ui.action_info.toggled.connect(self.show_info)
        # self.ui.action_invent_2.toggled.connect(self.show_invent)
        # self.ui.show_skill.triggered.connect(self.show_skill_ivent)
        # self.ui.help.triggered.connect(self.help_window)

        # self.ui.dark_theme.toggled.connect(self.dark_theme)
        # self.ui.pink_theme.toggled.connect(self.pink_theme)
        # self.ui.summer_theme.toggled.connect(self.summer_theme)
        # self.ui.winter_theme.toggled.connect(self.winter_theme)
        # self.ui.theme_setting.triggered.connect(self.theme_setting)

        # # изменение значений
        # self.ui.action_valuta.triggered.connect(self.set_valuta)
        # self.ui.money_box.valueChanged.connect(self.new_money)
        # self.ui.action_max_prise.triggered.connect(self.new_max_prise)
        # self.ui.action_rename_notes_1.triggered.connect(self.notes_1)
        # self.ui.action_rename_notes_2.triggered.connect(self.notes_2)

        # # Режим ДМа
        # self.ui.action_DM_list.triggered.connect(self.open_DM_list)



    # def write_person_data(self):
    #     print("write_person_data")








# # ГЛАВНОЕ ОКНО
# class Main_window(QMainWindow):
#     person = Attribute()

#     def __init__(self):
#         super().__init__()
#         self.ui = Ui_PUNP()         # Создаем экземпляр класса из design.py
#         self.ui.setupUi(self)       # Инициализируем интерфейс

#         # сбор данных
#         self._errors_file = open(r"./files/errors.txt", 'a', encoding='utf-8') 
#         self.work_bekap = open(r"./files/history.txt", 'w', encoding='utf-8')

#         # дополнительные окна
#         self.info_true = False
#         self.invent_true = False
#         self.preim_stat = False
#         self.menu = True

#         self.info = ''
#         self.info_title = ''

#         self._kegel = 10              # Значение текущего кегеля
#         self._font = QtGui.QFont()
#         self.new_kegel(0)             # Ставит стандартный кегель
#         self.show_skill_count()       # Прячет skill_box
#         self.show_skill_redact()      # Прячет форму свободной редактуры навыков

#         # Устанавливает тему
#         self.icon = False
#         self.theme_setting_open(True)
#         # try:
#         #     if os.path.isfile("./files/theme_setting.txt"):
#         #         file = open("./files/theme_setting.txt", 'r', encoding='utf-8').read().split('\n')
#         #         if len(file) >= 7: #тема
#         #             for i in file[0:7]:
#         #                 setattr(self, i.split(" = ")[0], i.split(" = ")[1])
#         #             self.theme_change(self.main_background_color, self.text_color, self.line_color, self.dop_background_color, self.list_background_color, self.tool_bar_color, self.selection_color) 
                
#         #             if len(file) >= 8:  # шрифт
#         #                 self.ui.kegel_box.setEditText(file[7].split(" = ")[1])
#         #                 self.castom_font(file[7].split(" = ")[1])

#         #                 if len(file) >= 9: # кегель
#         #                     self.ui.kegel_combo_box.setValue(float(file[8].split(" = ")[1]))
#         #                     self.new_box_kagel()

#         #     else: self.standart_theme()

#         # except BaseException  as error:
#         #     self._ERROR

#         # Звук для ошибок
#         try:
#             self.error_sound = QSound("sounds/error_sound.wav")
#         except BaseException  as error:
#             self.error_sound = None
#             self._ERROR


#         self.new_person()           # Создает нового персонажа
#         self.skill_list = []        # Лист из навыков для окна поиска 
#         self._URL = QFileDialog().directoryUrl().toString()  # Вычисляет url текущей папки


#         self.start_list = Start_list()
#         if self.start_list.text[0] == "-": 
#             self.start_list.show()
#             self.start_list.castom_color(self.main_background_color, self.text_color, self.line_color, self.dop_background_color, self.list_background_color, self.tool_bar_color, self.selection_color)
#             self.start_list.castom_font(self._font, self._kegel)
#         else: delattr(self, "start_list")



#         # # ДЕЙСТВИЯ В ЛИСТЕ
#         # # изменение основных данных о персонаже
#         self.ui.person_name.textChanged.connect(self.new_person_name)   # имя персонажа
#         self.ui.player_name.textChanged.connect(self.new_player_name)   # игрок

#         # изменение основных характеристик
#         self.ui.ST_box.valueChanged.connect(self.new_text_ST)           # СИЛ
#         self.ui.DX_box.valueChanged.connect(self.new_text_DX)           # ЛОВ
#         self.ui.IQ_box.valueChanged.connect(self.new_text_IQ)           # ИНТ
#         self.ui.HT_box.valueChanged.connect(self.new_text_HT)           # ЗД

#         # изменение вторичных характеристик
#         self.ui.HP_box.valueChanged.connect(self.new_text_HP)           # ЕЖ (ХП)
#         self.ui.FP_box.valueChanged.connect(self.new_text_FP)           # ЕУ
#         self.ui.WILL_box.valueChanged.connect(self.new_text_WILL)       # воля
#         self.ui.PER_box.valueChanged.connect(self.new_text_PER)         # воспр
#         self.ui.BS_box.valueChanged.connect(self.new_text_BS)           # БС
#         self.ui.MOVE_box.valueChanged.connect(self.new_text_MOVE)       # БД

#         self.ui.DMG_box.valueChanged.connect(self.new_text_DMG)
#         self.ui.kegel_combo_box.editingFinished.connect(self.new_box_kagel)
#         self.ui.kegel_combo_box.GiveUsASight.connect(self.new_box_kagel)

        
#         # изменение цены
#         self.ui.skill_box.valueChanged.connect(self.skill_value)        # умения
#         self.ui.preim_box.valueChanged.connect(self.preim_value)        # преимущества
#         self.ui.nedo_box.valueChanged.connect(self.nedo_value)          # недостатки
#         self.ui.spel_box.valueChanged.connect(self.new_spel)            # заклинания
        

#         # нажатие кнопок
#         self.ui.skill_show_button.clicked.connect(self.info_locate)        # поиск навыков
#         self.ui.skill_show.returnPressed.connect(self.info_locate)

#         self.ui.new_skill_button.clicked.connect(self.new_skill)
#         self.ui.new_skill.returnPressed.connect(self.new_skill)
#         self.ui.new_skill_box.returnPressed.connect(self.new_skill)
#         self.ui.person_skill_show.activated.connect(self.info_skill_locate)

#         self.ui.new_preim_button.clicked.connect(self.new_preim)
#         self.ui.new_preim.returnPressed.connect(self.new_preim)
#         self.ui.new_preim_box.returnPressed.connect(self.new_preim)
#         self.ui.person_preim_show.activated.connect(self.info_preim_locate)


#         self.ui.new_nedo_button.clicked.connect(self.new_nedo)
#         self.ui.new_nedo.returnPressed.connect(self.new_nedo)
#         self.ui.new_nedo_box.returnPressed.connect(self.new_nedo)
#         self.ui.person_nedo_show.activated.connect(self.info_nedo_locate)


#         # ползунки
#         self.ui.HP_slider.valueChanged.connect(self.new_HP_now)             # ЕЖ (ХП)
#         self.ui.FP_slider.valueChanged.connect(self.new_FP_now)             # ЕУ

#         # изменение бонусных элементов интерфейса
#         self.ui.skill_show.textChanged.connect(self.new_info_title)
#         self.ui.weight_box.valueChanged.connect(self.weight_change)

#         #RANDOM
#         self.ui.action_rand_dice.triggered.connect(self.rand_dice)
#         self.ui.action_rand_pers.triggered.connect(self.rand_person)

#         self.ui.action_rand_name.triggered.connect(self.rand_name)
#         self.ui.action_rand_skill.triggered.connect(self.rand_skills)
#         self.ui.action_rand_preim.triggered.connect(self.rand_preims)
#         self.ui.action_rand_nedo.triggered.connect(self.rand_nedos)
#         self.ui.action_rand_atrs.triggered.connect(self.rand_atrs)

#         for i in "1_20", "3_6", "1_4", "1_6", "1_8", "1_10", "1_12", "1_100":
#             getattr(self.ui, f"action{i}").triggered.connect(lambda _, val = i: self.rand_dice_n(int(val[0]), int(val[2:])))
        

#         # МЕНЮ
#         # файл
#         self.ui.actionOpen.triggered.connect(self._open)
#         self.ui.actionSave.triggered.connect(self.save)
#         self.ui.actionSave_as.triggered.connect(self.save_as)
#         self.ui.actionNew.triggered.connect(self.new_person)
#         self.ui.action_to_txt.triggered.connect(self.to_txt)

#         self.ui.action_kegel_plus.triggered.connect(self.plus)
#         self.ui.action_kegel_minus.triggered.connect(self.minus)

#         # settings
#         # выбираемые
#         self.ui.action_mag.toggled.connect(self.magichnost)
#         self.ui.action_cange_DMG.toggled.connect(self.cange_DMG)
#         self.ui.action_weight.toggled.connect(self.show_weight)
#         self.ui.kegel_box.currentFontChanged.connect(self.castom_font)
#         self.ui.action_open_theme.triggered.connect(self.theme_setting_open)
#         self.ui.action_save_theme.triggered.connect(self.theme_setting_save)

#         self.ui.action_info.toggled.connect(self.show_info)
#         self.ui.action_invent_2.toggled.connect(self.show_invent)
#         self.ui.show_skill.triggered.connect(self.show_skill_ivent)
#         self.ui.help.triggered.connect(self.help_window)

#         self.ui.dark_theme.toggled.connect(self.dark_theme)
#         self.ui.pink_theme.toggled.connect(self.pink_theme)
#         self.ui.summer_theme.toggled.connect(self.summer_theme)
#         self.ui.winter_theme.toggled.connect(self.winter_theme)
#         self.ui.theme_setting.triggered.connect(self.theme_setting)

#         # изменение значений
#         self.ui.action_valuta.triggered.connect(self.set_valuta)
#         self.ui.money_box.valueChanged.connect(self.new_money)
#         self.ui.action_max_prise.triggered.connect(self.new_max_prise)
#         self.ui.action_rename_notes_1.triggered.connect(self.notes_1)
#         self.ui.action_rename_notes_2.triggered.connect(self.notes_2)

#         # Режим ДМа
#         self.ui.action_DM_list.triggered.connect(self.open_DM_list)




#         # self.ui.person_name.textChanged.connect(self.new_person_name)   # имя персонажа
#         # self.ui.player_name.textChanged.connect(self.new_player_name)   # игрок

#         # # изменение основных характеристик
#         # main_atrs = ["ST", "DX", "IQ", "HT"] # СИЛ, ЛОВ, ИНТ, ЗД

#         # # изменение вторичных характеристик
#         # bonus_atr = ["HP", "FP", "WILL", "PER", "BS", "MOVE", "DMG"] # ЕЖ (ХП), ЕУ, воля, воспр, БС, БД, повр.

#         # for i in main_atrs + bonus_atr:
#         #     getattr(self.ui, f"{i}_box").valueChanged.connect(getattr(self, f"new_text_{i}"))

#         # self.ui.kegel_combo_box.editingFinished.connect(self.new_box_kagel)
#         # self.ui.kegel_combo_box.GiveUsASight.connect(self.new_box_kagel)

        
#         # # изменение цены
#         # self.ui.skill_box.valueChanged.connect(self.skill_value)        # умения
#         # self.ui.preim_box.valueChanged.connect(self.preim_value)        # преимущества
#         # self.ui.nedo_box.valueChanged.connect(self.nedo_value)          # недостатки
#         # self.ui.spel_box.valueChanged.connect(self.new_spel)            # заклинания
        

#         # # нажатие кнопок
#         # self.ui.skill_show_button.clicked.connect(self.info_locate)        # поиск навыков

#         # self.ui.new_skill_button.clicked.connect(self.new_skill)
#         # self.ui.person_skill_show_button.clicked.connect(self.info_skill_locate)

#         # self.ui.new_preim_button.clicked.connect(self.new_preim)
#         # self.ui.person_preim_show_button.clicked.connect(self.info_preim_locate)

#         # self.ui.new_nedo_button.clicked.connect(self.new_nedo)
#         # self.ui.person_nedo_show_button.clicked.connect(self.info_nedo_locate)

#         # # ползунки
#         # self.ui.HP_slider.valueChanged.connect(self.new_HP_now)             # ЕЖ (ХП)
#         # self.ui.FP_slider.valueChanged.connect(self.new_FP_now)             # ЕУ

#         # # изменение бонусных элементов интерфейса
#         # self.ui.skill_show.textChanged.connect(self.new_info_title)
#         # self.ui.weight_box.valueChanged.connect(self.weight_change)

#         # #RANDOM
#         # random = {"action_rand_dice": "rand_dice", "action_rand_pers": "rand_person", "action_rand_skill": "rand_skills", "action_rand_preim": "rand_preims", "action_rand_nedo": "rand_nedos", "action_rand_atrs": "rand_atrs"}
#         # for i in random:
#         #     getattr(self.ui, i).triggered.connect(getattr(self, random[i]))

#         # for i in "1_20", "3_6", "1_4", "1_6", "1_8", "1_10", "1_12", "1_100":
#         #     getattr(self.ui, f"action{i}").triggered.connect(lambda _, val = i: self.rand_dice_n(int(val[0]), int(val[2:])))
            
#         # # МЕНЮ
#         # # файл
#         # menu = {"actionOpen": "open", "actionSave": "save", "actionSave_as": "save_as", "actionNew": "new_person", "action_to_txt": "to_txt", "action_kegel_plus": "plus", "action_kegel_minus": "minus"}
#         # for i in menu:
#         #     getattr(self.ui, i).triggered.connect(getattr(self, menu[i]))

#         # # settings
#         # # выбираемые
#         # settings = {"action_mag": "magichnost", "action_cange_DMG": "cange_DMG", "action_weight": "show_weight", "action_preim_stat": "cange_prise_stat", "show_skill_count": "show_skill_count", "action_skill_redact": "show_skill_redact", "action_font": "castom_font", "action_info": "show_info", "action_invent_2": "show_invent"}
#         # for i in settings:
#         #     getattr(self.ui, i).toggled.connect(getattr(self, settings[i]))
        
#         # # изменение значений
#         # triger = {"show_skill": "show_skill_ivent", "create_skill": "create_skill_menu", "help": "help_window", "action_valuta": "set_valuta", "action_max_prise": "new_max_prise", "action_rename_notes_1": "notes_1", "action_rename_notes_2": "notes_2", "action_DM_list": "open_DM_list"}
#         # for i in triger:
#         #     getattr(self.ui, i).triggered.connect(getattr(self, triger[i]))

#         # self.ui.money_box.valueChanged.connect(self.new_money)



    # ИЗМЕНИНИЕ ПОЛЕЙ
    def new_person_name(self):
        self.person.name = self.ui.person_name.text()

    def set_new_person_name(self, text:str):
        self.ui.person_name.setText(text)

    def new_player_name(self):
        self.person.player = self.ui.player_name.text()

    def new_info_title(self):
        self.info_title = self.ui.skill_show.text()


    def create_new_nedo(self, name, prise):
        self.ui.new_nedo.setText(name)
        self.ui.new_nedo_box.setValue(prise)
        self.new_nedo()




    # ЦЕНА ПЕРСОНАЖА
    def set_max_prise(self, max_prise):
        self.person.max_prise = max_prise
        self.all_prise()


    def all_prise(self):
        try:
            self.ui.person_atrs.setText(f'[{int(self.person.prise)}/{int(self.person.max_prise)}]')
            self.person.to_int()
        except BaseException  as error:
            self._ERROR("all_prise")

    def skill_value(self):
        try:
            self.person.skill_prise = self.ui.skill_box.value()
            self.person.reset_prise()
            self.ui.skill_atrs.setText(f'[{self.person.skill_prise}]')
            
            self.all_prise()
        except BaseException  as error:
            self._ERROR("skill_value")

    def preim_value(self):
        try:
            self.person.preim_prise = self.ui.preim_box.value()
            self.person.reset_prise()
            self.ui.preim_atrs.setText(f'[{self.person.preim_prise}]')
            
            self.all_prise()
        except BaseException  as error:
            self._ERROR("preim_value")

    def nedo_value(self):
        try:
            self.person.nedo_prise = self.ui.nedo_box.value()
            self.person.reset_prise()
            self.ui.nedo_atrs.setText(f'[{self.person.nedo_prise}]')
            
            self.all_prise()
        except BaseException  as error:
            self._ERROR("nedo_value")

    # основные характеристики
    def new_text_ST(self):
        try:
            HP_now = self.person.HP_now
            HP = self.person.HP
            
            self.ui.ST_prise_label.setText(f'[{self.person.main_atr_prise("ST", self.ui.ST_box.value())}]')
            self.ui.DMG_prise_label.setText(f'{self.person.DMG}')
            self.ui.HP_box.setValue(int(self.person.HP))
            self.weight_change()

            self.ui.HP_slider.setMaximum(self.person.HP)
            self.person.HP_now = HP_now + (self.person.HP - HP)
            self.ui.HP_slider.setValue(self.person.HP_now)

            self.all_prise()
            self.new_value()

        except BaseException  as error:
            self._ERROR("new_text_ST")

    def new_text_DX(self):
        try:
            self.ui.DX_prise_label.setText(f'[{self.person.main_atr_prise("DX", self.ui.DX_box.value())}]')
            self.ui.BS_box.setValue(self.person.BS)
            
            self.all_prise()
            self.new_value()
        except BaseException  as error:
            self._ERROR("new_text_DX")

    def new_text_IQ(self):
        try:
            self.ui.IQ_prise_label.setText(f'[{self.person.main_atr_prise("IQ", self.ui.IQ_box.value())}]')
            self.ui.PER_box.setValue(int(self.person.PER))
            self.ui.WILL_box.setValue(int(self.person.WILL))

            self.all_prise()
            self.new_value()
        except BaseException  as error:
            self._ERROR("new_text_IQ")

    def new_text_HT(self):
        try:
            FP_now = self.person.FP_now
            FP = self.person.FP

            self.ui.HT_prise_label.setText(f'[{self.person.main_atr_prise("HT", self.ui.HT_box.value())}]')
            self.ui.FP_prise_label.setText(f'[{int(self.person.FP_prise)}]')
            self.ui.FP_box.setValue(int(self.person.FP))
            self.ui.BS_box.setValue(self.person.BS)

            self.ui.FP_slider.setMaximum(int(self.person.FP))
            self.person.FP_now = int(FP_now + (self.person.FP - FP))
            self.ui.FP_slider.setValue(self.person.FP_now)

            self.all_prise()
            self.new_value()
        except BaseException  as error:
            self._ERROR("new_text_HT")
        
    # вторичные характеристики
    def new_value(self):
        try:
            self.ui.WILL_prise_label.setText(f'[{self.person.reset_atr_prise("WILL", self.ui.WILL_box.value())}]')
            self.ui.MOVE_prise_label.setText(f'[{self.person.reset_atr_prise("MOVE", self.ui.MOVE_box.value())}]')
            self.ui.BS_prise_label.setText(f'[{self.person.reset_atr_prise("BS", self.ui.BS_box.value())}]')
            self.ui.PER_prise_label.setText(f'[{self.person.reset_atr_prise("PER", self.ui.PER_box.value())}]')
            self.ui.WILL_prise_label.setText(f'[{self.person.reset_atr_prise("WILL", self.ui.WILL_box.value())}]')
            self.ui.FP_prise_label.setText(f'[{(self.person.reset_atr_prise("FP", self.ui.FP_box.value()))}]')
            self.ui.HP_prise_label.setText(f'[{self.person.reset_atr_prise("HP", self.ui.HP_box.value())}]')
        except BaseException  as error:
            self._ERROR("new_value")


    def new_text_MOVE(self):
        try:
            self.ui.MOVE_prise_label.setText(f'[{self.person.reset_atr_prise("MOVE", self.ui.MOVE_box.value())}]')
            self.all_prise()
        except BaseException  as error:
            self._ERROR("new_text_MOVE")

    def new_text_BS(self):
        try:
            self.ui.BS_prise_label.setText(f'[{self.person.reset_atr_prise("BS", self.ui.BS_box.value())}]')
            self.person.MOVE = int(self.person.BS//1 + self.person.MOVE_prise/5)
            self.ui.MOVE_box.setValue(self.person.MOVE)

            self.all_prise()
            self.new_value()
        except BaseException  as error:
            self._ERROR("new_text_BS")

    def new_text_PER(self):
        try:
            self.ui.PER_prise_label.setText(f'[{self.person.reset_atr_prise("PER", self.ui.PER_box.value())}]')
            self.all_prise()
        except BaseException  as error:
            self._ERROR("new_text_PER")

    def new_text_WILL(self):
        try:
            self.ui.WILL_prise_label.setText(f'[{self.person.reset_atr_prise("WILL", self.ui.WILL_box.value())}]')
            self.all_prise()
        except BaseException  as error:
            self._ERROR("new_text_WILL")

    def new_text_FP(self):
        try:
            FP_now = self.person.FP_now
            FP = self.person.FP

            self.ui.FP_prise_label.setText(f'[{(self.person.reset_atr_prise("FP", self.ui.FP_box.value()))}]')
            self.ui.FP_slider.setMaximum(self.person.FP)
            self.person.FP_now = int(FP_now + (self.person.FP - FP))
            self.ui.FP_slider.setValue(self.person.FP_now)

            self.all_prise()

        except BaseException  as error:
            self._ERROR("new_text_FP")

    def new_text_HP(self):
        try:
            HP_now = self.person.HP_now
            HP = self.person.HP

            self.ui.HP_prise_label.setText(f'[{self.person.reset_atr_prise("HP", self.ui.HP_box.value())}]')
            self.ui.HP_slider.setMaximum(self.person.HP)
            self.person.HP_now = HP_now + (self.person.HP - HP)
            self.ui.HP_slider.setValue(float(self.person.HP_now))

            self.all_prise()

        except BaseException  as error:
            self._ERROR("new_text_HP")

    def new_text_DMG(self):
        try:
            self.person.bonus_DMG = self.ui.DMG_box.value()
            self.person.DMG = Attribute.thrust_dmg(self.person.ST + self.person.bonus_DMG) + '/' + Attribute.swing_dmg(self.person.ST + self.person.bonus_DMG)
            self.ui.DMG_prise_label.setText(self.person.DMG)
        except BaseException  as error:
            self._ERROR("new_text_DMG")

    def new_spel(self):
        try:
            self.person.spel_prise = self.ui.spel_box.value()
            self.ui.spel_atrs.setText(f'[{self.person.spel_prise}]')
            self.person.reset_prise()

            self.all_prise()
        except BaseException  as error:
            self._ERROR("new_spel")



    # ИЗМЕНЕНИЕ ЗНАЧЕНИЙ
    # ползунки
    def new_HP_now(self):
        try:
            self.person.HP_now = self.ui.HP_slider.value()
            self.ui.HP_value.setText(f'{int(self.person.HP_now)}/{int(self.person.HP)}')
        except BaseException  as error:
            self._ERROR("new_HP_now")

    def new_FP_now(self):
        try:
            self.person.FP_now = self.ui.FP_slider.value()
            self.ui.FP_value.setText(f'{int(self.person.FP_now)}/{int(self.person.FP)}')
        except BaseException  as error:
            self._ERROR("new_FP_now")

    # деньги
    def new_money(self):
        try:
            self.person.money = self.ui.money_box.value()
        except BaseException  as error:
            self._ERROR("new_money")
    
    # вес
    def weight_change(self):
        try:
            self.person.now_weight = self.ui.weight_box.value()
            self.ui.weight_label.setText(f'{self.ui.weight_box.value()}/{self.person.BL}')

            if self.invent_true:
                self.invent_name.weight_change()
        except BaseException  as error:
            self._ERROR("weight_change")



    # ПОИСК НАВЫКОВ
    def text_lower(self, num):
        try:
            com = {1: 'skill_show', 2: 'new_skill', 3: 'new_preim', 4: 'new_nedo'}
            if type(num) == int and 0 < num < 5: com = com[num]
            else: return None

            com = getattr(self.ui, com).text()
            com = Locate_skill.new_text_lower(com)
            return com

        except BaseException  as error:
            self._ERROR("text_lower")
        

    def pasxalca_work(self, name):
        print(f' - info_locate finish works\n     pasxalca "{name}" located')
        self.work_bekap.write(f' - info_locate finish works\n     pasxalca "{name}" located\n\n')


    def info_locate(self, dop = False):
        try:
            com = self.text_lower(1)         # обработка текста из поля 'skill_show'
            if com == None: return None

            print(f' - info_locate start works: {com}')
            self.work_bekap.write(f' - info_locate start works: {com}\n')
            
            # Поиск пасхалок
            pasxalca = Locate_skill.check_pasxalca(com)
            if pasxalca != False:
                self.info = pasxalca
                self.pasxalca_work(com)
            

            # Поиск навыка
            else:
                skill_list = Locate_skill.new_info_locate(com, dop)
                if skill_list != None:
                    if skill_list[0] == True:
                        self.info = skill_list[1]
                        skill_list = None
                    
                    else: skill_list = skill_list[1]

                    if type(skill_list) == list and len(skill_list) > 0:        # открывает форму выбора навыка
                        self.skill_window = Skill_form()
                        self.skill_window.show()
                        self.skill_list = skill_list
                        self.skill_window.show_txt(Skill_form.txt())

                else:
                    self.info = "Навык не найден"
                
            self.new_info()

            print(f' - info_locate finish works\n      result: "{self.ui.skill_browse.toPlainText()}"')
            self.work_bekap.write(f' - info_locate finish works\n      result: "{self.ui.skill_browse.toPlainText()}"\n\n')

        except BaseException  as error:
            self._ERROR("info_locate")



    def new_info(self, text=""):
        if text != "":
            self.info = text

        if self.info_true: self.info_name.new_info()
        else: 
            self.ui.skill_browse.setPlainText(self.info)
            self.ui.skill_show.setText("")

    # УМЕНИЯ
    def new_skill(self):
        try:
            self.start_messenge('skill')
            com = self.text_lower(2)
            i = Locate_skill.skill_locate(com)                # поиск умения
            j = Locate_skill.castom_info_locate(com)[0]       # поиск кастомного умения
            res, type_res = Locate_skill.two_list_to_one(i,j) # результат, тип результата ("main" или "castom")
            print(res, type_res)

            if type(res) == dict:
                i = list(res.values())[0]

                if type_res == 'main': f = Skills(i)
                else: f = Locate_skill()
                
                prise = self.ui.new_skill_box.value()
                stat = f.open_stat(i, 1)
                # print("stat:", stat)
                if stat == None: return None

                stat = Skills.good_stat(stat[1], prise)
                if stat == False: return False

                name = list(res.keys())[0]  # названия всех умений

            else: return None


            # ДОБАВЛЕНИЕ В ЛИСТ
            text = self.ui.skill_list.toPlainText().split("\n")

            if self.ui.skill_list.toPlainText().count(name) > 0:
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
                        if prise != 0: text1 += f'{name} {stat} [{prise}]{dop_text}\n'
                        else:
                            i = self.ui.person_skill_show.findText(name)
                            self.ui.person_skill_show.removeItem(i)

                            self.person.skill_list = self.person.skill_list.replace(f'{name}\n', '')
                            
                text = text1
                self.ui.skill_list.setText(text)


            else:
                if prise != 0:
                    text.append(f'{name} {stat} [{prise}]')
                    text.sort()
                    
                    text1 = ""
                    for i in range(len(text)):
                        if text[i] == '': text1 += ""
                        else:
                            text1 += f"{text[i]}\n"
                    text = text1
                    self.ui.skill_list.setText(text)
                    self.ui.skill_box.setValue(self.ui.skill_box.value() + prise)
                    self.ui.person_skill_show.removeItem(self.ui.person_skill_show.findText(""))

                    self.ui.person_skill_show.addItem(name)
                    self.ui.person_skill_show.model().sort(0)

                    self.person.skill_list += f"{name}\n"


            self.list_change('skills', self.ui.skill_list.toPlainText())

            self.ui.new_skill.setText('')
            self.ui.new_skill_box.setValue(0)

            if not self.ui.action_skill_redact.isChecked(): self.show_skill_redact()

        except BaseException  as error:
            self._ERROR("new_skill")


    def info_skill_locate(self):
        try:
            text = self.ui.skill_show.text()
            self.ui.skill_show.setText(self.ui.person_skill_show.currentText())
            self.info_locate(self.ui.person_skill_show.currentText())
            self.ui.skill_show.setText(text)
        except BaseException  as error:
            self._ERROR("info_skill_locate")


    def new_preim_nedo(self, res, string, f, prise_file):
        try:
            print('new_preim_nedo')

            if string == 0: type_name = "preim"
            else: type_name = "nedo"
            
            name = list(res.keys())[0]
            prise = getattr(self.ui, f"new_{type_name}_box").value()
            print(type_name, name, prise)


            # проверка правильности значения prise
            if not self.ui.action_preim_stat.isChecked():
                prise_number_true = False
                prise_number = open(prise_file, encoding='utf-8').read().split('\n')[string].split(", ")[res[name]].split(": ")[1].replace("[", "").replace("]", "").split(",")
                print(prise_number)
                for i in prise_number:
                    if i.isdigit():
                        if int(i) == prise: prise_number_true = True

                    else:
                        if prise % int(i.replace("+", "")) == 0: prise_number_true = True
                    
                if prise_number_true == False: return None


            # для уже существующих навыков
            if getattr(self.ui, f"{type_name}_list").toPlainText().count(name) > 0:
                if not(self.preim_stat) and prise != 0:
                    stat = f.open_stat(res[list(res.keys())[0]], string)
                    print("stat:", stat)
                    res = False

                    for n in stat[1]:
                        if type(n) == int:
                            if getattr(self.ui, f"new_{type_name}_box").value() == n: res = True

                        if type(n) == str:
                            n = int(n.replace('+', ''))
                            if getattr(self.ui, f"new_{type_name}_box").value() % n == 0: res = True

                    if not(res): return False

            
                text = getattr(self.ui, f"{type_name}_list").toPlainText().split("\n")
                text.sort()
                for i in range(len(text)):
                    if text[i].count(name) > 0:
                        prise_old = int(text[i].split('[')[1].split(']')[0])
                        dop_text = (text[i].split('[')[1].replace(f'{prise_old}]', ''))
                        getattr(self.ui, f"{type_name}_box").setValue(getattr(self.ui, f"{type_name}_box").value() - prise_old + prise)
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
                            i = getattr(self.ui, f"person_{type_name}_show").findText(name)
                            getattr(self.ui, f"person_{type_name}_show").removeItem(i)

                            setattr(self.person, f"{type_name}_list", getattr(self.person, f"{type_name}_list").replace(f'{type_name}\n', ''))

                text = text1
                getattr(self.ui, f"{type_name}_list").setText(text)

            
            # для не добавленных навыков
            else:
                if prise == 0: return False
                text = getattr(self.ui, f"{type_name}_list").toPlainText().split("\n")
                text.append(f'{name} [{prise}]')
                text.sort()
                
                text1 = ''
                for i in range(len(text)):
                    if text[i] == '': text1 += ''
                    else:
                        text1 += f'{text[i]}\n'
                text = text1
                getattr(self.ui, f"{type_name}_list").setText(text)
                getattr(self.ui, f"{type_name}_box").setValue(getattr(self.ui, f"{type_name}_box").value() + prise)
                getattr(self.ui, f"person_{type_name}_show").removeItem(getattr(self.ui, f"person_{type_name}_show").findText(''))

                getattr(self.ui, f"person_{type_name}_show").addItem(name)
                getattr(self.ui, f"person_{type_name}_show").model().sort(0)

                setattr(self.person, f"{type_name}_list", (getattr(self.person, f"{type_name}_list") + f"{name}\n"))


            # концовка
            self.list_change(type_name, getattr(self.ui, f"{type_name}_list").toPlainText()) # сообщение о завершение

            # убирает значения с полей
            getattr(self.ui, f"new_{type_name}").setText('')
            getattr(self.ui, f"new_{type_name}_box").setValue(0)

            if not self.ui.action_skill_redact.isChecked(): self.show_skill_redact()   # проявляет на нестандартной форме

        except BaseException  as error:
            print(error)
            self._ERROR("new_preim_nedo")


    # ПРЕИМУЩЕСТВА
    def new_preim(self):
        try:
            self.start_messenge('preim')
            com = self.text_lower(3)
            i = Locate_skill.preim_locate(com)
            j = Locate_skill.castom_info_locate(com)[1]
            res, type_res = Locate_skill.two_list_to_one(i,j)
            print(res, type_res)
            
            if type(res) == dict:
                i = list(res.values())[0]

                if type_res == 'main': 
                    f = Preim(i)
                    prise_file = "./files/preim_name.txt"
                else:
                    f = Locate_skill()
                    prise_file = "./files/castom_skill_name.skill"

            else: return None

            self.new_preim_nedo(res, 0, f, prise_file)
        
        except BaseException  as error:
            self._ERROR("new_preim")
        

    def info_preim_locate(self):
        try:
            text = self.ui.skill_show.text()
            self.ui.skill_show.setText(self.ui.person_preim_show.currentText())
            self.info_locate(self.ui.person_preim_show.currentText())
            self.ui.skill_show.setText(text)
        except BaseException  as error:
            self._ERROR("info_preim_locate")



    # НЕДОСТАТКИ
    def new_nedo(self):
        try:
            self.start_messenge('nedo')
            com = self.text_lower(4)
            i = Locate_skill.nedo_locate(com)
            j = Locate_skill.castom_info_locate(com)[2]
            res, type_res = Locate_skill.two_list_to_one(i,j)
            print(res, type_res)
            
            if type(res) == dict:
                i = list(res.values())[0]

                if type_res == 'main':
                    f = Nedo(i)
                    prise_file = "./files/preim_name.txt"
                else:
                    f = Locate_skill()
                    prise_file = "./files/castom_skill_name.skill"

            else: return None

            self.new_preim_nedo(res, 2, f, prise_file)

        except BaseException  as error:
            self._ERROR("new_nedo")


    def info_nedo_locate(self):
        try:
            text = self.ui.skill_show.text()
            self.ui.skill_show.setText(self.ui.person_nedo_show.currentText())
            self.info_locate(self.ui.person_nedo_show.currentText())
            self.ui.skill_show.setText(text)
        except BaseException  as error:
            self._ERROR("info_nedo_locate")


    def list_change(self, name, text):
        print(f' - {name}_list chaneged\n       new {name}_list:\n"{text}"')
        self.work_bekap.write(f' - {name}_list chaneged\n       new {name}_list:\n"{text}"\n\n')

    def start_messenge(self, name):
        print(f' - new_{name} start works')
        self.work_bekap.write(f' - new_{name} start works\n')



    # НЕСТАНДАРТНЫЕ ФОРМЫ
    # магичность
    def magichnost(self):
        try:
            self.person.mag = self.ui.action_mag.isChecked()
            
            if self.person.mag:
                self.ui.spel_label.setText('Заклинания')
                self.ui.spel_atrs.show()
                self.ui.spel_box.show()
            else:
                self.ui.spel_label.setText('Заметки')
                self.ui.spel_atrs.hide()
                self.ui.spel_box.hide()

        except BaseException  as error:
            self._ERROR("magichnost")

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

        except BaseException  as error:
            self._ERROR("cange_DMG")


    # НОВЫЕ ОКНА
    def set_valuta(self):
        try:
            self.valuta_window = Valuta_form()
            self.valuta_window.show()

        except BaseException  as error:
            self._ERROR("set_valuta")

    # переиминовать заметки 1
    def notes_1(self):
        try:
            self.notes_1_name = Note_1_form()
            self.notes_1_name.show()

        except BaseException  as error:
            self._ERROR("notes_1")

    # переиминовать заметки 2
    def notes_2(self):
        try:
            self.notes_2_name = Note_2_form()
            self.notes_2_name.show()

        except BaseException  as error:
            self._ERROR("notes_2")

    # новая максимальная цена
    def new_max_prise(self):
        try:
            print('new_max_prise')
            self.max_prise_window = Max_prise_form()
            self.max_prise_window.show()

        except BaseException  as error:
            self._ERROR("new_max_prise")


    # вызывает окно для броска кубиков
    def rand_dice(self):
        try:
            self.dice_window = Dice_form()
            self.dice_window.show()
            self.dice_window.castom_color(self.main_background_color, self.text_color, self.line_color, self.dop_background_color, self.list_background_color, self.tool_bar_color, self.selection_color)
            self.dice_window.castom_font(self._font, self._kegel)

        except BaseException  as error:
            self._ERROR("rand_dice")

    # вызывает окно с описаниями навыков
    def show_skill_ivent(self):
        try:
            self.show_skill_ivent_window = Skill_show_form()
            self.show_skill_ivent_window.show()
            self.show_skill_ivent_window.castom_color(self.main_background_color, self.text_color, self.line_color, self.dop_background_color, self.list_background_color, self.tool_bar_color, self.selection_color)
            
        except BaseException  as error:
            self._ERROR("show_skill_ivent")

    # открывает справку
    def help_window(self):
        print('- help')
        try:
            self.show_help_menu = Help_show_form()
            self.show_help_menu.show()
            self.show_help_menu.castom_color(self.main_background_color, self.text_color, self.line_color, self.dop_background_color, self.list_background_color, self.tool_bar_color, self.selection_color)
            self.show_help_menu.castom_font(self._font, self._kegel)

        except BaseException  as error:
            self._ERROR("help_window")

    
    # открывает режим ДМа
    def open_DM_list(self):
        print("- open_DM_list")
        try:
            self.DM_list = DM_list(self._URL)
            self.DM_list.show()
        except BaseException  as error:
            self._ERROR("open_DM_list")

    def theme_setting(self):
        print("- open_seting_dark_theme_list")
        try:
            self.seting_dark_theme_list = Dark_theme()
            self.seting_dark_theme_list.show()
            self.seting_dark_theme_list.castom_font(self._font, self._kegel)

        except BaseException  as error:
            self._ERROR("theme_setting")
        





    # ИЗМЕНЕНИЕ ТЕКСТА И СТИЛЯ
    def new_kegel(self, n):
        try:
            if self._kegel + n > 0:
                self._kegel += n
                self._font.setBold(False)
                self._font.setPointSizeF(self._kegel)

                name_skill = ["skill", "nedo", "preim"]
                list_type = ["inventary", "notes", "notes", "spel"]
                list_atr = ["person", "spel", "nedo", "skill", "preim"]
                list_prise_label = ["ST", "DX", "IQ", "HP", "HT", "BS", "WILL", "FP", "DMG", "MOVE", "PER"]
                

                #normal
                name = []
                for j in name_skill: name += [f"{j}_list", f"new_{j}", f"new_{j}_box", f"{j}_box", f"person_{j}_show", f"new_{j}_button", f"one_{j}_label", f"one_{j}_prise", f"one_{j}_description"]
                for j in list_type: name += [f"{j}_list"]
                for j in list_atr: name += [f"{j}_atrs"]
                for j in list_prise_label: name += [f"{j}_prise_label", f"{j}_box"]
                name += ["DMG_dop_prise_label", "notes_list_2", "skill_browse", "person_name", "player_name", "HP_value", "FP_value", "spel_box", "money_box", "weight_label", "weight_box", "skill_show", "skill_show_button", "one_skill_skill_label"]
                
                for i in range(len(name)): getattr(self.ui, name[i]).setFont(self._font)
            
                #bold
                self._font.setBold(True)

                name = []
                for j in name_skill: name += [f"{j}_label"]
                for j in list_prise_label: name += [f"{j}_label"]
                for j in list_type: name += [f"{j}_label"]
                name += ["name", "player", "notes_2_label", "money_label"]

                for i in range(len(name)): getattr(self.ui, name[i]).setFont(self._font)

                self.ui.kegel_combo_box.setValue(self._kegel)

                for i in ["dice_window", "skill_window", "show_help_menu", "DM_list", "show_create_menu", "invent_name", "info_name", "show_help_menu", "show_skill_ivent_window", "seting_dark_theme_list"]:
                    if hasattr(self, i):
                        getattr(self, i).castom_font(self._font, self._kegel)

                    
                    
        except BaseException:
            self._ERROR("new_kegel")


    def castom_font(self, font = None):
        try:
            if font == None: font = self.ui.kegel_box.currentFont()
            else: font = QtGui.QFont(font)
            print(font)
            self._font = font

            # for i in ["dice_window", "skill_window", "show_help_menu", "DM_list", "show_create_menu", "invent_name", "info_name", "show_help_menu", "show_skill_ivent_window"]:
            #     if hasattr(self, i):
            #         getattr(self, i).castom_font(self._font, self._kegel)
            
            self.new_kegel(0)
            

        except BaseException  as error:
            self._ERROR("castom_font")

    # обрабатывает изменение значений в коробке
    def new_box_kagel(self):
        try:
            self._kegel = self.ui.kegel_combo_box.value()
            self.new_kegel(0)

        except BaseException  as error:
            self._ERROR("new_box_kagel")
        
    # увеличивает кегель текста
    def plus(self):
        self.new_kegel(1)
        
    # уменьшает кегель текста
    def minus(self):
        self.new_kegel(-1)

    # задает стиль стандартной темы
    def standart_theme(self):
        try:
            self.main_background_color = "rgb(213, 213, 213)"
            self.text_color = "rgb(0, 0, 0)"
            self.line_color = "rgb(0, 0, 0)"
            self.dop_background_color = "rgb(255, 255, 255)"
            self.list_background_color = "rgb(230, 230, 230)"
            self.tool_bar_color = "rgb(255, 255, 255)"
            self.selection_color = "rgb(166, 166, 166)"
            
            self.icon = False
            icon_plus = QtGui.QIcon("./icon/font_plus.png")
            icon_minus = QtGui.QIcon("./icon/font_minus.png")

            self.ui.action_kegel_plus.setIcon(icon_plus)
            self.ui.action_kegel_minus.setIcon(icon_minus)

        except BaseException  as error:
            self._ERROR("standart_theme")

    # задает стиль стандартной темной темы/обычной
    def dark_theme(self):
        try:
            if self.ui.dark_theme.isChecked():
                self.main_background_color = "rgb(34, 0, 1)"
                self.text_color = "rgb(226, 0, 4)"
                self.line_color = "rgb(60, 17, 2)"
                self.dop_background_color = "rgb(66, 23, 23)"
                self.list_background_color = "rgb(55, 12, 12)"
                self.tool_bar_color = "rgb(69, 35, 39)"
                self.selection_color = "rgb(95, 57, 50)"

                self.icon = True
                icon_plus = QtGui.QIcon("./icon/font_plus_dark.png")
                icon_minus = QtGui.QIcon("./icon/font_minus_dark.png")
                self.ui.action_kegel_plus.setIcon(icon_plus)
                self.ui.action_kegel_minus.setIcon(icon_minus)

                for i in ["pink_theme", "summer_theme", "winter_theme"]:
                    if getattr(self.ui, i).isChecked(): 
                        getattr(self.ui, i).blockSignals(True)
                        getattr(self.ui, i).setChecked(False)
                        getattr(self.ui, i).blockSignals(False)

            else: self.standart_theme()
            self.theme_change(self.main_background_color, self.text_color, self.line_color, self.dop_background_color, self.list_background_color, self.tool_bar_color, self.selection_color)

        except BaseException  as error:
            self._ERROR("dark_theme")

    # задает стиль крутой темы
    def pink_theme(self):
        try:
            if self.ui.pink_theme.isChecked():
                self.main_background_color = "rgb(235, 178, 178)"
                self.text_color = "rgb(89, 23, 64)"
                self.line_color = "rgb(89, 23, 64)"
                self.dop_background_color = "rgb(255, 212, 198)"
                self.list_background_color = "rgb(226, 152, 170)"
                self.tool_bar_color = "rgb(229, 150, 150)"
                self.selection_color = "rgb(217, 169, 164)"

                self.icon = False
                icon_plus = QtGui.QIcon("./icon/font_plus.png")
                icon_minus = QtGui.QIcon("./icon/font_minus.png")
                self.ui.action_kegel_plus.setIcon(icon_plus)
                self.ui.action_kegel_minus.setIcon(icon_minus)

                for i in ["dark_theme", "summer_theme", "winter_theme"]:
                    if getattr(self.ui, i).isChecked(): 
                        getattr(self.ui, i).blockSignals(True)
                        getattr(self.ui, i).setChecked(False)
                        getattr(self.ui, i).blockSignals(False)

            else: self.standart_theme()
            self.theme_change(self.main_background_color, self.text_color, self.line_color, self.dop_background_color, self.list_background_color, self.tool_bar_color, self.selection_color)

        except BaseException  as error:
            self._ERROR("pink_theme")

    # задает стиль летней темы
    def summer_theme(self):
        try:
            if self.ui.summer_theme.isChecked():
                self.main_background_color = "rgb(255, 226, 179)"
                self.text_color = "rgb(56, 24, 57)"
                self.line_color = "rgb(86, 26, 83)"
                self.dop_background_color = "rgb(255, 245, 206)"
                self.list_background_color = "rgb(238, 211, 167)"
                self.tool_bar_color = "rgb(222, 196, 129)"
                self.selection_color = "rgb(197, 188, 62)"

                self.icon = False
                icon_plus = QtGui.QIcon("./icon/font_plus.png")
                icon_minus = QtGui.QIcon("./icon/font_minus.png")
                self.ui.action_kegel_plus.setIcon(icon_plus)
                self.ui.action_kegel_minus.setIcon(icon_minus)

                for i in ["pink_theme", "dark_theme", "winter_theme"]:
                    if getattr(self.ui, i).isChecked(): 
                        getattr(self.ui, i).blockSignals(True)
                        getattr(self.ui, i).setChecked(False)
                        getattr(self.ui, i).blockSignals(False)

            else: self.standart_theme()
            self.theme_change(self.main_background_color, self.text_color, self.line_color, self.dop_background_color, self.list_background_color, self.tool_bar_color, self.selection_color)

        except BaseException  as error:
            self._ERROR("summer_theme")

    # задает стиль зимней темы
    def winter_theme(self):
        try:
            if self.ui.winter_theme.isChecked():
                self.main_background_color = "rgb(222, 255, 250)"
                self.text_color = "rgb(67, 7, 120)"
                self.line_color = "rgb(67, 7, 120)"
                self.dop_background_color = "rgb(193, 245, 239)"
                self.list_background_color = "rgb(179, 221, 249)"
                self.tool_bar_color = "rgb(231, 251, 255)"
                self.selection_color = "rgb(134, 191, 245)"

                self.icon = False
                icon_plus = QtGui.QIcon("./icon/font_plus.png")
                icon_minus = QtGui.QIcon("./icon/font_minus.png")
                self.ui.action_kegel_plus.setIcon(icon_plus)
                self.ui.action_kegel_minus.setIcon(icon_minus)

                for i in ["dark_theme", "summer_theme", "pink_theme"]:
                    if getattr(self.ui, i).isChecked(): 
                        getattr(self.ui, i).blockSignals(True)
                        getattr(self.ui, i).setChecked(False)
                        getattr(self.ui, i).blockSignals(False)

            else: self.standart_theme()
            self.theme_change(self.main_background_color, self.text_color, self.line_color, self.dop_background_color, self.list_background_color, self.tool_bar_color, self.selection_color)

        except BaseException  as error:
            self._ERROR("winter_theme")


    # меняет стиль
    def theme_change(self, main_background_color, text_color, line_color, dop_background_color, list_background_color, tool_bar_color, selection_color):
        try:
            self.main_background_color = main_background_color
            self.text_color = text_color
            self.line_color = line_color
            self.dop_background_color = dop_background_color
            self.list_background_color = list_background_color
            self.tool_bar_color = tool_bar_color
            self.selection_color = selection_color


            self.setStyleSheet(f"background-color: {main_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
            self.ui.skill_scroll_area.setStyleSheet(f"background-color: {main_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
            self.ui.preim_scroll_area.setStyleSheet(f"background-color: {main_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
            self.ui.nedo_scroll_area.setStyleSheet(f"background-color: {main_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
            
            self.ui.menubar.setStyleSheet(f"background-color: {tool_bar_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
            self.ui.toolBar.setStyleSheet(f"background-color: {tool_bar_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
            self.ui.kegel_box.setStyleSheet(f"background-color: {dop_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
            self.ui.kegel_combo_box.setStyleSheet(f"background-color: {dop_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")

            name_skill = ["skill", "nedo", "preim"]
            list_type = ["inventary", "notes", "spel"]
            list_atr = ["person", "spel", "nedo", "skill", "preim"]
            list_prise_label = ["ST", "DX", "IQ", "HP", "HT", "BS", "WILL", "FP", "DMG", "MOVE", "PER"] # БЕЗ DMG
            

            name = []
            for j in name_skill: name += [f"{j}_list", f"new_{j}", f"new_{j}_box", f"{j}_box"]   # поля
            # for j in list_type: name += [f"{j}_list"]
            for j in list_prise_label: name += [f"{j}_box"]
            name += ["skill_show", "money_box", "spel_box"]
            # name += ["notes_list_2", "skill_show", "spel_box", "money_box"]

            for i in range(len(name)): getattr(self.ui, name[i]).setStyleSheet(f"background-color: {dop_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
        
            name = ["notes_list_2"]
            for j in list_type: name += [f"{j}_list"]
            for i in range(len(name)): getattr(self.ui, name[i]).setStyleSheet(f"background-color: {dop_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
        

            name = []
            name += ["skill_browse", "DMG_box", "weight_box"]


            for i in range(len(name)): getattr(self.ui, name[i]).setStyleSheet(f"background-color: {list_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
        
            name = []
            for j in name_skill: name += [f"person_{j}_show"]
            for i in range(len(name)): getattr(self.ui, name[i]).setStyleSheet(f"background-color: {list_background_color};selection-background-color: {selection_color};\ncolor: {text_color};")

            name = ["person_name", "player_name"]
            for j in name_skill: name += [f"one_{j}_description"]
            for i in range(len(name)): getattr(self.ui, name[i]).setStyleSheet(f"selection-background-color: {selection_color};\ncolor: {text_color};")
            

            name = []
            for j in name_skill: name += [f"new_{j}_button"]
            name += ["skill_show_button"]

            for i in range(len(name)): getattr(self.ui, name[i]).setStyleSheet(f"background-color: {dop_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
        

            name = []
            for j in name_skill: name += [f"one_{j}_label", f"one_{j}_prise", f"{j}_label"]
            for j in list_atr: name += [f"{j}_atrs"]
            for j in list_prise_label: name += [f"{j}_prise_label", f"{j}_label"]
            for j in list_type: name += [f"{j}_label"]
            name += ["DMG_dop_prise_label", "HP_value", "FP_value", "weight_label", "one_skill_skill_label", "name", "player", "notes_label", "money_label"]

            for i in range(len(name)): getattr(self.ui, name[i]).setStyleSheet(f"color: {text_color};")

            name = ["FP_slider", "HP_slider"]
            for i in range(len(name)): getattr(self.ui, name[i]).setStyleSheet(f"selection-background-color: {selection_color};\ncolor: {text_color};")


            name = []
            for j in ["", "_10", "_11", "_12", "_2", "_4", "_6", "_7", "_8"]: name += [f"line{j}"]
            for i in range(len(name)): getattr(self.ui, name[i]).setStyleSheet(f"color: {line_color};")
            
            for i in ["dice_window", "skill_window", "show_help_menu", "DM_list", "show_create_menu", "invent_name", "info_name", "show_help_menu", "show_skill_ivent_window"]:
                if hasattr(self, i):
                    getattr(self, i).castom_color(main_background_color, text_color, line_color, dop_background_color, list_background_color, tool_bar_color, selection_color)

        except BaseException  as error:
            self._ERROR("theme_change")


    # открытие темы
    def theme_setting_open(self, open_true = False):
        try:
            print('theme_setting_open')
            # при первом запуске
            if open_true:
                if not(os.path.isfile("./files/theme_setting.txt")):
                    self.standart_theme()
                    return None

            # при нажатие на action_open_theme
            else:
                text = QFileDialog.getOpenFileName(self, "Open theme", self._URL, "(*.pth theme_setting.txt)")
                if text == ('', ''): return False

                self._URL = QFileDialog().directoryUrl().toString()
                text = open(list(text)[0], 'r', encoding='utf-8').read()
                print(text)
                
                file = open("./files/theme_setting.txt", 'w', encoding='utf-8')
                file.write(text)
                file.close()


            # установка темы
            file = open("./files/theme_setting.txt", 'r', encoding='utf-8').read().split('\n')
            
            if len(file) >= 7: #тема
                for i in file[0:7]:
                    print(i)
                    setattr(self, i.split(" = ")[0], i.split(" = ")[1])
                self.theme_change(self.main_background_color, self.text_color, self.line_color, self.dop_background_color, self.list_background_color, self.tool_bar_color, self.selection_color) 

                if len(file) >= 8:  # шрифт
                    font = QtGui.QFontDatabase()
                    font = font.families()
                    if file[7].split(" = ")[1] in font:
                        self.ui.kegel_box.setEditText(file[7].split(" = ")[1])
                        self.castom_font(file[7].split(" = ")[1])
                    
                    if len(file) >= 9: # кегель
                        self.ui.kegel_combo_box.setValue(float(file[8].split(" = ")[1]))
                        self.new_box_kagel()

                        if len(file) >= 10: # цвет иконок
                            if file[9].split(" = ")[1] == "True":
                                self.icon = True
                                icon_plus = QtGui.QIcon("./icon/font_minus_dark.png")
                                icon_minus = QtGui.QIcon("./icon/font_minus_dark.png")
                            else:
                                self.icon = False
                                icon_plus = QtGui.QIcon("./icon/font_plus.png")
                                icon_minus = QtGui.QIcon("./icon/font_minus.png")
                        else:
                            self.icon = False
                            icon_plus = QtGui.QIcon("./icon/font_plus.png")
                            icon_minus = QtGui.QIcon("./icon/font_minus.png")

                        self.ui.action_kegel_plus.setIcon(icon_plus)
                        self.ui.action_kegel_minus.setIcon(icon_minus)


            print('- theme was open')

        except BaseException  as error:
            self._ERROR("theme_setting_open")


    # сохранение темы
    def theme_setting_save(self):
        try:
            # текст сохраненной темы
            text = f"main_background_color = {self.main_background_color}\n"
            text += f"text_color = {self.text_color}\n"
            text += f"line_color = {self.line_color}\n"
            text += f"dop_background_color = {self.dop_background_color}\n"
            text += f"list_background_color = {self.list_background_color}\n"
            text += f"tool_bar_color = {self.tool_bar_color}\n"
            text += f"selection_color = {self.selection_color}\n"

            text += f"font = {self.ui.kegel_box.currentText()}\n"
            text += f"kegel = {self.ui.kegel_combo_box.value()}\n"
            text += f"icon = {self.icon}\n"
            print(text)

            # сохранение
            file = QFileDialog.getSaveFileName(self, "Save theme", self._URL, "(*.pth)")
            if file == ('', ''): return False

            self._URL = QFileDialog().directoryUrl().toString()
            file = open(list(file)[0], 'w', encoding='utf-8')

            file.write(text)
            file.close()
            print('- theme was save')

        except BaseException  as error:
            self._ERROR("theme_setting_save")



    def error(self):
        if self.error_sound != None:
            self.error_sound.play()



    # ЗАКРЫТИЕ ПРОГРАММЫ
    # проверка, был ли файл сохранен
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

                # print(result, "\n", save_file, sep='')
                # print(len(result), len(save_file))
                if save_file == result:
                    print('- file was saved after')
                    Save = True
                    
            return Save

        except BaseException  as error:
            self._ERROR("save_cheak")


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
                return False

        # self.work_bekap.close()
        QApplication.closeAllWindows()









# # ДОПОЛНИТЕЛЬНЫЕ ОКНА
# class Skill_form(QtWidgets.QWidget):
#     def __init__(self, parent=None):
#         super(Skill_form, self).__init__(parent)
#         self.ui = Ui_Skill_Form()
#         self.ui.setupUi(self)

#         self.information_window = Ui_Skill_Form() # если передать родителя, и установить Modality = True, окно будет модальным

#         self.ui.skill_number_button.clicked.connect(self.show_one_skill)
        
#         self.ui.listWidget.itemDoubleClicked.connect(self.show_one_skill)
#         self.ui.listWidget.returnPressed.connect(self.show_one_skill)


#     def showEvent(self, a0):
#         self.castom_color(window.main_background_color, window.text_color, window.line_color, window.dop_background_color, window.list_background_color, window.tool_bar_color, window.selection_color)
#         return super().showEvent(a0)

#     @staticmethod
#     def txt():
#         i = window.skill_list
#         return i

#     def show_txt(self, text):
#         self.ui.listWidget.addItems(text)

#     def show_one_skill(self):
#         j = self.ui.listWidget.currentRow()
#         text = window.ui.skill_show.text()
#         window.ui.skill_show.setText(window.skill_list[j])
#         window.info_locate(window.skill_list[j])
#         window.ui.skill_show.setText(text)
#         self.close()


#     def castom_color(self, main_background_color, text_color, line_color, dop_background_color, list_background_color, tool_bar_color, selection_color):
#             self.setStyleSheet(f"background-color: {main_background_color};")
#             self.ui.label.setStyleSheet(f"color: {text_color};")
#             self.ui.listWidget.setStyleSheet(f"background-color: {list_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
#             self.ui.skill_number_button.setStyleSheet(f"background-color: {dop_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")


# class Dop_Skill_form(QtWidgets.QWidget):
#     def __init__(self, parent=None):
#         super(Dop_Skill_form, self).__init__(parent)
#         self.ui = Ui_Skill_Form()
#         self.ui.setupUi(self)

#         self.information_window = Ui_Skill_Form() # если передать родителя, и установить Modality = True, окно будет модальным

#         self.ui.skill_number_button.clicked.connect(self.show_one_skill)
        
#         self.ui.listWidget.itemDoubleClicked.connect(self.show_one_skill)
#         self.ui.listWidget.returnPressed.connect(self.show_one_skill)

#     def showEvent(self, a0):
#         self.castom_color(window.main_background_color, window.text_color, window.line_color, window.dop_background_color, window.list_background_color, window.tool_bar_color, window.selection_color)
#         return super().showEvent(a0)

#     @staticmethod
#     def txt():
#         i = window.show_skill_ivent_window.skill_list
#         return i

#     def show_txt(self, text):
#         self.ui.listWidget.addItems(text)

#     def show_one_skill(self):
#         try:
#             j = self.ui.listWidget.currentRow()
#             text = window.show_skill_ivent_window.ui.lineEdit.text()
#             window.show_skill_ivent_window.ui.lineEdit.setText(window.show_skill_ivent_window.skill_list[j])
#             window.show_skill_ivent_window.info_locate(window.show_skill_ivent_window.skill_list[j])
#             window.show_skill_ivent_window.ui.lineEdit.setText(text)
#             self.close()

#         except BaseException  as error:
#             window._errors_file.write(f' - {traceback.format_exc()}\n\n')
            
#     def castom_color(self, main_background_color, text_color, line_color, dop_background_color, list_background_color, tool_bar_color, selection_color):
#         self.setStyleSheet(f"background-color: {main_background_color};")
#         self.ui.label.setStyleSheet(f"color: {text_color};")
#         self.ui.listWidget.setStyleSheet(f"background-color: {list_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
#         self.ui.skill_number_button.setStyleSheet(f"background-color: {dop_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")





# # Родительский класс для переименования
# class Rename(QtWidgets.QWidget):
#     def __init__(self, parent=None):
#         super(Rename, self).__init__(parent)
#         self.ui = Ui_text()
#         self.ui.setupUi(self)

#         self.information_window = Ui_text() # если передать родителя, и установить Modality = True, окно будет модальным
        
#         self.ui.spinBox.hide()
#         self.ui.buttonBox.accepted.connect(self.text)
#         self.ui.buttonBox.rejected.connect(self.canel)

#         self.ui.lineEdit.returnPressed.connect(self.text)
#         self.castom_color(window.main_background_color, window.text_color, window.line_color, window.dop_background_color, window.list_background_color, window.tool_bar_color, window.selection_color)

#     def showEvent(self, a0):
#         self.castom_color(window.main_background_color, window.text_color, window.line_color, window.dop_background_color, window.list_background_color, window.tool_bar_color, window.selection_color)
#         return super().showEvent(a0)

#     def text(self):
#         pass

#     def canel(self):
#         self.close()

#     def castom_color(self, main_background_color, text_color, line_color, dop_background_color, list_background_color, tool_bar_color, selection_color):
#         self.setStyleSheet(f"background-color: {main_background_color};")
#         self.ui.label.setStyleSheet(f"color: {text_color};")
#         # self.ui.spinBox.setStyleSheet(f"background-color: {dop_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
#         self.ui.lineEdit.setStyleSheet(f"background-color: {dop_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
#         self.ui.buttonBox.setStyleSheet(f"background-color: {list_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")


# class Valuta_form(Rename):
#     def text(self):
#         text = self.ui.lineEdit.text()
#         window.ui.money_label.setText(text)
#         window.person.valuta = text
#         self.close()

# class Note_1_form(Rename):
#     def text(self):
#         text = self.ui.lineEdit.text()
#         window.ui.notes_label.setText(text)
#         window.person.note1_name = text
#         self.close()

# class Note_2_form(Rename):
#     def text(self):
#         text = self.ui.lineEdit.text()
#         window.ui.notes_2_label.setText(text)
#         window.person.note2_name = text
#         self.close()
        

# class Max_prise_form(QtWidgets.QWidget):
#     def __init__(self, parent=None):
#         super(Max_prise_form, self).__init__(parent)
#         self.ui = Ui_text()
#         self.ui.setupUi(self)

#         self.information_window = Ui_text() # если передать родителя, и установить Modality = True, окно будет модальным
#         self.ui.spinBox.setValue(window.person.max_prise)
#         self.ui.lineEdit.hide()
#         self.ui.label.setText("Введите максимальные очки:")
#         self.setWindowTitle('Максимальные очки персонажа')

#         self.ui.buttonBox.accepted.connect(self.text)
#         self.ui.buttonBox.rejected.connect(self.canel)

#         self.ui.spinBox.returnPressed.connect(self.text)

#     def showEvent(self, a0):
#         self.castom_color(window.main_background_color, window.text_color, window.line_color, window.dop_background_color, window.list_background_color, window.tool_bar_color, window.selection_color)
#         return super().showEvent(a0)

#     def text(self):
#         prise = self.ui.spinBox.value()
#         window.ui.person_atrs.setText(f'[{window.person.prise}/{prise}]')
#         window.person.max_prise = prise
#         self.close()

#     def canel(self):
#         self.close()

#     def castom_color(self, main_background_color, text_color, line_color, dop_background_color, list_background_color, tool_bar_color, selection_color):
#         self.setStyleSheet(f"background-color: {main_background_color};")
#         self.ui.label.setStyleSheet(f"color: {text_color};")
#         self.ui.spinBox.setStyleSheet(f"background-color: {dop_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
#         self.ui.buttonBox.setStyleSheet(f"background-color: {list_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")



# class Info_form(QtWidgets.QWidget):
#     def __init__(self, parent=None):
#         super(Info_form, self).__init__(parent)
#         self.ui = Ui_info_window()
#         self.ui.setupUi(self)

#         self.information_window = Ui_info_window() # если передать родителя, и установить Modality = True, окно будет модальным

#         self.ui.skill_browse.setPlainText(window.info)
#         self.ui.skill_show.setText(window.info_title)

#         self.ui.skill_show_button.clicked.connect(self.skill_locate)
#         self.ui.skill_show.returnPressed.connect(self.skill_locate)
#         self.ui.skill_show.textChanged.connect(self.new_info_title)

#     def showEvent(self, a0):
#         self.castom_color(window.main_background_color, window.text_color, window.line_color, window.dop_background_color, window.list_background_color, window.tool_bar_color, window.selection_color)
#         return super().showEvent(a0)

#     def closeEvent(self, event):
#         window.ui.skill_show.setText(window.info_title)
#         window.ui.skill_browse.setPlainText(window.info)
#         window.ui.action_info.toggle()

#     def new_info_title(self):
#         window.info_title = self.ui.skill_show.text()

#     def new_info(self):
#         self.ui.skill_browse.setPlainText(window.info)
#         self.ui.skill_show.setText("")

#     def skill_locate(self):
#         window.ui.skill_show.setText(self.ui.skill_show.text())
#         window.info_locate()

#     def castom_color(self, main_background_color, text_color, line_color, dop_background_color, list_background_color, tool_bar_color, selection_color):
#         self.setStyleSheet(f"background-color: {main_background_color};")
#         self.ui.skill_show.setStyleSheet(f"background-color: {dop_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
#         self.ui.skill_show_button.setStyleSheet(f"background-color: {list_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
#         self.ui.skill_browse.setStyleSheet(f"background-color: {list_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")





# class Skill_show_form(QtWidgets.QWidget):
#     def __init__(self, parent=None):
#         super(Skill_show_form, self).__init__(parent)
#         self.ui = Ui_Skill_show()
#         self.ui.setupUi(self)

#         self.information_window = Ui_Skill_show() # если передать родителя, и установить Modality = True, окно будет модальным
#         self.info = ''

#         self.ui.comboBox.currentTextChanged.connect(self.change_skill)
#         self.change_skill()

#         self.ui.back.clicked.connect(self.back)
#         self.ui.next.clicked.connect(self.next)

#         self.ui.pushButton.clicked.connect(self.info_locate)
#         self.ui.lineEdit.returnPressed.connect(self.info_locate)

#     def showEvent(self, a0):
#         self.castom_color(window.main_background_color, window.text_color, window.line_color, window.dop_background_color, window.list_background_color, window.tool_bar_color, window.selection_color)
#         return super().showEvent(a0)

#     def castom_color(self, main_background_color, text_color, line_color, dop_background_color, list_background_color, tool_bar_color, selection_color):
#         self.setStyleSheet(f"background-color: {main_background_color};")
#         self.ui.lineEdit.setStyleSheet(f"background-color: {dop_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
#         self.ui.pushButton.setStyleSheet(f"background-color: {dop_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
#         self.ui.comboBox.setStyleSheet(f"background-color: {list_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
#         self.ui.text_edit.setStyleSheet(f"background-color: {list_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
#         self.ui.back.setStyleSheet(f"background-color: {list_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
#         self.ui.next.setStyleSheet(f"background-color: {list_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")


#     def info_locate(self, dop = False):
#         try:
#             com = self.ui.lineEdit.text()
#             com = Locate_skill.new_text_lower(com)         # обработка текста из поля 'skill_show'
#             if com == None: return None

#             print(f' - info_locate start works: {com}')
#             window.work_bekap.write(f' - info_locate start works: {com}\n')
            

#             # Поиск навыка
#             skill_list = Locate_skill.new_info_locate(com, dop, self.ui.comboBox.currentText())
#             print(skill_list)
#             if skill_list[0] == True:
#                 self.info = skill_list[1]
#                 self.i = skill_list[2]
#                 skill_list = None
            
#             else: skill_list = skill_list[1]
#             print(skill_list)

#             if type(skill_list) == list and len(skill_list) > 0:        # открывает форму выбора навыка
#                 self.skill_window = Dop_Skill_form()
#                 self.skill_window.show()
#                 self.skill_list = skill_list
#                 self.skill_window.show_txt(Dop_Skill_form.txt())
                
#             self.ui.text_edit.setPlainText(self.info)

#             # print(f' - info_locate finish works\n      result: "{self.ui.text_edit.toPlainText()}"')
#             print(f' - info_locate finish works\n      result: "{skill_list}"')
#             window.work_bekap.write(f' - info_locate finish works\n      result: "{self.ui.text_edit.toPlainText()}"\n\n')

#         except BaseException  as error:
#             window._errors_file.write(f' - {traceback.format_exc()}\n\n')


#     def change_skill(self):
#         try:
#             self.i = 0
#             if self.ui.comboBox.currentText() == 'Умения': f = Skills(self.i)
#             elif self.ui.comboBox.currentText() == 'Преимущества': f = Preim(self.i)
#             else: f = Nedo(self.i)

#             self.max_number = f.max_count
#             self.change_skill_show(self.i)

#         except BaseException  as error:
#             window._errors_file.write(f' - {traceback.format_exc()}\n\n')


#     def change_skill_show(self, i):
#         try:
#             if self.ui.comboBox.currentText() == 'Умения': f = Skills(i)
#             elif self.ui.comboBox.currentText() == 'Преимущества': f = Preim(i)
#             else: f = Nedo(i)
            
#             self.info = f.show_all_text()
#             self.ui.text_edit.setPlainText(self.info)

#         except BaseException  as error:
#             window._errors_file.write(f' - {traceback.format_exc()}\n\n')


#     def back(self):
#         try:
#             if type(self.i) != int: self.i = 0
            
#             if 0 < self.i: self.i -= 1
#             else: self.i = self.max_number - 1
#             self.change_skill_show(self.i)
#         except BaseException  as error:
#             window._errors_file.write(f' - {traceback.format_exc()}\n\n')


#     def next(self):
#         try:
#             if type(self.i) != int: self.i = 0

#             if self.i < self.max_number - 1: self.i += 1     
#             else: self.i = 0
#             self.change_skill_show(self.i)
        
#         except BaseException  as error:
#             window._errors_file.write(f' - {traceback.format_exc()}\n\n')




# class Create_skill_menu(QtWidgets.QWidget):
#     def __init__(self, parent=None):
#         super(Create_skill_menu, self).__init__(parent)
#         self.ui = Ui_Create_skill_menu()
#         self.ui.setupUi(self)

#         self.information_window = Ui_Create_skill_menu() # если передать родителя, и установить Modality = True, окно будет модальным
        
#         self.num = 1
#         self.type_change()
        
#         self.ui.type_box.currentTextChanged.connect(self.type_change)
#         self.ui.create_button.clicked.connect(self.create)

#         self.ui.minus_button.clicked.connect(self.click_minus)
#         self.ui.plus_button.clicked.connect(self.click_plus)
        
#     def showEvent(self, a0):
#         self.setStyleSheet(f"background-color: {window.main_background_color};")
#         return super().showEvent(a0)
    

#     def castom_color(self, main_background_color, text_color, line_color, dop_background_color, list_background_color, tool_bar_color, selection_color):
#         try:
#             self.setStyleSheet(f"background-color: {main_background_color};")
            
#             name = ["type_label", "name_label", "eng_name_label", "atr_and_difficulty_label", "prise_label", "prise_box_description_1", "prise_box_description_2", "standart_label", "description_label"]
#             for i in name:
#                 getattr(self.ui, i).setStyleSheet(f"color: {text_color};")
            
#             name = ["name_box", "eng_name_box", "prise_box", "standart_box", "description_box"]
#             for i in name:
#                 getattr(self.ui, i).setStyleSheet(f"background-color: {dop_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
            
#             name = ["type_box", "atr_box", "difficulty_box", "minus_button", "plus_button", "create_button"]
#             for i in name:
#                 getattr(self.ui, i).setStyleSheet(f"background-color: {list_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
            
#             for i in range(1, self.num+1):
#                 if hasattr(self.ui, "prise_box_" + str(int(i))):
#                     print("prise_box_" + str(int(i)))
#                     getattr(self.ui, "prise_box_" + str(int(i))).setStyleSheet(f"background-color: {dop_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
#                     getattr(self.ui, 'prise_check_box_' + str(int(self.num))).setStyleSheet(f'QCheckBox {{ selection-background-color: {selection_color}; color: {text_color}; }}QCheckBox::indicator {{ background-color: {dop_background_color}; }} QCheckBox::indicator:checked {{background-color: {list_background_color};}}')

#             self.ui.prise_line_1.setStyleSheet(f"color: {line_color}")
#             self.ui.prise_line_2.setStyleSheet(f"color: {line_color}")

#         except BaseException  as error:
#             print(error)
#             print(f' - {traceback.format_exc()}\n')
#             window._errors_file.write(f' - {traceback.format_exc()}\n\n')


#     def click_plus(self):
#             # print(f"self.num: {self.num + 1}")
#             self.num += 1
#             setattr(self.ui, "prise_box_" + str(int(self.num)), QtWidgets.QSpinBox())
#             getattr(self.ui, "prise_box_" + str(int(self.num))).setFont(self.ui.font)
#             getattr(self.ui, "prise_box_" + str(int(self.num))).setStyleSheet("background-color: rgb(255, 255, 255);\n""selection-background-color: rgb(166, 166, 166);")
#             getattr(self.ui, "prise_box_" + str(int(self.num))).setMinimum(1)
#             getattr(self.ui, "prise_box_" + str(int(self.num))).setMaximum(999)
#             getattr(self.ui, "prise_box_" + str(int(self.num))).setProperty("value", 1)
            
#             setattr(self.ui, 'prise_check_box_' + str(int(self.num)), QtWidgets.QCheckBox('очков за уровень'))
#             getattr(self.ui, 'prise_check_box_' + str(int(self.num))).setFont(self.ui.font)
#             self.ui.prise_box_layout.addRow(getattr(self.ui, "prise_box_" + str(int(self.num))), getattr(self.ui, 'prise_check_box_' + str(int(self.num))))
#             self.type_change()
#             self.castom_color(window.main_background_color, window.text_color, window.line_color, window.dop_background_color, window.list_background_color, window.tool_bar_color, window.selection_color)


#     def click_minus(self):
#             # print(f"self.num: {self.num}")
#             if self.num > 1:
#                 self.ui.prise_box_layout.removeRow(self.num-1)
#                 delattr(self.ui, "prise_box_" + str(int(self.num)))
#                 delattr(self.ui, 'prise_check_box_' + str(int(self.num)))
#                 self.num -= 1


#     def type_change(self):
#         hide_skill_name = ['prise_label', 'prise_box', 'prise_box_1', 'prise_box_description_1', 'prise_box_description_2', 'prise_line_1', 'prise_line_2', 'prise_check_box_1', 'plus_button', 'minus_button']
#         show_skill_name = ['atr_and_difficulty_label', 'atr_box', 'difficulty_box', 'standart_box', 'standart_label']

#         if self.ui.type_box.currentText() == "Умение":
#             for i in hide_skill_name:
#                 getattr(self.ui, i).hide()

#             for i in show_skill_name:
#                 getattr(self.ui, i).show()


#         else:
#             if self.ui.type_box.currentText() == "Преимущество": 
#                 for i in range(1,self.num+1):
#                     print(getattr(self.ui, f'prise_box_{i}').value())
#                     getattr(self.ui, f'prise_box_{i}').setMinimum(1)
#                     if getattr(self.ui, f'prise_box_{i}').value() < 1: getattr(self.ui, f'prise_box_{i}').setValue(-self.ui.prise_box_1.value())
#                     getattr(self.ui, f'prise_box_{i}').setMaximum(999)

#             else: 
#                 for i in range(1,self.num+1):
#                     print(getattr(self.ui, f'prise_box_{i}').value())
#                     getattr(self.ui, f'prise_box_{i}').setMinimum(-999)
#                     if getattr(self.ui, f'prise_box_{i}').value() > 1: getattr(self.ui, f'prise_box_{i}').setValue(-self.ui.prise_box_1.value())
#                     getattr(self.ui, f'prise_box_{i}').setMaximum(-1)

#             for i in show_skill_name: getattr(self.ui, i).hide()
#             for i in hide_skill_name: getattr(self.ui, i).show()

#         self.castom_color(window.main_background_color, window.text_color, window.line_color, window.dop_background_color, window.list_background_color, window.tool_bar_color, window.selection_color)


#     def create(self):
#         try:
#             if self.ui.type_box.currentText() == "Умение": res = self.skill_create()
#             elif self.ui.type_box.currentText() == "Преимущество": res = self.preim_create(0)
#             else: res = self.preim_create(2)

#             great = r'¯\_(ツ)_/¯'

            
#             if type(res) != list: return None

            
#             text = open(r'.\files\castom_skill.skill', 'r', encoding='utf-8').read().split(r'¯\_(ツ)_/¯')
#             skill_exist = False
            
#             for i in text:
#                 if len(i.split("\n")) < 3: continue
#                 if res[3].lower() == i.split("\n")[2].lower():
#                     reply = QtWidgets.QMessageBox.question(self, 'Создание навыка', "Такой навык уже существует. Заменить его?", QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.Cancel)
#                     if reply == QtWidgets.QMessageBox.Yes:
#                         file = ''
#                         for g in text:
#                             print('g:', g)
#                             if g != i and g != '': file += (f'{great}{g}')
#                             elif g == i: file += f'{great}\n{res[0]}{res[1]}\n'
#                         print('file:', file)
#                         skill_exist = True

#                     else: return None
#                     break
              
#             if skill_exist:
#                 text = open(r'.\files\castom_skill.skill', 'w', encoding='utf-8')
#                 text.write(file)
#                 text.close()

#             else:
#                 file = open(r'.\files\castom_skill.skill', 'a', encoding='utf-8')
#                 file.write(f'{great}\n{res[0]}{res[1]}\n')
#                 file.close()

#             text = open(r'.\files\castom_skill_name.skill', 'r', encoding='utf-8').read().split("\n")[0:3]
#             file = open(r'.\files\castom_skill_name.skill', 'w', encoding='utf-8')

#             if skill_exist:
#                 text_i = []
#                 for i in text:
#                     text_1 = ''
#                     for g in i.split(', '):
#                         if g.split(': ')[0] != res[3]: text_1 += g
#                     text_i.append(text_1)

#                 text = text_i
            
#             for i in range(3):
#                 file.write(text[i])
#                 if res[0] == i:
#                     print(res[2])
#                     if len(text[i]) == 0: file.write(f'{res[2]}')
#                     else: file.write(f', {res[2]}')
#                 file.write("\n")
            
#             file.close()
#             self.close()


#         except BaseException  as error:
#             print(f' - {traceback.format_exc()}\n\n')
#             window._errors_file.write(f' - {traceback.format_exc()}\n\n')


#     def skill_create(self):
#         try:
#             name = self.ui.name_box.text()
#             eng_name = self.ui.eng_name_box.text()

#             skill = self.ui.atr_box.currentText()
#             difficulty = self.ui.difficulty_box.currentText()

#             standart = self.ui.standart_box.text()
#             description = self.ui.description_box.toPlainText()

#             if len(name) == 0 or len(eng_name) == 0 or len(description) == 0 or len(standart) == 0: return None


#             full_text = ''
#             for i in name, eng_name, f"{skill}/{difficulty}", f"По умолчанию: {standart}", description:
#                 full_text += f'\n{i}'
#             # print('full_text:', full_text)


#             sl = {'Легкое': 0, 'Среднее': 1, 'Тяжелое': 2, 'Очень тяжелое': 3}
#             skill_name = {'ЛОВ': 'DX', 'ИНТ': 'IQ', 'ЗД': 'HT',  'Восп': 'PER', 'Воля': 'WILL'}

#             skill = skill_name[skill]
#             difficulty = sl[difficulty]

#             skill_name = f"{name}: {skill}/{difficulty}"
#             # print('skill_name:', skill_name)

#             return [1, full_text, skill_name, name]

#         except BaseException  as error:
#             window._errors_file.write(f' - {traceback.format_exc()}\n\n')


#     def preim_create(self, nedo_or_preim):
#         try:
#             name = self.ui.name_box.text()
#             eng_name = self.ui.eng_name_box.text()

#             prise = self.ui.prise_box.text()
#             prise_1 = []
#             for i in range(1, self.num+1):
#                 prise_i = getattr(self.ui, f'prise_box_{i}').value()
#                 if getattr(self.ui, f'prise_check_box_{i}').isChecked(): prise_i = str(int(prise_i))+'+'
#                 prise_1.append(prise_i)

#             description = self.ui.description_box.toPlainText()

#             if len(name) == 0 or len(eng_name) == 0 or len(description) == 0 or len(prise) == 0: return None


#             full_text = ''
#             for i in name, eng_name, prise, description:
#                 full_text += f'\n{i}'
#             print('full_text:', full_text)


#             preim_name = f'{name}: {prise_1}'.replace("'", '')
#             print('preim_name:', preim_name)

#             return [nedo_or_preim, full_text, preim_name, name]

#         except BaseException  as error:
#             window._errors_file.write(f' - {traceback.format_exc()}\n\n')




# class DM_list(QtWidgets.QWidget):
#     def __init__(self, URL, parent=None):
#         super(DM_list, self).__init__(parent)
#         self.ui = Ui_DM_list()
#         self.ui.setupUi(self)

#         self.information_window = Ui_DM_list() # если передать родителя, и установить Modality = True, окно будет модальным
#         self._URL = URL
#         self.person_i = 0
#         self.del_index = 0
#         self.person = Attribute()
#         self._errors_file = open(r"./files/errors.txt", 'a', encoding='utf-8') 

#         self.ui.plus_person_button.clicked.connect(self.person_new_click)


#     def showEvent(self, a0):
#         self.castom_color(window.main_background_color, window.text_color, window.line_color, window.dop_background_color, window.list_background_color, window.tool_bar_color, window.selection_color)
#         return super().showEvent(a0)

#     def FP_silder_change(self, id, j):
#         getattr(self, f"FP_value_label_{j}_{id}").setText(f"{getattr(self, f"FP_silder_{j}_{id}").value()}/{getattr(self, f"FP_silder_{j}_{id}").maximum()}")

#     def HP_silder_change(self, id, j):
#         getattr(self, f"HP_value_label_{j}_{id}").setText(f"{getattr(self, f"HP_silder_{j}_{id}").value()}/{getattr(self, f"HP_silder_{j}_{id}").maximum()}")

#     def person_del(self, id):
#         try:
#             print("start", self.del_index)
#             for j in range(self.del_index):
#                 if hasattr(self, f"HP_label_{j+1}_{id}"):
#                     for k in ["HP_label", "HP_silder", "HP_value_label", "line", "FP_label", "FP_silder", "FP_value_label", "person_delet_button", "HgridLayout"]:
#                         print(f"{k}_{j+1}_{id}", hasattr(self, f"HP_label_{j+1}_{id}"))
#                         getattr(self, f"{k}_{j+1}_{id}").deleteLater()
#                         delattr(self, f"{k}_{j+1}_{id}")

            
#             for i in ["gridLayout", "Hhelp_wiget", "del_button", "name", "description", "plus_person_button"]:
#                 getattr(self, f"{i}_{id}").deleteLater()
#                 delattr(self, f"{i}_{id}")

#         except BaseException  as error:
#             self._ERROR


#     def ones_person_del(self, id, j):
#         try:
#             print(j)
#             if hasattr(self, f"HP_label_{j}_{id}"):
#                 for i in ["HP_label", "HP_silder", "HP_value_label", "line", "FP_label", "FP_silder", "FP_value_label", "person_delet_button", "HgridLayout"]:
#                     getattr(self, f"{i}_{j}_{id}").deleteLater()
#                     delattr(self, f"{i}_{j}_{id}")

#         except BaseException  as error:
#             self._ERROR



#     def one_person_plus(self, wigets, ind, max_FP, FP_now, max_HP, HP_now):
#         try:
#             j = ind
#             print(j)
#             ind = self.person_i
#             max_FP_HP = {"HP": [max_HP, HP_now], "FP": [max_FP, FP_now]}

#             wigets[f"HgridLayout_{j}"] = QtWidgets.QHBoxLayout()
#             wigets[f'HgridLayout_{j}'].setSizeConstraint(QtWidgets.QLayout.SetMinimumSize)

#             # line
#             wigets[f'line_{j}'] = QtWidgets.QFrame()
#             wigets[f'line_{j}'].setWindowModality(QtCore.Qt.NonModal)
#             wigets[f'line_{j}'].setFrameShadow(QtWidgets.QFrame.Plain)
#             wigets[f'line_{j}'].setLineWidth(1)
#             wigets[f'line_{j}'].setMidLineWidth(0)
#             wigets[f'line_{j}'].setFrameShape(QtWidgets.QFrame.VLine)

#             HP_FP = {"HP": "ЕЖ", "FP": "ЕУ"}
#             for i in HP_FP:
#                 wigets[f"{i}_label_{j}"] = QtWidgets.QLabel(HP_FP[i])
#                 wigets[f"{i}_label_{j}"].setFont(self.ui.font)

#                 wigets[f"{i}_silder_{j}"] = QtWidgets.QSlider()
#                 wigets[f"{i}_silder_{j}"].setOrientation(QtCore.Qt.Horizontal)
#                 wigets[f"{i}_silder_{j}"].setMaximum(int(max_FP_HP[i][0]))
#                 wigets[f"{i}_silder_{j}"].setValue(int(max_FP_HP[i][1]))
#                 wigets[f"{i}_silder_{j}"].setPageStep(1)

#                 wigets[f"{i}_value_label_{j}"] = QtWidgets.QLabel(f"{int(max_FP_HP[i][1])}/{int(max_FP_HP[i][0])}")
#                 wigets[f"{i}_value_label_{j}"].setFont(self.ui.font)

#             wigets[f"HP_silder_{j}"].valueChanged.connect(lambda: self.HP_silder_change(ind, j))
#             wigets[f"FP_silder_{j}"].valueChanged.connect(lambda: self.FP_silder_change(ind, j))

#             # кнопка удаления и добавления
#             wigets[f"person_delet_button_{j}"] = QtWidgets.QPushButton("x")
#             wigets[f"person_delet_button_{j}"].setFixedSize(25, 25)
#             wigets[f"person_delet_button_{j}"].clicked.connect(lambda: self.ones_person_del(ind, j))

#             wigets = self.show_wiget(wigets, j)
#             self.del_index += 1

#             # Сохраняет все виджеты
#             for i in list(wigets.keys()):
#                 setattr(self, f"{i}_{self.person_i}", wigets[i])

#             self.castom_color(window.main_background_color, window.text_color, window.line_color, window.dop_background_color, window.list_background_color, window.tool_bar_color, window.selection_color)

#             return wigets
        

#         except BaseException  as error:
#             print((f' - {traceback.format_exc()}\n\n'))
#             self._ERROR


#     def show_wiget(self, wigets, j):
#         wigets['HgridLayout'].addLayout(wigets[f"HgridLayout_{j}"])

#         for i in ["HP_label", "HP_silder", "HP_value_label", "line", "FP_label", "FP_silder", "FP_value_label", "person_delet_button"]:
#             wigets[f'HgridLayout_{j}'].addWidget(wigets[f"{i}_{j}"])

#         wigets['gridLayout'].addWidget(wigets['Hhelp_wiget'])
#         wigets['gridLayout'].addWidget(wigets['plus_person_button'])

#         return wigets


#     def person_new_click(self):
#         try:
#             self.person_i += 1
#             ind = self.person_i

#             name, text = self.start_open()
#             if not(name and text):
#                 self.person_i -= 1
#                 return None
            
#             max_FP, max_HP = self.person.FP, self.person.HP
#             FP_now, HP_now = self.person.FP_now, self.person.HP_now

#             wigets = {"gridLayout": QtWidgets.QVBoxLayout(), "Hhelp_wiget": QtWidgets.QWidget(), "del_button": QtWidgets.QPushButton("x"), "name": QtWidgets.QLineEdit(name), "description": QtWidgets.QTextEdit()}

#             # Поля
#             wigets['gridLayout'].setSizeConstraint(QtWidgets.QLayout.SetDefaultConstraint)
#             self.ui.maingridLayout.addLayout(wigets['gridLayout'])

#             wigets['Hhelp_wiget'].setMinimumWidth(450)

#             wigets["HgridLayout"] = QtWidgets.QVBoxLayout(wigets['Hhelp_wiget'])
#             wigets['HgridLayout'].setSizeConstraint(QtWidgets.QLayout.SetMinimumSize)
            

#             # Кнопка
#             wigets['del_button'].setFixedSize(25, 25)
#             wigets['del_button'].clicked.connect(lambda: self.person_del(ind))

#             # Название
#             wigets['name'].setFont(self.ui.font)
#             wigets['name'].setStyleSheet("background-color: rgb(255, 255, 255);\nselection-background-color: rgb(166, 166, 166);")
#             wigets['name'].setFrame(False)
            
#             # Поле
#             wigets['description'].setText(text)
#             wigets['description'].setFont(self.ui.font)
#             wigets['description'].setStyleSheet("background-color: rgb(255, 255, 255);\nselection-background-color: rgb(166, 166, 166);")
#             wigets['description'].setFrameStyle(False)


#             # Добавление элементов в поля
#             wigets['gridLayout'].addWidget(wigets['del_button'])
#             wigets['gridLayout'].addWidget(wigets['name'])
#             wigets['gridLayout'].addWidget(wigets['description'])

#             # FP и HP
#             wigets['plus_person_button'] = QtWidgets.QPushButton("+")
#             wigets['plus_person_button'].clicked.connect(lambda: self.one_person_plus(wigets, self.del_index, max_FP, FP_now, max_HP, HP_now))

#             wigets = self.one_person_plus(wigets, self.del_index, max_FP, FP_now, max_HP, HP_now)

#             # # Сохраняет все виджеты
#             # for i in list(wigets.keys()):
#             #     setattr(self, f"{i}_{self.person_i}", wigets[i])
            
#         except BaseException  as error:
#             print(f' - {traceback.format_exc()}\n\n')
#             self._ERROR


#     # открытие листа
#     def start_open(self):
#         try:
#             self.person = Attribute()
#             file = QFileDialog.getOpenFileName(self, "Open file", self._URL, "(*.punp)")
#             if file == ('', ''): return False, False

#             self._URL = QFileDialog().directoryUrl().toString()
#             self.file = list(file)[0]
#             file = (open(file[0], 'r', encoding='utf-8')).read()

#             skill = re.findall(r'.+[{][\S][^}]+[}]', file)
#             skill += re.findall(r'.+[{][0-9A-zА-я ][]+[}]', file)

#             for i in range(len(skill)):
#                 skill[i] = str(skill[i]).split(" = ", 1)
#                 setattr(self.person, skill[i][0], skill[i][1].replace('{', '').replace('}', ''))

#             name, text = self._open()
#             return name, text
        
#         except BaseException  as error:
#             self._ERROR


#     # собирка листа
#     def _open(self):
#         try:
#             print(self.person.BS, self.person.BS_prise)

#             name = f'{self.person.name} [{self.person.prise}/{self.person.max_prise}]\n'
#             text = f'        атрибуты [{int(self.person.main_praise)+int(self.person.bonus_prise)}]:\n'
    
#             if self.person.DMG_prise != 0:
#                 text += f'СИЛ {self.person.ST} [{int(self.person.ST_prise)}]        ЕЖ {self.person.HP_now}/{self.person.HP} [{int(self.person.HP_prise)}]	  повр {self.person.DMG} {int(self.person.DMG_prise)}\n'
#             else:
#                 text += f'СИЛ {self.person.ST} [{int(self.person.ST_prise)}]        ЕЖ {self.person.HP_now}/{self.person.HP} [{int(self.person.HP_prise)}]	  повр {self.person.DMG}\n'
#             text += f'ЛОВ {self.person.DX} [{int(self.person.DX_prise)}]        БC {float(self.person.BS)} [{int(self.person.BS_prise)}]        БД {self.person.MOVE} [{int(self.person.MOVE_prise)}]\n'
#             text += f'ИН {self.person.IQ} [{int(self.person.IQ_prise)}]        воля {self.person.WILL} [{int(self.person.WILL_prise)}]      восп {self.person.PER} [{int(self.person.PER_prise)}]\n'
#             text += f'ЗД {self.person.HT} [{int(self.person.HT_prise)}]        ЕУ {self.person.FP_now}/{self.person.FP} [{int(self.person.FP_prise)}]\n\n'
        
#             text += f'        преимущества[{self.person.preim_prise}]:\n'
#             text += f'{self.person.preim}\n\n'
#             text += f'        недостатки[{self.person.nedo_prise}]:\n'
#             text += f'{self.person.nedo}\n\n'
#             text += f'        умения[{self.person.skill_prise}]:\n'
#             text += f'{self.person.skill}\n\n'


#             if str(self.person.weight) == "True":
#                 text += f'        Инвентарь [{self.person.now_weight}/{self.person.BL}]:\n'
#             else:
#                 text += f'        Инвентарь:\n'
#             text += f'{self.person.inventary}\n\n'

#             if self.person.note1 != "":
#                 text += f'        {self.person.note1_name}:\n'
#                 text += f'{self.person.note1}\n\n'

#             if self.person.note2 != "":
#                 text += f'        {self.person.note2_name}:\n'
#                 text += f'{self.person.note2}\n\n'

#             if self.person.spel != "":
#                 if str(self.person.mag) == 'True':
#                     text += f'        Заклинания [{self.person.spel_prise}]:\n'
#                 else:
#                     text += f'        Заметки:\n'
#                 text += f'{self.person.spel}\n\n'

#             return name, text
        
#         except BaseException  as error:
#             self._ERROR


#     def castom_color(self, main_background_color, text_color, line_color, dop_background_color, list_background_color, tool_bar_color, selection_color):
#         self.setStyleSheet(f"background-color: {main_background_color};")
#         self.ui.main_label.setStyleSheet(f"color: {text_color};")
#         self.ui.plus_person_button.setStyleSheet(f"background-color: {list_background_color};\ncolor: {text_color}")
        
#         for ii in range(self.del_index+1):
#             for j in range(self.person_i+1):
#                 for i in {"HP": "ЕЖ", "FP": "ЕУ"}:
#                     if hasattr(self, f"{i}_label_{ii}_{j}"):
#                         getattr(self, f"person_delet_button_{ii}_{j}").setStyleSheet(f"background-color: {list_background_color};\ncolor: {text_color}")
#                         getattr(self, f"{i}_label_{ii}_{j}").setStyleSheet(f"color: {text_color};")
#                         getattr(self, f"{i}_silder_{ii}_{j}").setStyleSheet(f"selection-background-color: {selection_color};")
#                         getattr(self, f"{i}_value_label_{ii}_{j}").setStyleSheet(f"color: {text_color};")

#         for i in range(self.person_i):
#             if hasattr(self, f"name_{i+1}"):
#                 getattr(self, f"del_button_{i+1}").setStyleSheet(f"background-color: {list_background_color};\ncolor: {text_color}")
#                 getattr(self, f"name_{i+1}").setStyleSheet(f"background-color: {dop_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color}")
#                 getattr(self, f"description_{i+1}").setStyleSheet(f"background-color: {dop_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color}")
#                 getattr(self, f"plus_person_button_{i+1}").setStyleSheet(f"background-color: {list_background_color};\ncolor: {text_color}")



# class Dark_theme(QtWidgets.QWidget):
#     def __init__(self, parent=None):
#         super(Dark_theme, self).__init__(parent)
#         self.ui = Ui_Dark_theme()
#         self.ui.setupUi(self)

#         self.information_window = Ui_Dark_theme() # если передать родителя, и установить Modality = True, окно будет модальным
        
#         self.color = QtGui.QColor()
#         # устанавливает цвета, как в основном окне
#         self.main_background_color = window.main_background_color
#         self.text_color = window.text_color
#         self.line_color = window.line_color
#         self.dop_background_color = window.dop_background_color
#         self.list_background_color = window.list_background_color
#         self.tool_bar_color = window.tool_bar_color
#         self.selection_color = window.selection_color

#         self.change_text()
#         if window.ui.dark_theme.isChecked(): self.ui.checkBox.setChecked(True)

#         self.ui.comboBox.currentTextChanged.connect(self.change_text)
#         self.ui.color_edit.currentColorChanged.connect(self.change)
#         self.ui.checkBox.stateChanged.connect(self.cheak)


#     def change(self):
#         name = self.ui.comboBox.currentText()
#         setattr(self, name, f"rgb{self.ui.color_edit.currentColor().red(), self.ui.color_edit.currentColor().green(), self.ui.color_edit.currentColor().blue()}")
#         window.theme_change(self.main_background_color, self.text_color, self.line_color, self.dop_background_color, self.list_background_color, self.tool_bar_color, self.selection_color)

#     def change_text(self):
#         text = getattr(self, self.ui.comboBox.currentText()).replace("rgb(", '').replace(")", "").split(", ")
#         self.color.setRed(int(text[0]))
#         self.color.setGreen(int(text[1]))
#         self.color.setBlue(int(text[2]))
#         self.ui.color_edit.setCurrentColor(self.color)

#     def cheak(self):
#         if self.ui.checkBox.isChecked():
#             window.icon = True
#             icon_plus = QtGui.QIcon("./icon/font_plus_dark.png")
#             icon_minus = QtGui.QIcon("./icon/font_minus_dark.png")

#         else:
#             window.icon = False
#             icon_plus = QtGui.QIcon("./icon/font_plus.png")
#             icon_minus = QtGui.QIcon("./icon/font_minus.png")

#         window.ui.action_kegel_plus.setIcon(icon_plus)
#         window.ui.action_kegel_minus.setIcon(icon_minus)


#     def castom_font(self, font=None, kegel=10):
#         if font == None: return False
#         self.ui.font = font
#         self._kegel = kegel
#         self.new_kegel(0)


#     def new_kegel(self, n):
#         if self._kegel + n > 0:
#             self._kegel += n
#             # self.ui.font.setBold(False)
#             self.ui.font.setPointSizeF(self._kegel)
            
#             self.ui.color_edit.setFont(self.ui.font)
#             self.ui.comboBox.setFont(self.ui.font)
#             self.ui.checkBox.setFont(self.ui.font)


