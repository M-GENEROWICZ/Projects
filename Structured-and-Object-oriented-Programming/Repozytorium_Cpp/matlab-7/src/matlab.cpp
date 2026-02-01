#include "matlab.hpp"

// Wersje standardowych bibliotek znanych z języka C, ale zaimplementowanych
// dla C++, mają przedrostek "c". Dołączając je, nie podajemy rozszerzenia ".h".
// Przykładowo: stdlib.h -> cstdlib

// <stdio.h> w języku C).

// Biblioteka <iostream> służy do obsługi strumieni wejścia/wyjścia (odpowiednik


double Matlab::Vector::norm() const {
//    double sum_kw = 0;
//    for (std::size_t i = 0; i < v_.size(); ++i) {
//        sum_kw += get_elem(i)*get_elem(i);
//    }
    return sqrt(
            std::accumulate(std::begin(v_), std::end(v_), 0.0,
                            [](auto acc, auto elem)
                            {return acc + elem * elem;}));
}

int Matlab::Vector::sum_vec() const {
    int sum = std::accumulate(std::begin(v_), std::end(v_), 0);
    return sum;
}

Matlab::Vector Matlab::add_vectors(const Matlab::Vector& v1,const Matlab::Vector& v2) {
    Matlab::Vector v_sum(v1.size());
//    for (std::size_t i = 0; i < v1.size(); i++) {
//        v_sum.set_elem(i, v1.get_elem(i)+v2.get_elem(i));
//    }

    if (v1.size() != v2.size()){
        throw std::invalid_argument("Vectors have unequal size ( " + std::to_string(v1.size()) + " and " + std::to_string(v2.size()) + " )");
    }
    std::transform(v1.cbegin(), v1.cend(), v2.cbegin(), v_sum.begin(), [](auto x, auto y) {return x+y;});
    return v_sum;
}

void Matlab::print_vector(int* v, std::size_t n) {
    std::cout << "[ " << v[0];
    for (std::size_t i = 1; i < n; i++) {
        std::cout << ", "  << v[i];
    }
    std::cout << " ]" << std::endl;
}

std::string Matlab::to_string(const Matlab::Vector& v) {
    std::ostringstream tekst;

    tekst << "[ ";
    bool first = true;
    for (auto& elem : v) {
        if (!first) {
            tekst << ", ";
        }
        tekst << elem;
        first = false;
    }
    tekst << " ]";

    return tekst.str();
}


Matlab::Matrix::Matrix(const std::vector<std::vector<int>>& m) {
    std::copy(m.begin(), m.end(), std::back_inserter(matrix_));
}

int Matlab::Matrix::sum() const {
    int sum = std::accumulate(matrix_.begin(), matrix_.end(), 0, [](auto acc, auto elem){ return acc + elem.sum_vec();});
    return sum;
}

std::string Matlab::to_string(const Matlab::Matrix& m) {
    std::ostringstream tekst;

    tekst << "[" ;
    bool first = true;
    for (const auto& row : m) {
        if (!first) {
            tekst << ",";
        }
        tekst <<"\n"<< to_string(row);
        first = false;
    }
    tekst << "\n]";

    return tekst.str();
}

Matlab::Matrix Matlab::add_matrices(const Matlab::Matrix& mat1, const Matlab::Matrix& mat2){
    Matlab::Matrix mat_sum(mat1);
    std::transform(mat1.begin(), mat1.end(), mat2.begin(), mat_sum.begin(), add_vectors);

//    for (std::size_t i = 0; i < mat_sum.size(); ++i) {
////        for (std::size_t j = 0; j < mat_sum[i].size(); ++j) {
////            mat_sum[i][j] += mat2[i][j];
////        }
//        mat_sum[i] = add_vectors(mat_sum[i], mat2[i]);
//    }
    return mat_sum;
}

std::string Matlab::was_exception_raised_when_adding_vectors(const Matlab::Vector& v1, const Matlab::Vector& v2){
    try {
     auto v_sum = Matlab::add_vectors(v1, v2);
    } catch (const std::invalid_argument& fail) {
        return fail.what();
    }
    return "";
}
