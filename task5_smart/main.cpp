#include <iostream>
#include <memory>
using namespace std;

class Base {
public:
    Base() {
        cout << "Base()" << endl;
    }

    virtual ~Base() {
        cout << "~Base()" << endl;
    }

    virtual void show() {
        cout << "Base::show()" << endl;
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
};

unique_ptr<Base> makeUniqueDesc() {
    cout << "makeUniqueDesc(): создаю Desc" << endl;
    return make_unique<Desc>();
}

void takeUnique(unique_ptr<Base> obj) {
    cout << "takeUnique(): начало" << endl;
    obj->show();
    cout << "takeUnique(): конец, объект удалится" << endl;
}

shared_ptr<Base> makeSharedDesc() {
    cout << "makeSharedDesc(): создаю Desc" << endl;
    return make_shared<Desc>();
}

void takeShared(shared_ptr<Base> obj) {
    cout << "takeShared(): начало" << endl;
    cout << "use_count = " << obj.use_count() << endl;
    obj->show();
    cout << "takeShared(): конец" << endl;
}

int main() {
    cout << "\n1. unique_ptr" << endl;
    {
        unique_ptr<Base> first = make_unique<Desc>();
        cout << "make_unique<Desc>() создал объект, им владеет first" << endl;
        first->show();

        unique_ptr<Base> second = move(first);
        cout << "move(first) в second: first пуст, second владеет объектом" << endl;
        if (first == nullptr) {
            cout << "first == nullptr" << endl;
        }
        second->show();
    }

    cout << "\n2. Передача unique_ptr в функцию" << endl;
    {
        unique_ptr<Base> obj = make_unique<Desc>();
        cout << "передаём move(obj) в takeUnique" << endl;
        takeUnique(move(obj));
        if (obj == nullptr) {
            cout << "после takeUnique: obj пуст, владение было передано" << endl;
        }
    }

    cout << "\n3. Возврат unique_ptr из функции" << endl;
    {
        unique_ptr<Base> obj = makeUniqueDesc();
        obj->show();
    }

    cout << "\n4. shared_ptr и use_count()" << endl;
    {
        shared_ptr<Base> first = make_shared<Desc>();
        cout << "make_shared<Desc>() создал объект, first владеет им" << endl;
        cout << "use_count = " << first.use_count() << endl;

        {
            shared_ptr<Base> second = first;
            cout << "копируем first в second, оба владеют объектом" << endl;
            cout << "use_count = " << first.use_count() << endl;
            takeShared(first);
            cout << "после takeShared use_count = " << first.use_count() << endl;
        }

        cout << "после выхода из блока use_count = " << first.use_count() << endl;
        first.reset();

        if (first == nullptr) {
            cout << "после first.reset() first пуст, объект удалён" << endl;
        }
    }

    cout << "\n5. Возврат shared_ptr из функции" << endl;
    {
        shared_ptr<Base> obj = makeSharedDesc();
        cout << "use_count = " << obj.use_count() << endl;
        obj->show();
    }

    cout << "\n6. Локальный объект и unique_ptr" << endl;
    {
        Base local;
        local.show();
        cout << "local удалится в конце блока" << endl;
    }

    {
        unique_ptr<Base> obj = make_unique<Base>();
        obj->show();
        cout << "объект удалится вместе с unique_ptr" << endl;
    }

    cout << "\nКонец main" << endl;
    return 0;
}
