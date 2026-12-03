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
};

Base func1() {
    cout << "func1(): начало" << endl;
    static Base obj;
    cout << "func1(): возвращаю static obj по значению" << endl;
    return obj;
}

Base* func2() {
    cout << "func2(): начало" << endl;
    static Base obj;
    cout << "func2(): возвращаю указатель на static obj" << endl;
    return &obj;
}

Base& func3() {
    cout << "func3(): начало" << endl;
    static Base obj;
    cout << "func3(): возвращаю ссылку на static obj" << endl;
    return obj;
}

Base func4() {
    cout << "func4(): начало" << endl;
    Base* obj = new Base();
    cout << "func4(): возвращаю копию *obj по значению, obj не удаляю, это утечка" << endl;
    return *obj;
}

Base* func5() {
    cout << "func5(): начало" << endl;
    Base* obj = new Base();
    cout << "func5(): возвращаю указатель на объект из new" << endl;
    return obj;
}

Base& func6() {
    cout << "func6(): начало" << endl;
    Base* obj = new Base();
    cout << "func6(): возвращаю ссылку на объект из new" << endl;
    return *obj;
}

int main() {
    cout << "\n1. func1(): static и возврат по значению" << endl;
    Base value1 = func1();
    cout << "value1 получен, адрес: " << &value1 << endl;

    cout << "\n2. func2(): static и возврат по указателю" << endl;
    Base* pointer2 = func2();
    cout << "pointer2 получен, адрес: " << pointer2 << ", delete не нужен" << endl;

    cout << "\n3. func3(): static и возврат по ссылке" << endl;
    Base& reference3 = func3();
    cout << "reference3 получен, адрес: " << &reference3 << ", delete не нужен" << endl;

    cout << "\n4. func4(): new и возврат по значению" << endl;
    Base value4 = func4();
    cout << "value4 получен, адрес: " << &value4 << ", исходный объект потерян" << endl;

    cout << "\n5. func5(): new и возврат по указателю" << endl;
    Base* pointer5 = func5();
    delete pointer5;
    cout << "pointer5 удалён" << endl;

    cout << "\n6. func6(): new и возврат по ссылке" << endl;
    Base& reference6 = func6();
    delete &reference6;
    cout << "reference6 удалён" << endl;

    cout << "\nКонец main" << endl;
    return 0;
}
