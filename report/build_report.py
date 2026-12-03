# -*- coding: utf-8 -*-
import os

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL, WD_ROW_HEIGHT_RULE, WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

BASE = r"C:\Users\tml\Documents\OOP\lab5"
REPORT_DIR = os.path.join(BASE, "report")
SHOTS_DIR = os.path.join(REPORT_DIR, "screenshots")
OUT_DOCX = os.path.join(BASE, "ООП_№5.docx")

FIGURES = [
    ("nonvirtual", "01_1_nonvirtual.png", "Вызов невиртуального метода show()"),
    ("virtual", "01_2_virtual.png", "Вызов виртуального метода showVirtual()"),
    ("destructor", "01_3_destructor.png", "Виртуальный и невиртуальный деструктор"),
    ("nonvirtual_same", "01_4_nonvirtual_same.png", "Сокрытие невиртуального метода show()"),
    ("virtual_same", "01_5_virtual_same.png", "Переопределение виртуального метода showVirtual()"),
    ("method1_nonvirtual", "01_6_method1_nonvirtual.png", "Вызов невиртуального method2() из method1()"),
    ("method1_virtual", "01_7_method1_virtual.png", "Вызов виртуального method2Virtual() из method1Virtual()"),
    ("ctor_dtor", "01_8_ctor_dtor.png", "Виртуальный конструктор и виртуальный деструктор"),

    ("classname", "02_1_classname.png", "classname() и isA() для Base, Desc и Desc2"),
    ("classname_problem", "02_2_classname_problem.png", "Проверка только через classname()"),
    ("bad_cast", "02_3_bad_cast.png", "Опасное приведение Base* к Desc*"),
    ("isA_cast", "02_4_isA_cast.png", "Проверка isA() и последующее приведение"),
    ("dynamic_cast", "02_5_dynamic_cast.png", "Безопасное приведение dynamic_cast"),
    ("child_method", "02_6_child_method.png", "Вызов метода Desc2 через Base*"),

    ("ctors_create", "03_1_ctors_create.png", "Создание объектов Base и Desc"),
    ("ctors_destroy", "03_1_ctors_destroy.png", "Удаление локальных объектов"),
    ("func1_value", "03_2_func1_value.png", "func1(): передача по значению и срезка"),
    ("func2_pointer", "03_3_func2_pointer.png", "func2(): передача по указателю"),
    ("func3_reference", "03_3_func3_reference.png", "func3(): передача по ссылке"),

    ("return_func1", "04_1_func1.png", "func1(): static-объект и возврат по значению"),
    ("return_func2", "04_2_func2.png", "func2(): static-объект и возврат по указателю"),
    ("return_func3", "04_3_func3.png", "func3(): static-объект и возврат по ссылке"),
    ("return_func4", "04_4_func4.png", "func4(): new и возврат по значению, утечка"),
    ("return_func5", "04_5_func5.png", "func5(): new и возврат по указателю"),
    ("return_func6", "04_6_func6.png", "func6(): new и возврат по ссылке"),
    ("return_end", "04_7_end.png", "Завершение main: удаление локальных и static-объектов"),

    ("unique", "05_1_unique.png", "unique_ptr: перемещение владения"),
    ("make_unique", "05_2_make_unique.png", "make_unique: передача и возврат из функции"),
    ("shared", "05_3_shared.png", "shared_ptr: несколько владельцев и use_count()"),
    ("make_shared", "05_4_make_shared.png", "make_shared: возврат из функции"),
    ("lifetime", "05_5_lifetime.png", "Время жизни локального объекта и unique_ptr"),
    ("github", "32_github.png", "История коммитов GitHub"),
]

FIG_NO = {key: i + 1 for i, (key, _file, _caption) in enumerate(FIGURES)}
FIG_CAPTION = {key: caption for key, _file, caption in FIGURES}
FIG_FILE = {key: file for key, file, _caption in FIGURES}
ADDED = set()

doc = Document()

section = doc.sections[0]
section.page_width = Cm(21.0)
section.page_height = Cm(29.7)
section.left_margin = Cm(3.0)
section.right_margin = Cm(1.5)
section.top_margin = Cm(2.0)
section.bottom_margin = Cm(2.0)

