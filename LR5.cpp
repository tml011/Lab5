#include "Base.h"
#include "Desc.h"

void runPassDemo();
void runReturnDemo();
void runCastDemo();
void runSmartPtrDemo();

int main() {
    setlocale(LC_ALL, "Russian");
    std::cout << "\n1. Приведения типов\n";
    runCastDemo();

    std::cout << "2. Передача объектов в функции\n";
    runPassDemo();

    std::cout << "\n3. Возврат объектов и жизненный цикл\n";
    runReturnDemo();

    std::cout << "\n 4. Умные указатели\n";
    runSmartPtrDemo();

    return 0;
}