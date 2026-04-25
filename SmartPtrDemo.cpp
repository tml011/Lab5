#include "Base.h"
#include "Desc.h"
#include <memory>

void runSmartPtrWithCloneDemo() {

    std::cout << "\nsmart pointer + clone (виртуальное копирование)\n";

    std::cout << "Создание unique_ptr<Base> p1 = Desc\n";
    std::unique_ptr<Base> p1 = std::make_unique<Desc>();

    std::cout << "Вызов p1->clone() (виртуальный метод)\n";
    std::unique_ptr<Base> p2(p1->clone());

    std::cout << "\nСравнение объектов после clone\n";
    std::cout << "p1 className = " << p1->className() << "\n";
    std::cout << "p2 className = " << p2->className() << "\n";

    std::cout << "Адрес p1 = " << p1.get() << "\n";
    std::cout << "Адрес p2 = " << p2.get() << "\n";

    std::cout << "\nУдаление произойдёт автоматически при выходе из области видимости\n";
}

void runSmartPtrDemo() {

    std::cout << "\nunique_ptr: создание объекта Desc через Base\n";
    {
        std::unique_ptr<Base> p = std::make_unique<Desc>();

        std::cout << "Вызов виртуального метода method1Virtual\n";
        p->method1Virtual();

        std::cout << "Выход из блока unique_ptr (объект будет удалён автоматически)\n\n";
    }

    std::cout << "\n\nshared_ptr: демонстрация счётчика ссылок\n";
    {
        std::shared_ptr<Base> p1 = std::make_shared<Desc>();
        std::cout << "\nuse_count после создания: " << p1.use_count() << "\n";

        {
            std::shared_ptr<Base> p2 = p1;
            std::cout << "\nuse_count после копирования: " << p1.use_count() << "\n";
        }

        std::cout << "\nuse_count после выхода из блока: " << p1.use_count() << "\n";
    }

    std::cout << "\nДемонстрация clone() для unique_ptr\n";
    runSmartPtrWithCloneDemo();
}