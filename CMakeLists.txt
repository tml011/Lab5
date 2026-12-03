cmake_minimum_required(VERSION 3.16)

project(lab5 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Все исполняемые файлы складываем в build/bin.
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/bin)

# Пригодится для IntelliSense/clangd в VS Code.
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

if (MSVC)
    add_compile_options(/W4 /utf-8)
else()
    add_compile_options(-Wall -Wextra)
endif()

# Каждый файл содержит свои классы и собирается отдельно.
function(add_lab5_program target source)
    add_executable(${target} ${source})
    target_compile_features(${target} PRIVATE cxx_std_17)
endfunction()

add_lab5_program(lab5_virtual   task1_virtual/main.cpp)
add_lab5_program(lab5_types     task2_types/main.cpp)
add_lab5_program(lab5_arguments task3_arguments/main.cpp)
add_lab5_program(lab5_return    task4_return/main.cpp)
add_lab5_program(lab5_smart     task5_smart/main.cpp)
