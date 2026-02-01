//
// Created by Marek Generowicz on 14/04/2024.
//

#ifndef VEHICLES_1_VEHICLES_HPP
#define VEHICLES_1_VEHICLES_HPP

#include <iostream>
#include <string>
#include <sstream>
#include <iomanip>
#include <functional>
#include <vector>
#include <algorithm>

class Vehicle{
    std::string id_;
    std::string brand_;
public:
    Vehicle(std::string id, std::string brand) :
                id_(id), brand_(brand) {};

    std::string get_id() const {return id_; }
    std::string get_brand() const {return brand_; }
    virtual double get_max_speed() const = 0;
    virtual ~Vehicle() {};
};

class Car : public Vehicle{
    double enegine_hp_;
public:
    Car(std::string id, std::string brand, double enefine_hp) :
            Vehicle(id, brand), enegine_hp_(enefine_hp) {};

    double get_max_speed() const override { return enegine_hp_; }
};

class Bicycle : public Vehicle{
    int n_gears_;
public:
    Bicycle(std::string id, std::string brand, int n_gears) :
                Vehicle(id, brand), n_gears_(n_gears) {};

    double get_max_speed() const override {return 3 * n_gears_; }
};

std::string to_string(const Vehicle& veh);

std::string to_string(std::vector<Vehicle*>::const_iterator vehicles_begin,
                      std::vector<Vehicle*>::const_iterator vehicles_end);

double compute_min_travel_duration (double distance, const Vehicle& veh);

std::string compute_min_travel_duration_to_string (double distance, const Vehicle& veh);

std::vector<Vehicle*> filter_vehicles(
        std::vector<Vehicle*>::const_iterator vehicles_begin,
        std::vector<Vehicle*>::const_iterator vehicles_end,
        std::function<bool (const Vehicle&)> predicate);


#endif //VEHICLES_1_VEHICLES_HPP
