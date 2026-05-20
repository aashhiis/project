from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QListWidget, QLineEdit, QTextEdit, QPushButton, QMessageBox
)
import json
import os

FILE_NAME = "countries_guide.json"

countries = {
    "Казахстан": "Столица: Астана\nПлощадь: 2 724 900 км²\nФакт: Казахстан — 9-я страна в мире по площади.",
    "Индия": "Столица: Нью-Дели\nНаселение: более 1,4 млрд человек\nФакт: Индия — одна из самых населённых стран мира.",
    "Япония": "Столица: Токио\nФакт: Япония известна технологиями, культурой и высоким уровнем развития."
}


def load_data():
    if not os.path.exists(FILE_NAME):
        save_data(countries)
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        return json.load(file)


def save_data(data):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


app = QApplication([])

window = QWidget()
window.resize(900, 600)
window.setWindowTitle("Электронный путеводитель по странам мира")

data = load_data()

main_layout = QHBoxLayout()
left_layout = QVBoxLayout()
right_layout = QVBoxLayout()
buttons_layout = QHBoxLayout()

list_countries = QListWidget()
text_info = QTextEdit()
name_input = QLineEdit()

name_input.setPlaceholderText("Введите название страны...")
text_info.setPlaceholderText("Введите информацию о стране...")

add_button = QPushButton("Добавить")
delete_button = QPushButton("Удалить")
edit_button = QPushButton("Изменить")

buttons_layout.addWidget(add_button)
buttons_layout.addWidget(edit_button)
buttons_layout.addWidget(delete_button)

left_layout.addWidget(list_countries)

right_layout.addWidget(name_input)
right_layout.addWidget(text_info)
right_layout.addLayout(buttons_layout)

main_layout.addLayout(left_layout, 2)
main_layout.addLayout(right_layout, 5)

window.setLayout(main_layout)


def update_list():
    list_countries.clear()
    for country in data:
        list_countries.addItem(country)


def show_country_info():
    selected = list_countries.currentItem()
    if selected:
        country = selected.text()
        name_input.setText(country)
        text_info.setText(data[country])


def add_country():
    country = name_input.text().strip()
    info = text_info.toPlainText().strip()

    if country == "" or info == "":
        QMessageBox.warning(window, "Ошибка", "Заполните название страны и информацию.")
        return

    data[country] = info
    save_data(data)
    update_list()

    name_input.clear()
    text_info.clear()


def edit_country():
    selected = list_countries.currentItem()

    if not selected:
        QMessageBox.warning(window, "Ошибка", "Выберите страну для изменения.")
        return

    old_country = selected.text()
    new_country = name_input.text().strip()
    new_info = text_info.toPlainText().strip()

    if new_country == "" or new_info == "":
        QMessageBox.warning(window, "Ошибка", "Заполните все поля.")
        return

    if old_country != new_country:
        del data[old_country]

    data[new_country] = new_info
    save_data(data)
    update_list()


def delete_country():
    selected = list_countries.currentItem()

    if not selected:
        QMessageBox.warning(window, "Ошибка", "Выберите страну для удаления.")
        return

    country = selected.text()
    del data[country]

    save_data(data)
    update_list()

    name_input.clear()
    text_info.clear()


list_countries.itemClicked.connect(show_country_info)
add_button.clicked.connect(add_country)
edit_button.clicked.connect(edit_country)
delete_button.clicked.connect(delete_country)

update_list()

window.show()
app.exec()