//
// Created by Marek Generowicz on 18/04/2024.
//

#ifndef COMPLEX_1_COMPLEX_HPP
#define COMPLEX_1_COMPLEX_HPP

class Complex{
    double re_;
    double im_;
public:
    Complex(double re, double im) : re_(re), im_(im) {};

    Complex(double data[2] ) : Complex(data[0], data[1f]) {};

    double get_imaginary() const {return im_; }
    double get_real() const {return re_; }
};

#endif //COMPLEX_1_COMPLEX_HPP