normal = doc.styles["Normal"]
normal.font.name = "Times New Roman"
normal.font.size = Pt(14)
normal.paragraph_format.line_spacing = 1.5
normal.paragraph_format.space_before = Pt(0)
normal.paragraph_format.space_after = Pt(0)
normal.paragraph_format.first_line_indent = Cm(1.25)

try:
    rpr = normal.element.get_or_add_rPr()
    rfonts = rpr.get_or_add_rFonts()
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(attr), "Times New Roman")
except Exception:
    pass


def set_font(run, name="Times New Roman", size=14, bold=False, italic=False):
    run.font.name = name
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    try:
        rpr = run._element.get_or_add_rPr()
        rfonts = rpr.get_or_add_rFonts()
        for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
            rfonts.set(qn(attr), name)
    except Exception:
        pass


def para(
    text="",
    bold=False,
    italic=False,
    size=14,
    align=WD_ALIGN_PARAGRAPH.JUSTIFY,
    first=1.25,
    line=1.5,
    before=0,
    after=0,
    keep_next=False,
    page_break_before=False,
):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.first_line_indent = Cm(first)
    pf.line_spacing = line
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.keep_with_next = keep_next
    pf.page_break_before = page_break_before
    if text:
        r = p.add_run(text)
        set_font(r, size=size, bold=bold, italic=italic)
    return p


def title_line(text, bold=False, align=WD_ALIGN_PARAGRAPH.CENTER):
    return para(
        text,
        bold=bold,
        size=14,
        align=align,
        first=0,
        line=1.0,
        before=0,
        after=0,
    )


def heading(text, before=14, after=6):
    return para(
        text,
        bold=True,
        size=14,
        align=WD_ALIGN_PARAGRAPH.LEFT,
        first=1.25,
        line=1.5,
        before=before,
        after=after,
        keep_next=True,
    )


def item_title(text):
    return para(
        text,
        bold=True,
        size=14,
        align=WD_ALIGN_PARAGRAPH.LEFT,
        first=1.25,
        line=1.5,
        before=8,
        after=0,
        keep_next=True,
    )


def body(text, keep_next=False):
    return para(
        text,
        bold=False,
        size=14,
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        first=1.25,
        line=1.5,
        before=0,
        after=0,
        keep_next=keep_next,
    )


def add_figure(key):
    if key in ADDED:
        raise ValueError("Повторная вставка рисунка: " + key)
    ADDED.add(key)
    path = os.path.join(SHOTS_DIR, FIG_FILE[key])
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.first_line_indent = Cm(0)
    pf.line_spacing = 1.0
    pf.space_before = Pt(6)
    pf.space_after = Pt(0)
    pf.keep_with_next = True
    r = p.add_run()
    r.add_picture(path, width=Cm(16.0))

    cap = para(
        "Рис. %d - %s" % (FIG_NO[key], FIG_CAPTION[key]),
        italic=True,
        size=12,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        first=0,
        line=1.0,
        before=0,
        after=6,
    )
    return cap


def fig_ref(key):
    return "рис. %d" % FIG_NO[key]


def add_github_placeholder():
    table = doc.add_table(rows=1, cols=1)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    table.columns[0].width = Cm(16.0)
    row = table.rows[0]
    row.height = Cm(5.5)
    row.height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
    cell = table.cell(0, 0)
    cell.width = Cm(16.0)
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER

    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run("Место для скриншота истории коммитов GitHub")
    set_font(r, size=12, italic=True)

    para(
        "Рис. 32 - История коммитов",
        italic=True,
        size=12,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        first=0,
        line=1.0,
        before=0,
        after=6,
    )


# ---------------------------------------------------------------------------
# Титульный лист
# ---------------------------------------------------------------------------
title_line("ФЕДЕРАЛЬНОЕ ГОСУДАРСТВЕННОЕ БЮДЖЕТНОЕ")
title_line("ОБРАЗОВАТЕЛЬНОЕ УЧРЕЖДЕНИЕ ВЫСШЕГО ОБРАЗОВАНИЯ")
title_line("УФИМСКИЙ УНИВЕРСИТЕТ НАУКИ И ТЕХНОЛОГИЙ")
title_line("")
title_line("Кафедра ВМиК", align=WD_ALIGN_PARAGRAPH.RIGHT)
for _ in range(8):
    title_line("")

title_line("ОТЧЕТ ПО ЛАБОРАТОРНОЙ РАБОТЕ №5", bold=True)
title_line("по предмету «Объектно-ориентированное программирование»")
title_line("тема: Жизненный цикл объектов C++ и виртуальность", bold=True)

