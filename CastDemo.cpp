#include "Base.h"
#include "Desc.h"

void runVirtualConstructorDemo() {

    std::cout << "\n\nВиртуальный конструктор (clone) и полиморфизм\n";

    std::cout << "Создание объекта Base* b = new Desc()\n";
    Base* b = new Desc();

    std::cout << "Вызов clone() через базовый указатель (виртуальный метод)\n";
    Base* bClone = b->clone();

    std::cout << "\nПроверка типов через className()\n";
    std::cout << "Original className = " << b->className() << "\n";
    std::cout << "Clone className = " << bClone->className() << "\n";

    std::cout << "\nАдрес original: " << b << "\n";
    std::cout << "Адрес clone: " << bClone << "\n";

    std::cout << "Удаление объектов (проверка виртуального деструктора)\n";
    delete b;
    delete bClone;
}

void runVirtualDemo() {

    std::cout << "\nВиртуальные и невиртуальные методы\n";

    Base b;
    Desc d;

    Base* pb = &b;
    Base* pd = &d;

    std::cout << "\nВызов НЕ виртуального метода method1NonVirtual()\n";

    std::cout << "Вызывается через Base*\n";
    pb->method1NonVirtual();

    std::cout << "\nВызывается через Base*, указывающий на Desc\n";
    pd->method1NonVirtual();

    std::cout << "\nМетод не виртуальный, поэтому вызывается Base::method2NonVirtual даже для Desc\n";

    std::cout << "\nВызов виртуального метода method1Virtual()\n";

    std::cout << "Вызывается через Base*\n";
    pb->method1Virtual();

    std::cout << "\nВызывается через Base*, указывающий на Desc\n";
    pd->method1Virtual();

    std::cout << "\nВиртуальный вызов приводит к выполнению Desc::method1Virtual\n";
}

void runCastDemo() {
    runVirtualConstructorDemo();
    runVirtualDemo();

    std::cout << "\nСоздание объекта Base* указывающего на Desc\n";
    Base* b = new Desc();

    std::cout << "Вызов className (виртуальный метод)\n";
    std::cout << "className = " << b->className() << "\n";

    std::cout << "Проверка принадлежности через isA\n";
    if (b->isA("Desc")) {
        std::cout << "Объект действительно Desc\n\n";
    }

    std::cout << "\nБезопасное приведение dynamic_cast\n";
    Desc* d1 = dynamic_cast<Desc*>(b);
    std::cout << "\nРезультат dynamic_cast d1 = " << d1 << "\n\n";
    std::cout << "\nУдаление объекта\n";
    delete b;

    std::cout << "\n\nБезопасное ручное приведение типов через isA\n";
    Base* basePtr = new Desc();

    std::cout << "Объект className() = " << basePtr->className() << "\n";

    std::cout << "\nПроверка типа через isA(\"Desc\")\n";

    if (basePtr->isA("Desc")) {
        std::cout << "isA() вернул true -> безопасно приводим Base* к Desc*\n";
        Desc* d = (Desc*)basePtr;

        std::cout << "\nВызов метода Desc через приведённый указатель\n";
        d->method1Virtual();
    }
    else {
        std::cout << "isA() вернул false -> это не Desc, приведение запрещено\n";
    }

    std::cout << "\nУдаление объекта\n";
    delete basePtr;

    std::cout << "\nОпасное приведение\n";
    Base* b2 = new Base();
    std::cout << "\nПриведение d2 к (Desc*)\n";
    Desc* d2 = (Desc*)b2;

    std::cout << "d2 = " << d2 << "\n";

    std::cout << "\nВызов метода через неправильный каст\n";
    d2->method2Virtual();

    delete b2;
}