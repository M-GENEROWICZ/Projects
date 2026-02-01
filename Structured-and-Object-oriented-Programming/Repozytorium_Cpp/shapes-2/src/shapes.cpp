//
// Created by Marek Generowicz on 17/04/2024.
//
#include "shapes.hpp"

double calculate_total_area(const std::vector<Shapes*>& shapes){
    return std::accumulate(shapes.begin(), shapes.end(), 0.0,
                           [](double acc, auto &shape)
                           {return acc + shape -> area();});
}



