#include "matlab.hpp"

int main() {
    Matlab::Vector v1(2);
    Matlab::Vector v2(3);
    try {
        auto v_sum = Matlab::add_vectors(v1, v2);
    } catch (const std::invalid_argument& fail) {
        fail.what();
        return -1;
    }
    return EXIT_SUCCESS;
}