for _ in range(9):
    title_line("")

title_line("Выполнил: студент группы ПРО-303Б", align=WD_ALIGN_PARAGRAPH.RIGHT)
title_line("Шарипов Т.У.", align=WD_ALIGN_PARAGRAPH.RIGHT)
title_line("")
title_line("Проверил:", align=WD_ALIGN_PARAGRAPH.RIGHT)
title_line("доцент каф. ВМиК", align=WD_ALIGN_PARAGRAPH.RIGHT)
title_line("Котельников В.А.", align=WD_ALIGN_PARAGRAPH.RIGHT)
title_line("")
title_line("Уфа 2026 г.", bold=True)

doc.add_page_break()

# ---------------------------------------------------------------------------
# Цель и задание
# ---------------------------------------------------------------------------
heading("Цель лабораторной работы", before=0)
body(
    "Изучить жизненный цикл объектов C++ и механизм виртуальных методов. "
    "В работе необходимо показать, как работают виртуальные и невиртуальные методы, "
    "зачем нужен виртуальный деструктор, как проверять и безопасно приводить типы, "
    "что происходит при передаче и возврате объектов, а также как умные указатели "
    "влияют на время жизни объекта."
)

heading("Задание")
body("Тип приложения: консольное. Язык: C++.")
body("1.1. Перекрываемые и виртуальные методы")
body("Показать на примерах:")
body("- когда вызывается перекрываемый метод, а когда наследуемый;")
body("- как работают виртуальные методы;")
body("- зачем нужен виртуальный деструктор и как он работает;")
body("- что происходит, если в базовом классе объявить метод невиртуальным, а в потомке — метод с таким же именем;")
body("- то же самое, если базовый метод виртуальный;")
body("- что происходит, когда метод method1() базового класса вызывает невиртуальный method2(), а у потомка method2() переопределён;")
body("- то же самое, когда method2() виртуальный;")
body("- можно ли объявить виртуальный конструктор и что происходит с виртуальным деструктором.")

body("1.2. Проверка типа и приведение типов")
body("Реализовать в базовом классе:")
body("virtual string classname() const;")
body("virtual bool isA(const string& classname) const;")
body("Перекрыть оба метода в потомках и показать:")
body("- чем classname() отличается от isA();")
body("- какие проблемы возникают при использовании только classname();")
body("- опасное приведение типов;")
body("- предварительную проверку типа через isA();")
body("- безопасное приведение через dynamic_cast;")
body("- зачем может понадобиться вызвать метод потомка для объекта, который лежит в переменной базового класса.")

body("1.3. Передача объектов в функции")
body(
    "Написать три отдельные функции: func1(Base obj), func2(Base* obj), "
    "func3(Base& obj). Создать класс Base и его потомок Desc. В каждом классе "
    "реализовать три конструктора и деструктор: Base(), Base(Base* obj), "
    "Base(Base& obj), ~Base(); Desc(), Desc(Desc* obj), Desc(Desc& obj), ~Desc(). "
    "Во всех конструкторах, деструкторах и функциях должен быть отладочный вывод."
)
body("Объяснить:")
body("- когда и почему вызывается какой конструктор или деструктор;")
body("- можно ли внутри функции привести Base к Desc;")
body("- достоинства и недостатки каждого варианта передачи.")

body("1.4. Возврат объектов из функции")
body(
    "Написать шесть отдельных функций: Base func1(); Base* func2(); Base& func3(); "
    "Base func4(); Base* func5(); Base& func6(). В func1, func2, func3 создавать "
    "и возвращать статический локальный объект. В func4, func5, func6 создавать "
    "объект динамически через new."
)
body(
    "Результат каждой функции помещать в локальную переменную и объяснять "
    "отладочный вывод: последовательность создания и удаления объектов, "
    "достоинства и недостатки вариантов, ошибки работы с памятью."
)

body("1.5. Умные указатели")
body(
    "Показать работу unique_ptr, shared_ptr, make_unique и make_shared. "
    "Создавать объекты под управлением умных указателей, помещать их в переменные, "
    "передавать в функции, возвращать из функций и показывать, как это влияет на "
    "время жизни объекта."
)

doc.add_page_break()

