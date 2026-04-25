#include "Base.h"

Base::Base() {
    std::cout << "Base::Base() конструктор\n";
}

Base::Base(Base* obj) {
    std::cout << "Base::Base(Base*) конструктор от указателя\n";
}

Base::Base(Base& obj) {
    std::cout << "Base::Base(Base&) конструктор копирования (ссылка)\n";
}

Base::Base(const Base& obj) {
    std::cout << "Base::Base(const Base&) конструктор копирования (константная ссылка)\n";
}

Base::~Base() {
    std::cout << "Base::~Base() деструктор\n";
}

void Base::method1NonVirtual() {
    std::cout << "Base::method1NonVirtual\n";
}

void Base::method1Virtual() {
    std::cout << "Base::method1Virtual\n";
}

void Base::method2NonVirtual() {
    std::cout << "Base::method2NonVirtual\n";
}

void Base::method2Virtual() {
    std::cout << "Base::method2Virtual\n";
}

std::string Base::className() const {
    return "Base";
}

bool Base::isA(const std::string& name) const {
    return name == "Base";
}