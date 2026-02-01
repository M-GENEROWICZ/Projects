#include "matlab.hpp"

// Wersje standardowych bibliotek znanych z języka C, ale zaimplementowanych
// dla C++, mają przedrostek "c". Dołączając je, nie podajemy rozszerzenia ".h".
// Przykładowo: stdlib.h -> cstdlib

// #include <cstdlib>

// Biblioteka <iostream> służy do obsługi strumieni wejścia/wyjścia (odpowiednik
// <stdio.h> w języku C).
#include <iostream>
#include <numeric>

MatVect add_vectors(const MatVect& v1,const MatVect& v2) {
    MatVect v_sum(v1.size());
//    for (std::size_t i = 0; i < v1.size(); i++) {
//        v_sum.set_elem(i, v1.get_elem(i)+v2.get_elem(i));
//    }
    std::transform(v1.cbegin(), v1.cend(), v2.cbegin(), v_sum.begin(), [](auto x, auto y) {return x+y;});
    return v_sum;
}

void print_vector(int* v, std::size_t n) {
    for (std::size_t i = 0; i < n; i++) {
        std::cout << v[i] << " ";
    }
    std::cout << std::endl;
}

double MatVect::norm() const {
//    double sum_kw = 0;
//    for (std::size_t i = 0; i < v_.size(); ++i) {
//        sum_kw += get_elem(i)*get_elem(i);
//    }
    return sqrt(
            std::accumulate(std::begin(v_), std::end(v_), 0.0,
                            [](auto acc, auto elem)
                            {return acc + elem * elem;}));
}

std::string to_string(const MatVect& v){
    std::ostringstream tekst;

    for (const auto& x : v) {
        tekst << x << " ";
    }
    return tekst.str();
}