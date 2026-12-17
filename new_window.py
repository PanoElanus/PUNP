from skills_preim_nedo import *
import random

# Импорт библеотеки pyqt5
from PyQt5.QtWidgets import QApplication, QMainWindow, QFileDialog
from PyQt5 import QtWidgets, QtGui#, QtCore

# Импорт сборок допокон
from dop_window.text import Ui_text
from dop_window.skill import Ui_Form
from dop_window.dice import Ui_dice
from dop_window.max_prise import Ui_max_prise
from dop_window.show_window import Ui_info_window
from dop_window.invent_window import Ui_invent_window
from dop_window.skill_show import Ui_Skill_show
from dop_window.create_skill_menu import Ui_Create_skill_menu


# ДОПОЛНИТЕЛЬНЫЕ ОКНА
class Skill_form(QtWidgets.QWidget):
    def __init__(self, window, parent=None):
        super(Skill_form, self).__init__(parent)
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.information_window = Ui_Form() # если передать родителя, и установить Modality = True, окно будет модальным

        self.wind = window
        self.ui.skill_number_button.clicked.connect(self.show_one_skill)
        
        self.ui.listWidget.itemDoubleClicked.connect(self.show_one_skill)

    @staticmethod
    def txt(window):
        i = window.skill_list
        return i

    def show_txt(self, text):
        self.ui.listWidget.addItems(text)

    def show_one_skill(self):
        j = self.ui.listWidget.currentRow()
        text = self.wind.ui.skill_show.text()
        self.wind.ui.skill_show.setText(self.wind.skill_list[j])
        self.wind.info_locate(self.wind.skill_list[j])
        self.wind.ui.skill_show.setText(text)
        self.close()



class Valuta_form(QtWidgets.QWidget):
    def __init__(self, window, parent=None):
        super(Valuta_form, self).__init__(parent)
        self.ui = Ui_text()
        self.ui.setupUi(self)

        self.information_window = Ui_text() # если передать родителя, и установить Modality = True, окно будет модальным

        self.wind = window
        self.ui.buttonBox.accepted.connect(self.text)
        self.ui.buttonBox.rejected.connect(self.canel)

        self.ui.lineEdit.returnPressed.connect(self.text)


    def text(self):
        text = self.ui.lineEdit.text()
        self.wind.ui.money_label.setText(text)
        self.wind.person.valuta = text
        self.close()

    def canel(self):
        self.close()



class Note_1_form(QtWidgets.QWidget):
    def __init__(self, window, parent=None):
        super(Note_1_form, self).__init__(parent)
        self.ui = Ui_text()
        self.ui.setupUi(self)

        self.wind = window

        self.ui.label.setText('Введите название поля:')
        self.ui.lineEdit.setText(window.person.note1_name)
        self.ui.lineEdit.selectAll()

        self.information_window = Ui_text() # если передать родителя, и установить Modality = True, окно будет модальным
        
        self.ui.buttonBox.accepted.connect(self.text)
        self.ui.buttonBox.rejected.connect(self.canel)

        self.ui.lineEdit.returnPressed.connect(self.text)


    def text(self):
        text = self.ui.lineEdit.text()
        self.wind.ui.notes_label.setText(text)
        self.wind.person.note1_name = text
        self.close()

    def canel(self):
        self.close()



class Note_2_form(QtWidgets.QWidget):
    def __init__(self, window, parent=None):
        super(Note_2_form, self).__init__(parent)
        self.ui = Ui_text()
        self.ui.setupUi(self)

        self.wind = window

        self.ui.label.setText('Введите название поля:')
        self.ui.lineEdit.setText(self.wind.person.note2_name)
        self.ui.lineEdit.selectAll()

        self.information_window = Ui_text() # если передать родителя, и установить Modality = True, окно будет модальным
        
        self.ui.buttonBox.accepted.connect(self.text)
        self.ui.buttonBox.rejected.connect(self.canel)

        self.ui.lineEdit.returnPressed.connect(self.text)


    def text(self):
        text = self.ui.lineEdit.text()
        self.wind.ui.notes_label_2.setText(text)
        self.wind.person.note2_name = text
        self.close()

    def canel(self):
        self.close()



class Dice_form(QtWidgets.QWidget):
    def __init__(self, window, parent=None):
        super(Dice_form, self).__init__(parent)
        self.ui = Ui_dice()
        self.ui.setupUi(self)

        self.wind = window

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
    def __init__(self, window, parent=None):
        super(Max_prise_form, self).__init__(parent)
        self.ui = Ui_max_prise()
        self.ui.setupUi(self)

        self.information_window = Ui_max_prise() # если передать родителя, и установить Modality = True, окно будет модальным
        self.wind = window
        self.ui.spinBox.setValue(self.wind.person.max_prise)

        self.ui.buttonBox.accepted.connect(self.text)
        self.ui.buttonBox.rejected.connect(self.canel)



    def text(self):
        prise = self.ui.spinBox.value()
        self.wind.ui.person_attrs.setText(f'{self.wind.person.prise}/{prise}')
        self.wind.person.max_prise = prise
        self.close()

    def canel(self):
        self.close()



