#include "Base.h"

Base func1() {
    static Base b;
    std::cout << "func1(): возврат по значению\n";
    return b;
}

Base* func2() {
    static Base b;
    std::cout << "func2(): возврат указателя\n";
    return &b;
}

Base& func3() {
    static Base b;
    std::cout << "func3(): возврат ссылки\n";
    return b;
}

Base func4() {
    std::cout << "func4(): new Base()\n";
    Base* b = new Base();
    return *b;
}

Base* func5() {
    std::cout << "func5(): возврат new Base*\n";
    return new Base();
}

Base& func6() {
    std::cout << "func6(): возврат ссылки на new Base\n";
    Base* b = new Base();
    return *b;
}

void runReturnDemo() {

    Base a = func1();
    std::cout << "\nПолучен a = " << &a << "\n";

    Base* b = func2();
    std::cout << "\nb = " << b << "\n";

    Base& c = func3();
    std::cout << "\nc = " << &c << "\n";

    Base d = func4();
    std::cout << "\nd = " << &d << "\n";

    Base* e = func5();
    std::cout << "\ne = " << e << "\n";
    std::cout << "\ndelete e\n";
    delete e;

    Base& f = func6();
    std::cout << "\nf = " << &f << "\n";
    std::cout << "\ndelete &f\n";
    delete& f;
}