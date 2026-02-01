//
// Created by Marek Generowicz on 14/04/2024.
//
#include "gtest/gtest.h"
#include "vehicles.hpp"

TEST(CarTest, get_max_speed){
    Car car("A8", "Audi", 100.00);

    EXPECT_EQ(car.get_max_speed(), 100.00);
}

TEST(BicycleTest, get_max_speed){
    Bicycle bicycle("MC08", "Cross", 10.00);

    EXPECT_EQ(bicycle.get_max_speed(), 30.00);
}

TEST(VehicleTest, to_string){
    Car car("KR 00001", "Toyota", 100.0);

    ASSERT_EQ(to_string(car), "KR 00001 : Toyota");
}

TEST(VehicleAuxTest, computeMinTravelDuration) {
    Car car("", "", 100.0);
    Bicycle bike("", "", 8);

    double distance = 50;
    double result_car = compute_min_travel_duration(distance, car);
    double result_bicycle = compute_min_travel_duration(distance, bike);

    EXPECT_DOUBLE_EQ(result_car, distance / car.get_max_speed());
    EXPECT_DOUBLE_EQ(result_bicycle, distance / bike.get_max_speed());
}

TEST(VehicleAuxTest, computeMinTravelDurationAsString) {
    Car car("", "", 100.0);
    Bicycle bike("", "", 8);

    double distance = 50;
    std::string result_car = compute_min_travel_duration_to_string(distance, car);
    std::string result_bicycle = compute_min_travel_duration_to_string(distance, bike);

    EXPECT_EQ(result_car, "0.500 h");
    EXPECT_EQ(result_bicycle, "2.083 h");
}

std::function<bool (const Vehicle&)> contain_KR(const std::string& substr) {
    return [substr](const Vehicle& vehicle) {
        return vehicle.get_id().find(substr) != std::string::npos;
    };
}

TEST(VehiclesAlgorithmsTest, FilterVehiclesByIDContainsKR) {
    std::string kr = "KR";
    Car car1("KR1234", "", 40.0);
    Car car2("AB5678", "", 60.0);
    Bicycle bicycle("KR9876", "", 30.0);

    std::vector<Vehicle*> vehicles = { &car1, &car2, &bicycle };

    std::vector<Vehicle*> filteredVehicles = filter_vehicles(vehicles.begin(), vehicles.end(), contain_KR(kr));

    ASSERT_EQ(filteredVehicles.size(), 2);
    EXPECT_EQ(filteredVehicles[0]->get_id(), "KR1234");
    EXPECT_EQ(filteredVehicles[1]->get_id(), "KR9876");
}

TEST(VehiclesTest, Vin){
    Vehicle::reset_vin_counter();

    Car pojazd_1("", "", 0);
    Car pojazd_2("", "", 0);

    EXPECT_EQ(pojazd_1.get_vin(), 1);
    EXPECT_EQ(pojazd_2.get_vin(), 2);
}