# ---------------------------------------------------------------------------
# Ход выполнения
# ---------------------------------------------------------------------------
heading("Ход выполнения лабораторной работы", before=0)
body(
    "Работа выполнена на C++17 в виде пяти отдельных консольных программ. "
    "Каждая программа находится в своём файле main.cpp и содержит собственные "
    "классы Base и Desc, поэтому любой файл можно собрать и проверить отдельно. "
    "Общих файлов с классами нет. Для вывода используется cout и endl, стандартные "
    "имена подключаются через using namespace std."
)
body(
    "На каждом рисунке сверху указан номер пункта ТЗ и строка «Смотрим», "
    "в которой объясняется, что именно нужно увидеть в выводе программы. "
    "Ниже показан только вывод, без пути к файлу и команды запуска."
)

heading("1.1. Перекрываемые и виртуальные методы")
body(
    "В программе task1_virtual объявлены классы Base и Desc. В Base есть "
    "невиртуальный метод show(), виртуальный showVirtual(), а также методы "
    "method1() и method1Virtual(), которые вызывают method2() и method2Virtual()."
)

item_title("1) Когда вызывается перекрываемый метод, а когда наследуемый")
body(
    "Метод show() в базовом классе невиртуальный. При вызове base.show() работает "
    "Base::show(), при вызове desc.show() — Desc::show(). Если обратиться к объекту "
    "Desc через указатель Base* p, то p->show() всё равно вызывает Base::show(), "
    "потому что выбор метода происходит по типу указателя. Метод базового класса "
    "можно вызвать явно: desc.Base::show().",
    keep_next=True,
)
add_figure("nonvirtual")

item_title("2) Как работают виртуальные методы")
body(
    "Метод showVirtual() объявлен в Base как virtual. При вызове через указатель "
    "Base* p = &desc компилятор выбирает метод по фактическому типу объекта, "
    "поэтому p->showVirtual() вызывает Desc::showVirtual(). В этом и состоит "
    "динамический полиморфизм.",
    keep_next=True,
)
add_figure("virtual")

item_title("3) Зачем нужен виртуальный деструктор")
body(
    "При удалении объекта Desc через указатель Base* без виртуального деструктора "
    "вызывается только ~Base(). В программе для сравнения есть классы NoVirtualBase "
    "и NoVirtualDesc. При виртуальном деструкторе сначала вызывается ~Desc(), "
    "а затем ~Base(), поэтому ресурсы потомка освобождаются правильно.",
    keep_next=True,
)
add_figure("destructor")

item_title("4) Невиртуальный метод базового класса и одноимённый метод потомка")
body(
    "Desc::show() скрывает Base::show(), но не переопределяет его. Поэтому вызов "
    "через объект Desc выбирает Desc::show(), а вызов через Base* — Base::show(). "
    "Это показывает, что для невиртуальных методов важен статический тип выражения.",
    keep_next=True,
)
add_figure("nonvirtual_same")

item_title("5) Виртуальный метод базового класса и одноимённый метод потомка")
body(
    "Если метод базового класса объявлен виртуальным, то одноимённый метод потомка "
    "его переопределяет. В этом случае вызов через Base* p вызывает реализацию Desc, "
    "а не Base.",
    keep_next=True,
)
add_figure("virtual_same")

item_title("6) method1() вызывает невиртуальный method2()")
body(
    "Метод method1() определён в Base и вызывает method2(). Так как method2() "
    "невиртуальный, вызов привязывается к Base::method2() на этапе компиляции. "
    "Поэтому и desc.method1(), и p->method1() выводят Base::method2().",
    keep_next=True,
)
add_figure("method1_nonvirtual")

item_title("7) method1Virtual() вызывает виртуальный method2Virtual()")
body(
    "Метод method1Virtual() также определён в Base, но вызывает виртуальный "
    "method2Virtual(). Теперь выбор метода зависит от фактического типа объекта, "
    "поэтому для Desc вызывается Desc::method2Virtual(), в том числе через Base*.",
    keep_next=True,
)
add_figure("method1_virtual")

item_title("8) Виртуальный конструктор и виртуальный деструктор")
body(
    "Конструктор не может быть виртуальным: во время вызова конструктора объект ещё "
    "не создан, и таблица виртуальных функций для него ещё не сформирована. Вместо "
    "виртуального конструктора в программе используется функция createDesc(). "
    "Виртуальный деструктор, наоборот, необходим при удалении объекта потомка через "
    "указатель на базовый класс.",
    keep_next=True,
)
add_figure("ctor_dtor")

