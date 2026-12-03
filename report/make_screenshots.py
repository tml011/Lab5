from PIL import Image, ImageDraw, ImageFont
import os
import textwrap

BASE = r"C:\Users\tml\Documents\OOP\lab5"
OUT_DIR = os.path.join(BASE, "report", "screenshots")
os.makedirs(OUT_DIR, exist_ok=True)

FONT_PATH = r"C:\Windows\Fonts\consola.ttf"
FONT_BOLD_PATH = r"C:\Windows\Fonts\consolab.ttf"
FONT_SIZE = 24
LINE_HEIGHT = 31
PADDING = 22
BG = "#0c0c0c"
BORDER = "#3a3a3a"
TITLE_COLOR = "#ffffff"
SUBTITLE_COLOR = "#c8c8c8"
TEXT_COLOR = "#c8c8c8"

font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
font_bold = ImageFont.truetype(FONT_BOLD_PATH, FONT_SIZE)

CONTEXT = {
    "01_1_nonvirtual": (
        "1.1, пункт 1. Невиртуальный show() (task1_virtual)",
        "Смотрим: base.show() и p->show() дают Base::show(), desc.show() даёт Desc::show()",
    ),
    "01_2_virtual": (
        "1.1, пункт 2. Виртуальный showVirtual() (task1_virtual)",
        "Смотрим: p->showVirtual() вызывает Desc::showVirtual(), хотя p имеет тип Base*",
    ),
    "01_3_destructor": (
        "1.1, пункт 3. Виртуальный деструктор (task1_virtual)",
        "Смотрим: delete через Base* вызывает ~Desc(), затем ~Base()",
    ),
    "01_4_nonvirtual_same": (
        "1.1, пункт 4. Невиртуальный метод с тем же именем (task1_virtual)",
        "Смотрим: Desc::show() скрывает Base::show(), но не переопределяет его",
    ),
    "01_5_virtual_same": (
        "1.1, пункт 5. Виртуальный метод с тем же именем (task1_virtual)",
        "Смотрим: p->showVirtual() вызывает Desc::showVirtual()",
    ),
    "01_6_method1_nonvirtual": (
        "1.1, пункт 6. method1() и невиртуальный method2() (task1_virtual)",
        "Смотрим: method1() из Base вызывает невиртуальный Base::method2()",
    ),
    "01_7_method1_virtual": (
        "1.1, пункт 7. method1Virtual() и виртуальный method2Virtual() (task1_virtual)",
        "Смотрим: method1Virtual() вызывает виртуальный Desc::method2Virtual()",
    ),
    "01_8_ctor_dtor": (
        "1.1, пункт 8. Виртуальный конструктор и деструктор (task1_virtual)",
        "Смотрим: конструктор не виртуальный, createDesc() создаёт Desc, деструктор виртуальный",
    ),

    "02_1_classname": (
        "1.2, пункт 1. classname() и isA() (task2_types)",
        "Смотрим: classname() даёт точный тип, isA() учитывает наследование",
    ),
    "02_2_classname_problem": (
        "1.2, пункт 2. Проблема проверки только через classname() (task2_types)",
        "Смотрим: classname() == \"Desc\" не распознаёт Desc2, хотя isA(\"Desc\") = да",
    ),
    "02_3_bad_cast": (
        "1.2, пункт 3. Опасное приведение (task2_types)",
        "Смотрим: Base* приведён к Desc* через (Desc*), но объект остался Base",
    ),
    "02_4_isA_cast": (
        "1.2, пункт 4. Проверка isA() и приведение (task2_types)",
        "Смотрим: после isA(\"Desc\") приведение выполняется только для Desc и Desc2",
    ),
    "02_5_dynamic_cast": (
        "1.2, пункт 5. Безопасное приведение dynamic_cast (task2_types)",
        "Смотрим: dynamic_cast<Desc*> даёт nullptr для Base и указатель для Desc/Desc2",
    ),
    "02_6_child_method": (
        "1.2, пункт 6. Метод потомка через Base* (task2_types)",
        "Смотрим: dynamic_cast<Desc2*> находит только Desc2 и вызывает desc2Only()",
    ),

    "03_1_ctors_create": (
        "1.3. Создание объектов Base и Desc (task3_arguments)",
        "Смотрим: сначала вызывается Base(), затем Desc()",
    ),
    "03_1_ctors_destroy": (
        "1.3. Удаление локальных объектов (task3_arguments)",
        "Смотрим: локальные объекты удаляются в обратном порядке",
    ),
    "03_2_func1_value": (
        "1.3, func1(): передача по значению (task3_arguments)",
        "Смотрим: создаётся копия Base(Base&), dynamic_cast<Desc*>(&obj) возвращает nullptr",
    ),
    "03_3_func2_pointer": (
        "1.3, func2(): передача по указателю (task3_arguments)",
        "Смотрим: копии нет, dynamic_cast<Desc*>(obj) успешен для Desc",
    ),
    "03_3_func3_reference": (
        "1.3, func3(): передача по ссылке (task3_arguments)",
        "Смотрим: копии нет, dynamic_cast<Desc*>(&obj) успешен для Desc",
    ),

    "04_1_func1": (
        "1.4, func1(): возврат по значению (task4_return)",
        "Смотрим: static Base obj, затем конструктор копирования Base(Base&)",
    ),
    "04_2_func2": (
        "1.4, func2(): возврат по указателю (task4_return)",
        "Смотрим: static Base obj, копии нет, delete не нужен",
    ),
    "04_3_func3": (
        "1.4, func3(): возврат по ссылке (task4_return)",
        "Смотрим: static Base obj, копии нет, delete не нужен",
    ),
    "04_4_func4": (
        "1.4, func4(): new и возврат по значению (task4_return)",
        "Смотрим: new Base, возврат копии, исходный объект не удалён (утечка)",
    ),
    "04_5_func5": (
        "1.4, func5(): new и возврат по указателю (task4_return)",
        "Смотрим: new Base, delete pointer5 вызывает ~Base()",
    ),
    "04_6_func6": (
        "1.4, func6(): new и возврат по ссылке (task4_return)",
        "Смотрим: new Base, delete &reference6 вызывает ~Base()",
    ),
    "04_7_end": (
        "1.4. Завершение main (task4_return)",
        "Смотрим: value4 и value1 удаляются в конце main, static-объекты — после main",
    ),

    "05_1_unique": (
        "1.5, unique_ptr (task5_smart)",
        "Смотрим: move(first) в second, first становится nullptr, second владеет объектом",
    ),
    "05_2_make_unique": (
        "1.5, make_unique (task5_smart)",
        "Смотрим: передачу unique_ptr в takeUnique и возврат из makeUniqueDesc",
    ),
    "05_3_shared": (
        "1.5, shared_ptr (task5_smart)",
        "Смотрим: use_count 1 -> 2 -> 3 -> 2 -> 1, после reset объект удаляется",
    ),
    "05_4_make_shared": (
        "1.5, make_shared (task5_smart)",
        "Смотрим: возврат shared_ptr из функции, use_count = 1",
    ),
    "05_5_lifetime": (
        "1.5. Время жизни локального объекта и unique_ptr (task5_smart)",
        "Смотрим: local и объект под unique_ptr удаляются в конце блока",
    ),
}

