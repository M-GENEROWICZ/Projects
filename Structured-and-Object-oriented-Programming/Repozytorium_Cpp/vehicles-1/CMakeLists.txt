cmake_minimum_required(VERSION 3.27)

set(PROJECT_ID vehicles_1)

set(CMAKE_CXX_STANDARD 23)

include_directories(include)

set(SOURCE_FILES
        src/vehicles.cpp
)

set(SOURCES_FILES_TESTS
        test/test_vehicles.cpp
)

include(../SetCommonConfig.cmake)