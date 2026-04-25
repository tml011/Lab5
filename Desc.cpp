#include "Desc.h"

Desc::Desc() {
    std::cout << "Desc::Desc() конструктор\n";
}

Desc::Desc(Desc* obj) {
    std::cout << "Desc::Desc(Desc*) конструктор от указателя\n";
}

Desc::Desc(Desc& obj) {
    std::cout << "Desc::Desc(Desc&) конструктор копирования (ссылка)\n";
}

Desc::Desc(const Desc& obj) {
    std::cout << "Desc::Desc(const Desc&) конструктор копирования (константная ссылка)\n";
}

Desc::~Desc() {
    std::cout << "Desc::~Desc() деструктор\n";
}

void Desc::method2NonVirtual() {
    std::cout << "Desc::method2NonVirtual\n";
}

void Desc::method2Virtual() {
    std::cout << "Desc::method2Virtual\n";
}

void Desc::method1Virtual() {
    std::cout << "Desc::method1Virtual\n";
}

std::string Desc::className() const {
    return "Desc";
}

bool Desc::isA(const std::string& name) const {
    return (name == "Desc") || Base::isA(name);
}