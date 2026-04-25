#pragma once
#include "Base.h"

class Desc : public Base {
public:
    Desc();
    Desc(Desc* obj);
    Desc(Desc& obj);
    Desc(const Desc& obj);
    ~Desc() override;

    void method2NonVirtual();
    void method2Virtual() override;
    void method1Virtual() override;

    std::string className() const override;
    bool isA(const std::string& name) const override;
    Base* clone() const override {
        return new Desc(*this);
    }
};