SHOTS = [
    ("01_1_nonvirtual", "lab5_virtual", 1, 9),
    ("01_2_virtual", "lab5_virtual", 10, 14),
    ("01_3_destructor", "lab5_virtual", 29, 37),
    ("01_4_nonvirtual_same", "lab5_virtual", 5, 9),
    ("01_5_virtual_same", "lab5_virtual", 11, 14),
    ("01_6_method1_nonvirtual", "lab5_virtual", 15, 22),
    ("01_7_method1_virtual", "lab5_virtual", 23, 28),
    ("01_8_ctor_dtor", "lab5_virtual", 29, 45),

    ("02_1_classname", "lab5_types", 1, 11),
    ("02_2_classname_problem", "lab5_types", 12, 21),
    ("02_3_bad_cast", "lab5_types", 22, 28),
    ("02_4_isA_cast", "lab5_types", 29, 35),
    ("02_5_dynamic_cast", "lab5_types", 36, 45),
    ("02_6_child_method", "lab5_types", 46, 54),

    ("03_1_ctors_create", "lab5_arguments", 1, 4),
    ("03_1_ctors_destroy", "lab5_arguments", 44, 47),
    ("03_2_func1_value", "lab5_arguments", 6, 18),
    ("03_3_func2_pointer", "lab5_arguments", 20, 31),
    ("03_3_func3_reference", "lab5_arguments", 33, 42),

    ("04_1_func1", "lab5_return", 1, 7),
    ("04_2_func2", "lab5_return", 9, 13),
    ("04_3_func3", "lab5_return", 15, 19),
    ("04_4_func4", "lab5_return", 21, 26),
    ("04_5_func5", "lab5_return", 28, 33),
    ("04_6_func6", "lab5_return", 35, 40),
    ("04_7_end", "lab5_return", 42, 47),

    ("05_1_unique", "lab5_smart", 1, 11),
    ("05_2_make_unique", "lab5_smart", 12, 30),
    ("05_3_shared", "lab5_smart", 31, 47),
    ("05_4_make_shared", "lab5_smart", 48, 56),
    ("05_5_lifetime", "lab5_smart", 57, 66),
]


def read_lines(name):
    path = os.path.join(BASE, "report", "outputs", name + ".txt")
    with open(path, encoding="utf-8") as f:
        return f.read().splitlines()


def trim(lines):
    while lines and not lines[0].strip():
        lines = lines[1:]
    while lines and not lines[-1].strip():
        lines = lines[:-1]
    return lines


def render(name, exe, first, last):
    lines = read_lines(exe)
    selected = trim(lines[first - 1:last])
    title, subtitle = CONTEXT[name]

    header = textwrap.wrap(title, width=88) + textwrap.wrap(subtitle, width=88)
    header.append("")
    all_lines = header + selected

    max_len = max(len(line) for line in all_lines)
    char_w = font.getlength("M")
    width = int(char_w * max_len) + PADDING * 2
    height = PADDING * 2 + len(all_lines) * LINE_HEIGHT

    image = Image.new("RGB", (width, height), BG)
    draw = ImageDraw.Draw(image)

    y = PADDING
    title_lines = len(textwrap.wrap(title, width=88))
    for i, line in enumerate(all_lines):
        if i < title_lines:
            draw.text((PADDING, y), line, font=font_bold, fill=TITLE_COLOR)
        elif i < len(header) - 1:
            draw.text((PADDING, y), line, font=font, fill=SUBTITLE_COLOR)
        else:
            draw.text((PADDING, y), line, font=font, fill=TEXT_COLOR)
        y += LINE_HEIGHT

    draw.rectangle([0, 0, width - 1, height - 1], outline=BORDER, width=2)
    out_path = os.path.join(OUT_DIR, name + ".png")
    image.save(out_path, dpi=(192, 192))
    return out_path


if __name__ == "__main__":
    for name, exe, first, last in SHOTS:
        print(render(name, exe, first, last))
