#include "Base.h"
#include "Desc.h"

void func1(Base obj) {
    std::cout << "func1(Base obj) — копирование объекта\n";
    std::cout << "obj address = " << &obj << "\n";

    obj.method1Virtual();

    std::cout << "func1 завершена\n\n";
}

void func2(Base* obj) {
    std::cout << "func2(Base*) — передача указателя\n";
    std::cout << "obj = " << obj << "\n";

    obj->method1Virtual();

    std::cout << "func2 завершена\n\n";
}

void func3(Base& obj) {
    std::cout << "func3(Base&) — передача ссылки\n";
    std::cout << "obj = " << &obj << "\n";

    obj.method1Virtual();

    std::cout << "func3 завершена\n\n";
}

void runPassDemo() {
    std::cout << "Создание объекта Base\n";
    Base b;
    std::cout << "Создание объекта Desc\n";
    Desc d;

    std::cout << "\nПередача Base\n";
    func1(b);
    func2(&b);
    func3(b);

    std::cout << "\nПередача Desc через Base интерфейс\n\n";
    func1(d);
    func2(&d);
    func3(d);
}