heading("1.2. Проверка типа и приведение типов")
body(
    "В программе task2_types классы Base, Desc и Desc2 содержат виртуальные методы "
    "classname() и isA(). Метод classname() возвращает точное имя класса, а isA() "
    "проверяет, принадлежит ли объект указанному классу или его потомку."
)

item_title("1) Чем classname() отличается от isA()")
body(
    "Для объекта Base classname() возвращает Base, для Desc — Desc, для Desc2 — Desc2. "
    "Метод isA(\"Base\") возвращает истину для всех трёх объектов, isA(\"Desc\") — "
    "для Desc и Desc2, а isA(\"Desc2\") — только для Desc2. Таким образом, classname() "
    "даёт точный тип, а isA() учитывает наследование.",
    keep_next=True,
)
add_figure("classname")

item_title("2) Проблема проверки только через classname()")
body(
    "Если проверять объект через classname() == \"Desc\", то объект Desc2 не будет "
    "распознан, хотя он является потомком Desc. В программе это видно: для Desc2 "
    "isA(\"Desc\") равно «да», а сравнение classname() с Desc — «нет». Поэтому "
    "проверять тип только по точному имени класса опасно.",
    keep_next=True,
)
add_figure("classname_problem")

item_title("3) Опасное приведение типов")
body(
    "В программе создаётся объект Base, после чего выполняется приведение "
    "Base* к Desc* через (Desc*). Компилятор такое приведение разрешает, но объект "
    "по-прежнему остаётся Base. Вызывать методы Desc через полученный указатель "
    "нельзя: поведение программы в этом случае не определено.",
    keep_next=True,
)
add_figure("bad_cast")

item_title("4) Предварительная проверка через isA()")
body(
    "Если перед приведением проверить isA(\"Desc\"), то приведение выполняется только "
    "для объектов Desc и Desc2. Для объекта Base приведение пропускается. Это делает "
    "приведение безопасным, хотя и требует явной проверки.",
    keep_next=True,
)
add_figure("isA_cast")

item_title("5) Безопасное приведение через dynamic_cast")
body(
    "Оператор dynamic_cast<Desc*>() возвращает nullptr, если объект не является Desc. "
    "Для объектов Desc и Desc2 он возвращает корректный указатель. После проверки "
    "на nullptr можно безопасно вызывать методы Desc.",
    keep_next=True,
)
add_figure("dynamic_cast")

item_title("6) Вызов метода потомка через указатель на базовый класс")
body(
    "Если объекты разных классов хранятся в массиве Base*, для вызова метода, "
    "которого нет в Base, нужно сначала проверить фактический тип. В программе "
    "dynamic_cast<Desc2*>() позволяет найти объект Desc2 и вызвать desc2Only(). "
    "Для остальных объектов возвращается nullptr, и метод не вызывается.",
    keep_next=True,
)
add_figure("child_method")

heading("1.3. Передача объектов в функции")
body(
    "В программе task3_arguments классы Base и Desc содержат три конструктора и "
    "деструктор. Функции func1(), func2() и func3() принимают объект по значению, "
    "по указателю и по ссылке соответственно."
)

item_title("1) Когда и почему вызывается какой конструктор или деструктор")
body(
    "При создании локальных объектов вызываются конструкторы Base() и Desc(). "
    "При передаче в func1(Base obj) создаётся копия базовой части объекта, поэтому "
    "вызывается конструктор копирования Base(Base& obj). После выхода из функции "
    "копия уничтожается. В конце main локальные объекты уничтожаются в обратном "
    "порядке: сначала Desc, затем Base.",
    keep_next=True,
)
add_figure("ctors_create")
add_figure("ctors_destroy")

item_title("2) Можно ли внутри функции привести Base к Desc")
body(
    "В func1(Base obj) объект передаётся по значению. Если снаружи был Desc, внутрь "
    "всё равно попадает только копия Base, то есть происходит срезка. Поэтому "
    "dynamic_cast<Desc*>(&obj) возвращает nullptr. В func2(Base* obj) и "
    "func3(Base& obj) копирования нет, фактический тип сохраняется, и приведение "
    "к Desc выполняется успешно.",
    keep_next=True,
)
add_figure("func1_value")