class Info_form(QtWidgets.QWidget):
    def __init__(self, window, parent=None):
        super(Info_form, self).__init__(parent)
        self.ui = Ui_info_window()
        self.ui.setupUi(self)

        self.information_window = Ui_info_window() # если передать родителя, и установить Modality = True, окно будет модальным

        self.wind = window
        self.ui.skill_browse.setPlainText(self.wind.info)
        self.ui.skill_show.setText(self.wind.info_title)
        
        self.ui.clear_button.clicked.connect(self.clear)
        self.ui.back_button.clicked.connect(self.back)

        self.ui.skill_show_button.clicked.connect(self.skill_locate)
        self.ui.skill_show.textChanged.connect(self.new_info_title)


    def closeEvent(self, event):
        self.back()
        # event.accept()

    def clear(self):
        self.wind.info = ''
        self.ui.skill_browse.clear()
        self.wind.info_title = ''
        self.ui.skill_show.clear()

    def back(self):
        self.wind.ui.skill_show.setText(self.wind.info_title)
        self.wind.ui.skill_browse.setPlainText(self.wind.info)
        self.wind.ui.action_info.toggle()


    def new_info_title(self):
        self.wind.info_title = self.ui.skill_show.text()

    def new_info(self):
        self.ui.skill_browse.setPlainText(self.wind.info)

    def skill_locate(self):
        self.wind.ui.skill_show.setText(self.ui.skill_show.text())
        self.wind.info_locate()
        



class Invent_form(QtWidgets.QWidget):
    def __init__(self, window, parent=None):
        super(Invent_form, self).__init__(parent)
        self.ui = Ui_invent_window()
        self.ui.setupUi(self)

        self.information_window = Ui_invent_window() # если передать родителя, и установить Modality = True, окно будет модальным
        self.wind = window

        self.inventary = window.ui.inventary_list.toPlainText()
        self.ui.textEdit.setText(self.inventary)
        self.ui.weight_box.setValue(window.person.now_weight)
        self.ui.weight_label.setText(f'{self.ui.weight_box.value()}/{window.person.BL}')
        self.show_weight()

        self.ui.weight_box.valueChanged.connect(self.weight_change)

        self.ui.textEdit.textChanged.connect(self.new_invent)

    def showEvent(self, a0):
        self.castom_color(self.wind.main_background_color, self.wind.text_color, self.wind.line_color, self.wind.dop_background_color, self.wind.list_background_color, self.wind.tool_bar_color, self.wind.selection_color)
        return super().showEvent(a0)

    def closeEvent(self, event):
        self.back()
        # event.accept()

    def back(self):
        self.wind.ui.inventary_list.setText(self.inventary)
        self.wind.ui.action_invent_2.toggle()
        self.wind.show_weight()
        self.wind.ui.weight_box.setValue(int(self.wind.person.now_weight))


    def weight_change(self):
        self.wind.person.now_weight = self.ui.weight_box.value()
        self.ui.weight_label.setText(f'{self.ui.weight_box.value()}/{self.wind.person.BL}')


    def new_invent(self):
        self.inventary = self.ui.textEdit.toPlainText()
        self.wind.ui.inventary_list.setText(self.inventary)


    def show_weight(self):
        self.wind.person.weight = self.wind.ui.action_weight.isChecked()
        
        if self.wind.person.weight:
            self.ui.weight_box.show()
            self.ui.weight_label.show()
        else:
            self.ui.weight_box.hide()
            self.ui.weight_label.hide()


    def castom_color(self, main_background_color, text_color, line_color, dop_background_color, list_background_color, tool_bar_color, selection_color):
        self.setStyleSheet(f"background-color: {main_background_color};")
        self.ui.inventary_label.setStyleSheet(f"color: {text_color};")
        self.ui.weight_box.setStyleSheet(f"background-color: {dop_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")
        self.ui.weight_label.setStyleSheet(f"color: {text_color};")
        self.ui.textEdit.setStyleSheet(f"background-color: {dop_background_color};\nselection-background-color: {selection_color};\ncolor: {text_color};")


    def cange_weight(self):
        self.ui.weight_box.value()



# class Invent_form(QtWidgets.QWidget):
#     def __init__(self, window, parent=None):
#         super(Invent_form, self).__init__(parent)
#         self.ui = Ui_invent_window()
#         self.ui.setupUi(self)

