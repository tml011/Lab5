#pragma once
#include <iostream>
#include <string>

class Base {
public:
    Base();
    Base(Base* obj);
    Base(Base& obj);
    Base(const Base& obj);
    virtual ~Base();

    void method1NonVirtual();
    virtual void method1Virtual();

    void method2NonVirtual();
    virtual void method2Virtual();

    virtual std::string className() const;
    virtual bool isA(const std::string& name) const;
    virtual Base* clone() const {
        return new Base(*this);
    }
};