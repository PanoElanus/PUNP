
# ████─████─█──█─████─███─█───████─█──█─█─█─███────█──█─███─████──████─████─█─█─████─████─███────████─████─████─████─████─████─█───█─█───█
# █──█─█──█─██─█─█──█─█───█───█──█─██─█─█─█─█──────██─█─█───█──██─█──█─█────█─█─█──█─█──█─█──────█──█─█──█─█──█─█────█──█─█──█─██─██─██─██
# ████─████─█─██─█──█─███─█───████─█─██─█─█─███────█─██─███─█──██─█──█─█─██─█─█─████─████─███────████─████─█──█─█─██─████─████─█─█─█─█─█─█
# █────█──█─█──█─█──█─█───█───█──█─█──█─█─█───█────█──█─█───█──██─█──█─█──█─█─█─█─█──█──────█────█────█─█──█──█─█──█─█─█──█──█─█───█─█───█
# █────█──█─█──█─████─███─███─█──█─█──█─███─███────█──█─███─████──████─████─███─█─█──█────███────█────█─█──████─████─█─█──█──█─█───█─█───█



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
from PUNP_window import PUNP_window 

# # Импорт сборок допокон
# from old.wiget_window import Ui_text, Ui_Skill_Form, Dice_form, Ui_info_window, Ui_invent_window, Ui_Skill_show, Ui_Create_skill_menu, Ui_Dark_theme
# from old.DM_list import Ui_DM_list
# from old.help import Help_show_form, Start_list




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
    window = PUNP_window()

    app.setWindowIcon(QtGui.QIcon('/icon/icon.ico'))
    app.setStyle('Fusion')

    if Open == True:
        window.open_as(file_path)
    
    window.show()
    # sys.exit(app.exec())
    app.exec()


except BaseException  as error:
    print('f')
    try:
        file = open("./files/errors.txt", 'a', encoding='utf-8')
        # file.write(f' - {repr(error)}\n')
        file.write(f' - {traceback.format_exc()}\n')
        file.close()
    except BaseException  as file_error:
        print(file_error)
        file = open("./files/errors.txt", 'w', encoding='utf-8')
        file.close()
    
    # print(f' - {error}')
    traceback.print_exc()

finally:
    print(' - PanoElanus Universal Nedogurps Program end works')
    file_res = open("./files/history.txt", 'a', encoding='utf-8')
    file_res.write(' - PanoElanus Universal Nedogurps Program end works')