#         self.information_window = Ui_invent_window() # если передать родителя, и установить Modality = True, окно будет модальным

#         self.wind = window

#         self.inventary = self.wind.ui.inventaty_list.toPlainText()
#         self.ui.textEdit.setText(self.inventary)
#         self.ui.weight_box.setValue(window.person.now_weight)
#         self.ui.weight_label.setText(f'{self.ui.weight_box.value()}/{window.person.BL}')
#         self.show_weight()

#         self.ui.back_button.clicked.connect(self.back)
#         self.ui.weight_box.valueChanged.connect(self.weight_change)

#         self.ui.textEdit.textChanged.connect(self.new_invent)


        

#     def closeEvent(self, event):
#         self.back()
#         # event.accept()

#     def back(self):
#         self.wind.ui.inventaty_list.setText(self.inventary)
#         self.wind.ui.action_invent.toggle()
#         self.wind.show_weight()
#         self.wind.ui.weight_box.setValue(self.wind.person.now_weight)


#     def weight_change(self):
#         self.wind.person.now_weight = self.ui.weight_box.value()
#         self.ui.weight_label.setText(f'{self.ui.weight_box.value()}/{self.wind.person.BL}')


#     def new_invent(self):
#         self.inventary = self.ui.textEdit.toPlainText()
#         self.wind.ui.inventaty_list.setText(self.inventary)


#     def show_weight(self):
#         self.wind.person.weight = self.wind.ui.action_weight.isChecked()
        
#         if self.wind.person.weight:
#             self.ui.weight_box.show()
#             # self.ui.weight_button.show()
#             self.ui.weight_label.show()
#         else:
#             self.ui.weight_box.hide()
#             # self.ui.weight_button.hide()
#             self.ui.weight_label.hide()


#     def cange_weight(self):
#         self.ui.weight_box.value()

#     # def weight_manage(self):
#     #     self.wind.weight_manage()



class Skill_show_form(QtWidgets.QWidget):
    def __init__(self, window, parent=None):
        super(Skill_show_form, self).__init__(parent)
        self.ui = Ui_Skill_show()
        self.ui.setupUi(self)

        self.information_window = Ui_Skill_show() # если передать родителя, и установить Modality = True, окно будет модальным
        self.wind = window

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

        except Exception:
            self.wind._ERROR("skill_show_change")


    def back(self):
        if 0 < self.i:
            print(self.i)
            self.i -= 1
            self.change_skill_show(self.i)

    def next(self):
        if self.i < self.max_number:
            self.i += 1
            self.change_skill_show(self.i)



