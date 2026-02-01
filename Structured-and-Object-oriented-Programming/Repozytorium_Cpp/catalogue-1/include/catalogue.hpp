#ifndef CATALOGUE_1_CATALOGUE_HPP
#define CATALOGUE_1_CATALOGUE_HPP

#include <iostream>
#include <cctype>
#include <cstddef>
#include <string>
#include <sstream>
#include <iomanip>
#include <algorithm>
#include <map>
#include <functional>

class Product{
    std::string id_;
    std::string name_;
    double price_;
public:

    double get_price() const {return price_; }
    std::string get_id() const {return id_; }
    std::string get_name()const {return name_; }

    Product(std::string id, std::string name, double price) :
            id_(id), name_(name), price_(price) {}
};



class Catalogue{
public:
    using inventory_t = std::map<std::string, Product>;

    Catalogue(const inventory_t& inventory = inventory_t{}) : inventory_ (inventory) {}

    void add_product(const Product& product) {inventory_.emplace(product.get_id(), product);}

    bool contains(std::basic_string<char> id) const { return (inventory_.find(id) != inventory_.end()); }

    std::vector<Product> get_products_with_appropriate_price(const std::function<bool(double)>& predicted) const;

    std::vector<Product> get_products_by_name_part(std::string substr, bool is_case_sensitive = false) const;

private:
    inventory_t inventory_;
};

std::string to_string(const Product& pr);

#endif //CATALOGUE_1_CATALOGUE_HPP
