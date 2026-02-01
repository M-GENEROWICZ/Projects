#ifndef INCLUDE_MATLAB_HPP_
#define INCLUDE_MATLAB_HPP_

// Biblioteka <cstddef> zawiera definicję typu `std::size_t`.
#include <iostream>
#include <cstddef>
#include <vector>
#include <cmath>
#include <string>
#include <sstream>
#include <numeric>
#include <stdexcept>

namespace Matlab {
    template<typename T>
    class Vector {
        std::vector<T> v_;
    public:

        const int &operator[](std::size_t pos) const { return v_[pos]; }

        int &operator[](std::size_t pos) { return v_[pos]; }

        typename std::vector<T>::iterator begin() { return v_.begin(); }

        typename std::vector<T>::iterator end() { return v_.end(); }

        typename std::vector<T>::const_iterator begin() const { return v_.cbegin(); }

        typename std::vector<T>::const_iterator end() const { return v_.cend(); }

        typename std::vector<T>::const_iterator cbegin() const { return v_.cbegin(); }

        typename std::vector<T>::const_iterator cend() const { return v_.cend(); }

        Vector(std::size_t const dim = 3) : v_(dim, 0) {};

        Vector(const Vector &) = default;

        Vector &operator=(const Vector &other) = default;

        Vector(const std::vector<T> &v) : v_(v) {};

        //    int get_elem (std::size_t pos) const {return v_[pos];}
        //    void set_elem(std::size_t const pos, int val){ v_[pos] = val;}

        std::size_t size() const { return v_.size(); }

        double norm() const;

        int sum_vec() const;

    };

    template<typename T>
    Vector<T> add_vectors(const Vector<T> &v1, const Vector<T> &v2);

    template<typename T>
    std::string to_string(const Vector<T> &v);

    template<typename T>
    class Matrix {
        std::vector<Vector<T>> matrix_;
    public:
        Matrix(std::size_t row, std::size_t col) :
                matrix_(row, Vector<T>(col)) {};

        Matrix(const Matrix<T> &) = default;

        Matrix &operator=(const Matrix &other) = default;

        Matrix(const std::vector<std::vector<T>> &mat);

        std::size_t size() const { return matrix_.size(); }

        const Vector<T> &operator[](std::size_t pos) const { return matrix_[pos]; }

        Vector<T> &operator[](std::size_t pos) { return matrix_[pos]; }

        typename std::vector<Vector<T>>::const_iterator cbegin() const { return matrix_.cbegin(); }

        typename std::vector<Vector<T>>::const_iterator cend() const { return matrix_.cend(); }

        typename std::vector<Vector<T>>::iterator begin() { return matrix_.begin(); }

        typename std::vector<Vector<T>>::const_iterator begin() const { return matrix_.cbegin(); }

        typename std::vector<Vector<T>>::iterator end() { return matrix_.end(); }

        typename std::vector<Vector<T>>::const_iterator end() const { return matrix_.cend(); }

        int sum() const;
    };

    template<typename T>
    std::string to_string(const Matrix<T> &m);

    template<typename T>
    Matrix<T> add_matrices(const Matrix<T> &mat1, const Matrix<T> &mat2);

    template<typename T>
    std::string was_exception_raised_when_adding_vectors(const Vector<T>& v1, const Vector<T>& v2);
}








template<typename T>
double Matlab::Vector<T>::norm() const {
//    double sum_kw = 0;
//    for (std::size_t i = 0; i < v_.size(); ++i) {
//        sum_kw += get_elem(i)*get_elem(i);
//    }
    return sqrt(
            std::accumulate(std::begin(v_), std::end(v_), 0.0,
                            [](auto acc, auto elem)
                            {return acc + elem * elem;}));
}

template<typename T>
int Matlab::Vector<T>::sum_vec() const {
    int sum = std::accumulate(std::begin(v_), std::end(v_), 0);
    return sum;
}

template<typename T>
Matlab::Vector<T> Matlab::add_vectors(const Matlab::Vector<T>& v1,const Matlab::Vector<T>& v2) {
//    for (std::size_t i = 0; i < v1.size(); i++) {
//        v_sum.set_elem(i, v1.get_elem(i)+v2.get_elem(i));
//    }

    if (v1.size() != v2.size()){
        throw std::invalid_argument("Vectors have unequal size ( " + std::to_string(v1.size()) + " and " + std::to_string(v2.size()) + " )");
    }
    Matlab::Vector<T> v_sum(v1.size());
    std::transform(v1.cbegin(), v1.cend(), v2.cbegin(), v_sum.begin(), [](auto x, auto y) {return x+y;});
    return v_sum;
}
template<typename T>
std::string Matlab::to_string(const Matlab::Vector<T>& v) {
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

template<typename T>
Matlab::Matrix<T>::Matrix(const std::vector<std::vector<T>>& m) {
    std::copy(m.begin(), m.end(), std::back_inserter(matrix_));
}

template<typename T>
int Matlab::Matrix<T>::sum() const {
    return std::accumulate(matrix_.begin(), matrix_.end(), 0,
                           [](auto acc, auto elem)
                           { return acc + elem.sum_vec();});
}

template<typename T>
std::string Matlab::to_string(const Matlab::Matrix<T>& m) {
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

template<typename T>
Matlab::Matrix<T> Matlab::add_matrices(const Matlab::Matrix<T>& mat1, const Matlab::Matrix<T>& mat2){
    Matlab::Matrix<T> mat_sum(mat1);
    std::transform(mat1.begin(), mat1.end(), mat2.begin(), mat_sum.begin(), add_vectors<T>);

//    for (std::size_t i = 0; i < mat_sum.size(); ++i) {
////        for (std::size_t j = 0; j < mat_sum[i].size(); ++j) {
////            mat_sum[i][j] += mat2[i][j];
////        }
//        mat_sum[i] = add_vectors(mat_sum[i], mat2[i]);
//    }
    return mat_sum;
}

template<typename T>
std::string Matlab::was_exception_raised_when_adding_vectors(const Matlab::Vector<T>& v1, const Matlab::Vector<T>& v2){
    try {
        auto v_sum = Matlab::add_vectors(v1, v2);
    } catch (const std::invalid_argument& fail) {
        return fail.what();
    }
    return "";
}

#endif
