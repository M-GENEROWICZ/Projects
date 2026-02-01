#include "matlab.hpp"

int main() {
    Matlab::Matrix<int> mat1(2,2);
    Matlab::Matrix<int> (2,2);

    std::cout << mat1.sum() << std::endl;
    return EXIT_SUCCESS;
}
