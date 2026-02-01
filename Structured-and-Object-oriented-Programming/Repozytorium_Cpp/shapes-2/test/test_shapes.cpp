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

TEST(ShapesAuxTest, totalAreaOfShapeCollection){
    std::vector<std::unique_ptr<Shapes>> shp_list;
    shp_list.push_back(std::make_unique<Circle>(0.0, 0.0, 1.0));
    shp_list.push_back(std::make_unique<Square>(0.0, 0.0, 5.0));

    std::vector<Shapes*> vec_ptr;
    std::transform(shp_list.begin(), shp_list.end(), std::back_inserter(vec_ptr),
                   [](const std::unique_ptr<Shapes>& help) {return help.get();});

    EXPECT_EQ(calculate_total_area(vec_ptr), 25 + PI);
}