item_title("3) Достоинства и недостатки вариантов передачи")
body(
    "Передача по значению безопасна с точки зрения времени жизни, но создаёт копию "
    "и теряет тип потомка из-за срезки. Передача по указателю копии не создаёт и "
    "сохраняет динамический тип, но указатель может быть nullptr, а время жизни "
    "объекта функция не контролирует. Передача по ссылке также не копирует объект и "
    "не допускает nullptr, но ссылка не означает передачу владения.",
    keep_next=True,
)
add_figure("func2_pointer")
add_figure("func3_reference")

heading("1.4. Возврат объектов из функции")
body(
    "В программе task4_return реализованы шесть функций. Функции func1–func3 "
    "используют статические локальные объекты, а func4–func6 создают объекты "
    "динамически через new."
)

item_title("1) func1(): статический объект и возврат по значению")
body(
    "Статический объект создаётся при первом вызове функции и живёт до конца "
    "программы. При возврате по значению создаётся копия, которая затем помещается "
    "в локальную переменную value1. В выводе видны конструктор static-объекта, "
    "конструктор копирования и адрес результата.",
    keep_next=True,
)
add_figure("return_func1")

item_title("2) func2(): статический объект и возврат по указателю")
body(
    "Функция возвращает указатель на статический объект. Копия не создаётся, "
    "объект живёт до конца программы, поэтому удалять его через delete нельзя.",
    keep_next=True,
)
add_figure("return_func2")

item_title("3) func3(): статический объект и возврат по ссылке")
body(
    "Функция возвращает ссылку на статический объект. Копирования нет, ссылка "
    "остаётся действительной до конца программы.",
    keep_next=True,
)
add_figure("return_func3")

item_title("4) func4(): new и возврат по значению")
body(
    "Функция создаёт объект через new, но возвращает его копию по значению. "
    "Указатель на исходный объект теряется, поэтому его деструктор не вызывается — "
    "в программе это намеренно показанная утечка памяти.",
    keep_next=True,
)
add_figure("return_func4")

item_title("5) func5(): new и возврат по указателю")
body(
    "Функция возвращает указатель на объект, созданный через new. Владельцем "
    "становится вызывающий код, поэтому в main для pointer5 выполняется delete, "
    "и деструктор объекта вызывается.",
    keep_next=True,
)
add_figure("return_func5")

item_title("6) func6(): new и возврат по ссылке")
body(
    "Функция возвращает ссылку на объект, созданный через new. В main объект "
    "удаляется через delete &reference6. Если этого не сделать, будет утечка; "
    "если удалить объект раньше времени, ссылка станет висячей.",
    keep_next=True,
)
add_figure("return_func6")

item_title("7) Завершение программы")
body(
    "В конце main сначала уничтожаются локальные переменные value4 и value1, затем "
    "при завершении программы — статические объекты из func3, func2 и func1. "
    "Последовательность деструкторов показывает разное время жизни локальных и "
    "статических объектов.",
    keep_next=True,
)
add_figure("return_end")

heading("1.5. Умные указатели")
body(
    "В программе task5_smart показаны unique_ptr, shared_ptr, make_unique и "
    "make_shared. Классы Base и Desc связаны наследованием, а деструктор Base "
    "виртуальный."
)

item_title("1) unique_ptr")
body(
    "unique_ptr обеспечивает единоличное владение объектом. Его нельзя копировать, "
    "но можно перемещать. После move(first) указатель first становится пустым, "
    "а second начинает владеть объектом. При выходе из блока объект автоматически "
    "удаляется.",
    keep_next=True,
)
add_figure("unique")

item_title("2) make_unique")
body(
    "Функция make_unique создаёт объект и сразу передаёт его под управление "
    "unique_ptr. В программе такой указатель передаётся в функцию takeUnique по "
    "значению с move(), а также возвращается из функции makeUniqueDesc(). После "
    "передачи владения исходный указатель становится пустым.",
    keep_next=True,
)
add_figure("make_unique")

item_title("3) shared_ptr")
body(
    "shared_ptr допускает несколько владельцев одного объекта. При копировании "
    "указателя счётчик use_count() увеличивается, при уничтожении копии — "
    "уменьшается. Объект удаляется только после исчезновения последнего владельца. "
    "В выводе счётчик меняется 1 → 2 → 3 → 2 → 1, после reset() объект удаляется.",
    keep_next=True,
)
add_figure("shared")

