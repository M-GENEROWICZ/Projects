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
    class Vector {
        std::vector<int> v_;
    public:

        const int &operator[](std::size_t pos) const { return v_[pos]; }

        int &operator[](std::size_t pos) { return v_[pos]; }

        std::vector<int>::iterator begin() { return v_.begin(); }

        std::vector<int>::iterator end() { return v_.end(); }

        std::vector<int>::const_iterator begin() const { return v_.cbegin(); }

        std::vector<int>::const_iterator end() const { return v_.cend(); }

        std::vector<int>::const_iterator cbegin() const { return v_.cbegin(); }

        std::vector<int>::const_iterator cend() const { return v_.cend(); }

        Vector(std::size_t const dim = 3) : v_(dim, 0) {};

        Vector(const Vector &) = default;

        Vector &operator=(const Vector &other) = default;

        Vector(const std::vector<int> &v) : v_(v) {};

        //    int get_elem (std::size_t pos) const {return v_[pos];}
        //    void set_elem(std::size_t const pos, int val){ v_[pos] = val;}

        std::size_t size() const { return v_.size(); }

        double norm() const;

        int sum_vec() const;

    };


    Vector add_vectors(const Vector &v1, const Vector &v2);

    std::string to_string(const Vector &v);

    void print_vector(int *v, std::size_t n);


    class Matrix {
        std::vector<Vector> matrix_;
    public:
        Matrix(std::size_t row, std::size_t col) :
                matrix_(row, Vector(col)) {};

        Matrix(const Matrix &) = default;

        Matrix &operator=(const Matrix &other) = default;

        Matrix(const std::vector<std::vector<int>> &mat);

        std::size_t size() const { return matrix_.size(); }

        const Vector &operator[](std::size_t pos) const { return matrix_[pos]; }

        Vector &operator[](std::size_t pos) { return matrix_[pos]; }

        std::vector<Vector>::const_iterator cbegin() const { return matrix_.cbegin(); }

        std::vector<Vector>::const_iterator cend() const { return matrix_.cend(); }

        std::vector<Vector>::iterator begin() { return matrix_.begin(); }

        std::vector<Vector>::const_iterator begin() const { return matrix_.cbegin(); }

        std::vector<Vector>::iterator end() { return matrix_.end(); }

        std::vector<Vector>::const_iterator end() const { return matrix_.cend(); }

        int sum() const;
    };

    std::string to_string(const Matrix &m);

    Matrix add_matrices(const Matrix &mat1, const Matrix &mat2);

    std::string was_exception_raised_when_adding_vectors(const Vector& v1, const Vector& v2);
}
#endif
