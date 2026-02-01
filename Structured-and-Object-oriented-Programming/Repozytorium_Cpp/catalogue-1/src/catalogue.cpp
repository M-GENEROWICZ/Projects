//
// Created by Marek Generowicz on 10/04/2024.
//

#include "catalogue.hpp"

std::string to_string(const Product& pr){
    std::ostringstream str_pr;
    str_pr << pr.get_name() << " [" << pr.get_id() << "] : $" << std::setprecision(2) << std::fixed << pr.get_price();
    return str_pr.str();
}

std::vector<Product> Catalogue:: get_products_with_appropriate_price(const std::function<bool(double)>& predicted) const{
    std::vector<Product> products;

    for (const auto& pr : inventory_) {
        const auto& elem = pr.second;
        if (predicted(elem.get_price()))
            products.push_back(elem);
    }

    return products;
}

std::vector<Product> Catalogue::get_products_by_name_part(std::string substr, bool is_case_sensitive) const {
    std::vector<Product> products;

    for (auto& pr: inventory_) {
        const auto& elem = pr.second;
        std::string name = elem.get_name();

        if (!is_case_sensitive) {
            std::transform(name.begin(), name.end(), name.begin(), [](unsigned char c) { return std::tolower(c); });
            std::transform(substr.begin(), substr.end(), substr.begin(), [](unsigned char c) {return std::tolower(c); });
        }

        size_t pos = name.find(substr);

        if(pos != std::string::npos){
            products.push_back(elem);
        }
    }
    return products;
}