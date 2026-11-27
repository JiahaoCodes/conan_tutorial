cmake_minimum_required(VERSION 3.15)
project(compressor C CXX)

find_package(ZLIB REQUIRED)
find_package(spdlog REQUIRED)

message("Building with CMake version: ${CMAKE_VERSION}")

add_executable(${PROJECT_NAME} src/main.cpp)
target_link_libraries(${PROJECT_NAME} ZLIB::ZLIB)
target_link_libraries(${PROJECT_NAME} spdlog::spdlog)