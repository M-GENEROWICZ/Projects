#include "vehicles.hpp"


std::string to_string(const Vehicle& vehicle) {
    std::ostringstream oss;
    oss << vehicle.get_id() << " :  " << vehicle.get_brand();
    return oss.str();
}

std::string to_string(std::vector<Vehicle*>::const_iterator vehicles_begin,
                      std::vector<Vehicle*>::const_iterator vehicles_end) {

    std::string s;
    for (auto it = vehicles_begin; it != vehicles_end; ++it) {
        const auto& vehicle = *(*it);
        s += to_string(vehicle);
        s += "\n";
    }


    return s;
}

double compute_min_travel_duration(double distance, const Vehicle& vehicle) {
    return distance / vehicle.get_max_speed();
}

std::string compute_min_travel_duration_as_string(double distance, const Vehicle& vehicle) {
    std::ostringstream oss;
    oss << std::setprecision(3) << std::fixed
        << compute_min_travel_duration(distance, vehicle) << " h";
    return oss.str();
}

std::vector<Vehicle*> filter_vehicles(
        std::vector<Vehicle*>::const_iterator vehicles_begin,
        std::vector<Vehicle*>::const_iterator vehicles_end,
        std::function<bool(const Vehicle&)> predicate) {

    std::vector<Vehicle*> vehicles_filtered;
    std::copy_if(vehicles_begin, vehicles_end, std::back_inserter(vehicles_filtered),
                 [&predicate](const Vehicle* vehicle_ptr) { return predicate(*vehicle_ptr); });
    return vehicles_filtered;
}

Driver& Driver::operator = (Driver&& other) {
    name_ = other.name_;
    vehicle_ptr_ = std::move(other.vehicle_ptr_);

    return (*this);
}

std::string to_string(const Driver& driver){
    std::ostringstream tekst;
    if(driver.get_veh() != nullptr) {
        tekst << driver.get_name() << " : [" << to_string(*driver.get_veh()) << "]";
    } else{
        tekst << driver.get_name() << " : [no vehicle]";
    }
    return tekst.str();
}

void assign_vehicle_to_driver(std::vector<std::unique_ptr<Vehicle>>& vehicles, Driver& owner){
    if (!vehicles.empty()){
        auto l_veh = (vehicles.end() - 1);
        owner.assign_vehicle(std::move(*l_veh));
        vehicles.erase(l_veh);
    } else{
        owner.assign_vehicle(nullptr);
    }
}

