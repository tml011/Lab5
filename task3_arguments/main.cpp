#include <iostream>
using namespace std;

class Base {
public:
    Base() {
        cout << "Base(), адрес: " << this << endl;
    }

    Base(Base* obj) {
        cout << "Base(Base* obj), адрес: " << this << ", источник: " << obj << endl;
    }

    Base(Base& obj) {
        cout << "Base(Base& obj), адрес: " << this << ", источник: " << &obj << endl;
    }

    virtual ~Base() {
        cout << "~Base(), адрес: " << this << endl;
    }
};

class Desc : public Base {
public:
    Desc() {
        cout << "Desc(), адрес: " << this << endl;
    }

    Desc(Desc* obj) : Base(obj) {
        cout << "Desc(Desc* obj), адрес: " << this << ", источник: " << obj << endl;
    }

    Desc(Desc& obj) : Base(obj) {
        cout << "Desc(Desc& obj), адрес: " << this << ", источник: " << &obj << endl;
    }

    ~Desc() {
        cout << "~Desc(), адрес: " << this << endl;
    }

    void descOnly() {
        cout << "Desc::descOnly()" << endl;
    }
};

void func1(Base obj) {
    cout << "func1(Base obj): начало" << endl;
    cout << "func1: приводим Base* к Desc* через dynamic_cast" << endl;

    Desc* d = dynamic_cast<Desc*>(&obj);
    if (d != nullptr) {
        cout << "func1: dynamic_cast вернул указатель, объект имеет тип Desc" << endl;
        d->descOnly();
    } else {
        cout << "func1: dynamic_cast вернул nullptr, объект имеет тип Base" << endl;
    }

    cout << "func1(Base obj): конец" << endl;
}

void func2(Base* obj) {
    cout << "func2(Base* obj): начало" << endl;

    if (obj == nullptr) {
        cout << "func2: передан nullptr, dynamic_cast не выполняется" << endl;
        return;
    }

    cout << "func2: приводим Base* к Desc* через dynamic_cast<Desc*>(obj)" << endl;
    Desc* d = dynamic_cast<Desc*>(obj);
    if (d != nullptr) {
        cout << "func2: dynamic_cast вернул указатель, объект имеет тип Desc" << endl;
        d->descOnly();
    } else {
        cout << "func2: dynamic_cast вернул nullptr, объект имеет тип Base" << endl;
    }

    cout << "func2(Base* obj): конец" << endl;
}

void func3(Base& obj) {
    cout << "func3(Base& obj): начало" << endl;
    cout << "func3: приводим Base* (&obj) к Desc* через dynamic_cast<Desc*>(&obj)" << endl;

    Desc* d = dynamic_cast<Desc*>(&obj);
    if (d != nullptr) {
        cout << "func3: dynamic_cast вернул указатель, объект имеет тип Desc" << endl;
        d->descOnly();
    } else {
        cout << "func3: dynamic_cast вернул nullptr, объект имеет тип Base" << endl;
    }

    cout << "func3(Base& obj): конец" << endl;
}

int main() {
    cout << "Создаю Base и Desc" << endl;
    Base base;
    Desc desc;

    cout << "\nfunc1: передача по значению" << endl;
    func1(base);
    func1(desc);

    cout << "\nfunc2: передача по указателю" << endl;
    func2(&base);
    func2(&desc);
    func2(nullptr);

    cout << "\nfunc3: передача по ссылке" << endl;
    func3(base);
    func3(desc);

    cout << "\nКонец main" << endl;
    return 0;
}
