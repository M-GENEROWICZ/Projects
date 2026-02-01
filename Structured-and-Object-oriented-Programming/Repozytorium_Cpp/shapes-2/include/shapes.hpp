//
// Created by Marek Generowicz on 17/04/2024.
//

#ifndef SHAPES_1_SHAPES_HPP
#define SHAPES_1_SHAPES_HPP

#include <iostream>
#include <numeric>


const double PI = 3.141592;

class Shapes{
    double x_;
    double y_;
public:
    Shapes(double x, double y) : x_(x), y_(y) {};

    virtual double area() const = 0;

    virtual ~Shapes() = default;

};

class Square : public Shapes{
    double a_;
public:
    Square(double x, double y, double a) : Shapes(x,y), a_(a) {};

    double area() const override {return a_ * a_; }

    ~Square() = default;
};

class Circle : public Shapes{
    double R_;
public:
    Circle(double x, double y, double R) : Shapes(x,y), R_(R) {};

    double area() const override {return PI * R_ * R_;}

    ~Circle() = default;
};

double calculate_total_area(const std::vector<Shapes*>& shapes);

#endif //SHAPES_1_SHAPES_HPP
