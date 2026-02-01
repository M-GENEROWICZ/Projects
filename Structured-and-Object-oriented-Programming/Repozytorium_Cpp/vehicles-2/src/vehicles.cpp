//
// Created by Marek Generowicz on 14/04/2024.
//
#include "vehicles.hpp"

std::string to_string(const Vehicle& veh){
    std::ostringstream tekst;
    tekst << veh.get_id() << " : " << veh.get_brand();
    return tekst.str();
}

std::string to_string(std::vector<Vehicle*>::const_iterator vehicles_begin, std::vector<Vehicle*>::const_iterator vehicles_end){
    std::string wykaz;

    for (auto& i = vehicles_begin; i != vehicles_end; ++i) {
        const auto& vehicle = *(*i);
        wykaz += to_string(vehicle);
        wykaz += "\n";
    }
    return wykaz;
}

double compute_min_travel_duration(double distance, const Vehicle& veh){
    return distance / veh.get_max_speed();
}

std::string compute_min_travel_duration_to_string (double distance, const Vehicle& veh){
    std::ostringstream time;
    time << std::setprecision(3) << std::fixed << compute_min_travel_duration(distance, veh) << " h";
    return time.str();
}

std::vector<Vehicle*> filter_vehicles(std::vector<Vehicle*>::const_iterator vehicles_begin,std::vector<Vehicle*>::const_iterator vehicles_end,std::function<bool (const Vehicle&)> predicate){
    std::vector<Vehicle*> veh_pos;
    std::copy_if(vehicles_begin, vehicles_end, std::back_inserter(veh_pos), [&predicate](const Vehicle* v){return predicate(*v);});
    return veh_pos;
}
