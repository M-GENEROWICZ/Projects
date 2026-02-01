//
// Created by Marek Generowicz on 17/04/2024.
//
#include "gtest/gtest.h"
#include "shapes.hpp"

TEST(SquareTest, area) {
    Square square(0.0, 0.0, 1.0);
    EXPECT_EQ(square.area(), 1.0);

    Shapes& shape = square;
    EXPECT_EQ(shape.area(), 1.0);
}

TEST(CircleTest, area) {
    Circle circle(0.0, 0.0, 1.0);
    EXPECT_EQ(circle.area(), PI);

    Shapes& shape = circle;
    EXPECT_EQ(shape.area(), PI);
}