class Create_skill_menu(QtWidgets.QWidget):
    def __init__(self, window, parent=None):
        super(Create_skill_menu, self).__init__(parent)
        self.ui = Ui_Create_skill_menu()
        self.ui.setupUi(self)

        self.information_window = Ui_Create_skill_menu() # если передать родителя, и установить Modality = True, окно будет модальным
        self.wind = window
        
        self.num = 1
        self.type_change()
        self.font = QtGui.QFont()
        self.font.setPointSize(10)

        self.ui.type_box.currentTextChanged.connect(self.type_change)
        self.ui.create_button.clicked.connect(self.create)

        self.ui.minus_button.clicked.connect(self.click_minus)
        self.ui.plus_button.clicked.connect(self.click_plus)




    def click_plus(self):
            # print(f"self.num: {self.num + 1}")
            self.num += 1
            setattr(self.ui, "prise_box_" + str(int(self.num)), QtWidgets.QSpinBox())
            getattr(self.ui, "prise_box_" + str(int(self.num))).setFont(self.font)
            getattr(self.ui, "prise_box_" + str(int(self.num))).setStyleSheet("background-color: rgb(255, 255, 255);\n""selection-background-color: rgb(166, 166, 166);")
            getattr(self.ui, "prise_box_" + str(int(self.num))).setMinimum(1)
            getattr(self.ui, "prise_box_" + str(int(self.num))).setMaximum(999)
            getattr(self.ui, "prise_box_" + str(int(self.num))).setProperty("value", 1)
            
            setattr(self.ui, 'prise_check_box_' + str(int(self.num)), QtWidgets.QCheckBox('очков за уровень'))
            getattr(self.ui, 'prise_check_box_' + str(int(self.num))).setFont(self.font)
            self.ui.prise_box_layout.addRow(getattr(self.ui, "prise_box_" + str(int(self.num))), getattr(self.ui, 'prise_check_box_' + str(int(self.num))))
            self.type_change()


    def click_minus(self):
            # print(f"self.num: {self.num}")
            if self.num > 1:
                self.ui.prise_box_layout.removeRow(self.num-1)
                delattr(self.ui, "prise_box_" + str(int(self.num)))
                delattr(self.ui, 'prise_check_box_' + str(int(self.num)))
                self.num -= 1



    def type_change(self):
        hide_skill_name = ['prise_label', 'prise_box', 'prise_box_1', 'prise_box_description_1', 'prise_box_description_2', 'prise_line_1', 'prise_line_2', 'prise_check_box_1', 'plus_button', 'minus_button']
        show_skill_name = ['atr_and_difficulty_label', 'atr_box', 'difficulty_box', 'standart_box', 'standart_label']

        if self.ui.type_box.currentText() == "Умение":
            for i in hide_skill_name:
                getattr(self.ui, i).hide()

            for i in show_skill_name:
                getattr(self.ui, i).show()



        else:
            if self.ui.type_box.currentText() == "Преимущество": 
                for i in range(1,self.num+1):
                    print(getattr(self.ui, f'prise_box_{i}').value())
                    getattr(self.ui, f'prise_box_{i}').setMinimum(1)
                    if getattr(self.ui, f'prise_box_{i}').value() < 1:
                        getattr(self.ui, f'prise_box_{i}').setValue(-self.ui.prise_box_1.value())
                    getattr(self.ui, f'prise_box_{i}').setMaximum(999)


            else: 
                for i in range(1,self.num+1):
                    print(getattr(self.ui, f'prise_box_{i}').value())
                    getattr(self.ui, f'prise_box_{i}').setMinimum(-999)
                    if getattr(self.ui, f'prise_box_{i}').value() > 1:
                        getattr(self.ui, f'prise_box_{i}').setValue(-self.ui.prise_box_1.value())
                    getattr(self.ui, f'prise_box_{i}').setMaximum(-1)


            for i in show_skill_name:
                getattr(self.ui, i).hide()

            for i in hide_skill_name:
                getattr(self.ui, i).show()


    def create(self):
        try:
            if self.ui.type_box.currentText() == "Умение": res = self.skill_create()
            elif self.ui.type_box.currentText() == "Преимущество": res = self.preim_create(1)
            else: res = self.preim_create(2)

            if type(res) == list:
                print(res)
                file = open(r'.\files\castom_skill.skill', 'a', encoding='utf-8')
                file.write(f'¯\_(ツ)_/¯\n{res[0]}{res[1]}\n')
                file.close()

                text = open(r'.\files\castom_skill_name.skill', 'r', encoding='utf-8').read().split('\n')[0:3]
                file = open(r'.\files\castom_skill_name.skill', 'w', encoding='utf-8')
                

                for i in range(3):
                    file.write(text[i])
                    if res[0] == i:
                        file.write(f', {res[2]}')
                    file.write('\n')
                    
                file.close()


        except Exception:
            self.wind._ERROR("create_skill")


    def skill_create(self):
        try:
            name = self.ui.name_box.text()
            eng_name = self.ui.eng_name_box.text()

            skill = self.ui.atr_box.currentText()
            difficulty = self.ui.difficulty_box.currentText()

            standart = self.ui.standart_box.text()
            description = self.ui.description_box.toPlainText()


            full_text = ''
            for i in name, eng_name, f"{skill}/{difficulty}", f"По умолчанию: {standart}", description:
                full_text += f'\n{i}'
            # print('full_text:', full_text)


            sl = {'Легкое': 0, 'Среднее': 1, 'Тяжелое': 2, 'Очень тяжелое': 3}
            skill_name = {'ЛОВ': 'DX', 'ИНТ': 'IQ', 'ЗД': 'HT',  'Восп': 'PER', 'Воля': 'WILL'}

            skill = skill_name[skill]
            difficulty = sl[difficulty]

            skill_name = f"{name}: {skill}/{difficulty}"
            # print('skill_name:', skill_name)

            return [1, full_text, skill_name]

        except Exception:
            self.wind._ERROR("skill_create")


    def preim_create(self, nedo_or_preim):
        try:
            name = self.ui.name_box.text()
            eng_name = self.ui.eng_name_box.text()

            prise = self.ui.prise_box.text()
            prise_1 = []
            for i in range(1, self.num+1):
                prise_i = getattr(self.ui, f'prise_box_{i}').value()
                if getattr(self.ui, f'prise_check_box_{i}').isChecked(): prise_i = str(int(prise_i))+'+'
                prise_1.append(prise_i)

            description = self.ui.description_box.toPlainText()


            full_text = ''
            for i in name, eng_name, prise, description:
                full_text += f'\n{i}'
            print('full_text:', full_text)


            preim_name = f'{name}: {prise_1}'.replace("'", '')
            print('preim_name:', preim_name)

            return [nedo_or_preim, full_text, preim_name]

        except Exception:
            self.wind._ERROR("preim_create")


