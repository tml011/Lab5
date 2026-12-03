#include <iostream>
using namespace std;

class Base {
public:
    Base() {
        cout << "Base()" << endl;
    }

    virtual ~Base() {
        cout << "~Base()" << endl;
    }

    void show() {
        cout << "Base::show()" << endl;
    }

    virtual void showVirtual() {
        cout << "Base::showVirtual()" << endl;
    }

    void method1() {
        cout << "Base::method1()" << endl;
        method2();
    }

    void method2() {
        cout << "Base::method2()" << endl;
    }

    void method1Virtual() {
        cout << "Base::method1Virtual()" << endl;
        method2Virtual();
    }

    virtual void method2Virtual() {
        cout << "Base::method2Virtual()" << endl;
    }
};

class Desc : public Base {
public:
    Desc() {
        cout << "Desc()" << endl;
    }

    ~Desc() {
        cout << "~Desc()" << endl;
    }

    void show() {
        cout << "Desc::show()" << endl;
    }

    void showVirtual() {
        cout << "Desc::showVirtual()" << endl;
    }

    void method2() {
        cout << "Desc::method2()" << endl;
    }

    void method2Virtual() {
        cout << "Desc::method2Virtual()" << endl;
    }
};

// Классы без виртуального деструктора нужны для сравнения.
class NoVirtualBase {
public:
    ~NoVirtualBase() {
        cout << "~NoVirtualBase()" << endl;
    }
};

class NoVirtualDesc : public NoVirtualBase {
public:
    ~NoVirtualDesc() {
        cout << "~NoVirtualDesc()" << endl;
    }
};

// Виртуального конструктора нет, поэтому используется обычная функция.
Base* createDesc() {
    return new Desc();
}

int main() {
    cout << "\n1. Невиртуальные методы" << endl;
    Base base;
    Desc desc;
    Base* p = &desc;

    cout << "base.show(): ";
    base.show();

    cout << "desc.show(): ";
    desc.show();

    cout << "p->show(): ";
    p->show();

    cout << "desc.Base::show(): ";
    desc.Base::show();

    cout << "\n2. Виртуальные методы" << endl;
    cout << "base.showVirtual(): ";
    base.showVirtual();

    cout << "desc.showVirtual(): ";
    desc.showVirtual();

    cout << "p->showVirtual(): ";
    p->showVirtual();

    cout << "\n3. method1() и method2()" << endl;
    cout << "desc.method1(): method1 унаследован от Base, method2 невиртуальный" << endl;
    desc.method1();

    cout << "p->method1(): method1 из Base, method2 невиртуальный" << endl;
    p->method1();

    cout << "desc.method1Virtual(): method2Virtual виртуальный" << endl;
    desc.method1Virtual();

    cout << "p->method1Virtual(): method2Virtual виртуальный" << endl;
    p->method1Virtual();

    cout << "\n4. Виртуальный деструктор" << endl;
    cout << "delete object, object = new Desc(), удаление через Base*" << endl;
    Base* object = new Desc();
    delete object;

    cout << "delete object2, object2 = new NoVirtualDesc(), удаление через NoVirtualBase*" << endl;
    NoVirtualBase* object2 = new NoVirtualDesc();
    delete object2;

    cout << "\n5. Виртуальный конструктор" << endl;
    cout << "Конструктор виртуальным быть не может." << endl;
    cout << "Используется функция createDesc()." << endl;
    Base* object3 = createDesc();
    delete object3;

    return 0;
}
