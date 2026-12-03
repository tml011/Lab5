#include <iostream>
#include <string>
using namespace std;

class Base {
public:
    Base() {
        cout << "Base()" << endl;
    }

    virtual ~Base() {
        cout << "~Base()" << endl;
    }

    virtual string classname() const {
        return "Base";
    }

    virtual bool isA(const string& name) const {
        return name == "Base";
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

    string classname() const {
        return "Desc";
    }

    bool isA(const string& name) const {
        return name == "Desc" || Base::isA(name);
    }

    void descOnly() {
        cout << "Desc::descOnly()" << endl;
    }
};

class Desc2 : public Desc {
public:
    Desc2() {
        cout << "Desc2()" << endl;
    }

    ~Desc2() {
        cout << "~Desc2()" << endl;
    }

    string classname() const {
        return "Desc2";
    }

    bool isA(const string& name) const {
        return name == "Desc2" || Desc::isA(name);
    }

    void desc2Only() {
        cout << "Desc2::desc2Only()" << endl;
    }
};

int main() {
    Base* objects[3];
    objects[0] = new Base();
    objects[1] = new Desc();
    objects[2] = new Desc2();

    cout << "\n1. classname() и isA()" << endl;
    for (int i = 0; i < 3; i++) {
        cout << "Объект " << i << ": classname() = " << objects[i]->classname();
        cout << ", isA(\"Base\") = " << (objects[i]->isA("Base") ? "да" : "нет");
        cout << ", isA(\"Desc\") = " << (objects[i]->isA("Desc") ? "да" : "нет");
        cout << ", isA(\"Desc2\") = " << (objects[i]->isA("Desc2") ? "да" : "нет") << endl;
    }

    cout << "\n2. Проверка только через classname()" << endl;
    for (int i = 0; i < 3; i++) {
        cout << "Объект " << i << ": classname() = " << objects[i]->classname();
        cout << ", isA(\"Desc\") = " << (objects[i]->isA("Desc") ? "да" : "нет") << endl;

        if (objects[i]->classname() == "Desc") {
            cout << "classname() равен Desc, приводим Base* к Desc* через (Desc*)" << endl;
            Desc* d = (Desc*)objects[i];
            d->descOnly();
        } else {
            cout << "classname() не равен Desc, приведение не выполняется" << endl;
        }
    }
    cout << "Desc2 является Desc, но classname() вернул Desc2, поэтому проверка не прошла" << endl;

    cout << "\n3. Опасное приведение" << endl;
    Base* base = new Base();
    cout << "Приводим Base* к Desc* через (Desc*)" << endl;
    Desc* bad = (Desc*)base;
    cout << "Указатель получен: " << bad << endl;
    cout << "Но объект имеет тип Base, а не Desc, вызывать методы Desc нельзя" << endl;
    delete base;

    cout << "\n4. Проверка isA() и приведение" << endl;
    for (int i = 0; i < 3; i++) {
        if (objects[i]->isA("Desc")) {
            cout << "Объект " << i << ": isA(Desc) = да, приводим Base* к Desc* через (Desc*)" << endl;
            Desc* d = (Desc*)objects[i];
            d->descOnly();
        } else {
            cout << "Объект " << i << ": isA(Desc) = нет, приведение не выполняется" << endl;
        }
    }

    cout << "\n5. Безопасное приведение dynamic_cast" << endl;
    for (int i = 0; i < 3; i++) {
        cout << "Объект " << i << ": приводим Base* к Desc* через dynamic_cast" << endl;
        Desc* d = dynamic_cast<Desc*>(objects[i]);
        if (d != nullptr) {
            cout << "dynamic_cast вернул указатель, объект является Desc или его потомком" << endl;
            d->descOnly();
        } else {
            cout << "dynamic_cast вернул nullptr, объект не является Desc" << endl;
        }
    }

    cout << "\n6. Метод потомка через Base*" << endl;
    for (int i = 0; i < 3; i++) {
        cout << "Объект " << i << ": приводим Base* к Desc2* через dynamic_cast" << endl;
        Desc2* d = dynamic_cast<Desc2*>(objects[i]);
        if (d != nullptr) {
            cout << "dynamic_cast вернул указатель, объект является Desc2" << endl;
            d->desc2Only();
        } else {
            cout << "dynamic_cast вернул nullptr, объект не является Desc2" << endl;
        }
    }

    for (int i = 0; i < 3; i++) {
        delete objects[i];
    }

    return 0;
}
