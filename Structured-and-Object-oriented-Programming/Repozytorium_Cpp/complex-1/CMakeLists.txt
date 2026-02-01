cmake_minimum_required(VERSION 3.27)

set(PROJECT_ID complex_1)

set(CMAKE_CXX_STANDARD 23)

include_directories(include)

set(SOURCE_FILES
        src/complex.cpp)

#set(SOURCES_FILES_TESTS
#        test/test_shapes.cpp
#)

include(../SetCommonConfig.cmake)