item_title("4) make_shared")
body(
    "make_shared создаёт объект и управляющий блок одной операцией. В программе "
    "объект, созданный через make_shared, возвращается из функции makeSharedDesc(); "
    "после возврата use_count() равен 1, а при выходе из блока объект удаляется.",
    keep_next=True,
)
add_figure("make_shared")

item_title("5) Время жизни локального объекта и unique_ptr")
body(
    "Локальный объект и объект под unique_ptr уничтожаются в конце блока, но "
    "unique_ptr хранит объект в динамической памяти и позволяет передать владение "
    "другому указателю. Для обычного локального объекта такое перемещение владения "
    "невозможно.",
    keep_next=True,
)
add_figure("lifetime")

# ---------------------------------------------------------------------------
# Выводы
# ---------------------------------------------------------------------------
doc.add_page_break()
heading("Git", before=0)
body("Проект размещён в репозитории GitHub:")
para(
    "https://github.com/tml011/Lab5",
    align=WD_ALIGN_PARAGRAPH.LEFT,
    first=1.25,
    line=1.5,
)
body(
    "История коммитов проекта приведена на рисунке 32. "
    "В репозитории находятся исходники, CMakeLists.txt, README, отчёт и скриншоты."
)
add_figure("github")

doc.add_page_break()
heading("Выводы по лабораторной работе", before=0)
body(
    "В ходе лабораторной работы были изучены жизненный цикл объектов C++ и механизм "
    "виртуальных методов. На примерах показано, что невиртуальные методы выбираются "
    "по статическому типу, а виртуальные — по фактическому типу объекта. Виртуальный "
    "деструктор необходим для корректного удаления объекта потомка через указатель "
    "на базовый класс."
)
body(
    "Рассмотрены способы проверки и приведения типов. Метод classname() возвращает "
    "точное имя класса, а isA() учитывает наследование. Опасное приведение без "
    "проверки может привести к неопределённому поведению, тогда как dynamic_cast "
    "возвращает nullptr при неверном типе и позволяет безопасно работать с объектом."
)
body(
    "Показано, что передача по значению создаёт копию и приводит к срезке, передача "
    "по указателю и ссылке сохраняет динамический тип. При возврате объектов из "
    "функции важно учитывать время жизни: статические объекты живут до конца "
    "программы, объекты из new требуют удаления, а возврат копии динамического "
    "объекта без удаления исходного приводит к утечке."
)
body(
    "Умные указатели упрощают управление временем жизни: unique_ptr обеспечивает "
    "единоличное владение и перемещение, shared_ptr — совместное владение с подсчётом "
    "ссылок, а make_unique и make_shared безопасно создают объекты под управлением "
    "этих указателей."
)

# ---------------------------------------------------------------------------
# Приложение 1
# ---------------------------------------------------------------------------
doc.add_page_break()
heading("Приложение 1. Исходные коды программы", before=0)
body(
    "Ниже приведены исходные коды пяти консольных программ. Каждый файл содержит "
    "собственные классы Base и Desc и может быть собран отдельно."
)

files = [
    ("task1_virtual/main.cpp", "task1_virtual/main.cpp"),
    ("task2_types/main.cpp", "task2_types/main.cpp"),
    ("task3_arguments/main.cpp", "task3_arguments/main.cpp"),
    ("task4_return/main.cpp", "task4_return/main.cpp"),
    ("task5_smart/main.cpp", "task5_smart/main.cpp"),
]

for idx, (label, rel) in enumerate(files):
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_before = Pt(12 if idx > 0 else 6)
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(label)
    set_font(r, size=12, bold=True)

    path = os.path.join(BASE, rel)
    with open(path, encoding="utf-8") as f:
        code = f.read().replace("\r\n", "\n")

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(code)
    set_font(r, name="Consolas", size=8)

# Check that every planned figure was inserted.
missing = set(FIG_NO) - ADDED
if missing:
    raise RuntimeError("Не вставлены рисунки: " + ", ".join(sorted(missing)))

doc.core_properties.title = "Лабораторная работа №5"
doc.core_properties.subject = "Жизненный цикл объектов C++ и виртуальность"
doc.core_properties.author = "Шарипов Т.У."

doc.save(OUT_DOCX)
print(OUT_DOCX)
