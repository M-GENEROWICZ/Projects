#include "gtest/gtest.h"
#include "matlab.hpp"

TEST(MatlabVectorTest, add) {
    Matlab::Vector v1(std::vector<int>{1, 2});

    Matlab::Vector v2(std::vector<int>{4, 5});

    Matlab::Vector v_sum = add_vectors(v1, v2);

    ASSERT_EQ(v_sum.size(), 2U);
    EXPECT_EQ(v_sum[0], 5);
    EXPECT_EQ(v_sum[1], 7);
}

TEST(MatVectTest, create_and_check){
    Matlab::Vector v_test(8);
    ASSERT_EQ(v_test.size(), 8);
    EXPECT_EQ(v_test[0], 0);
    v_test[1] = 3;
    EXPECT_EQ(v_test[1], 3);
}

TEST(MatVectTest, norm){
    Matlab::Vector v_norm_test(3);
    v_norm_test[0] = 3;
    v_norm_test[1] = 4;
    EXPECT_EQ(v_norm_test.norm(), 5);
}

TEST(MatVectTest, MatVect){
    std::vector<int> v_t = {1, 2 ,3};
    Matlab::Vector v_(v_t);
    EXPECT_EQ(v_[0], 1);
    EXPECT_EQ(v_[1], 2);
    EXPECT_EQ(v_[2], 3);
}

TEST(MatVectTest, str){
    std::vector<int> v_t = {1, 2 ,3};
    Matlab::Vector v(v_t);
    EXPECT_EQ(to_string(v) , "[ 1, 2, 3 ]");
}

TEST(MatVectTest, sum){
    Matlab::Vector v({1, 2, 3});
    EXPECT_EQ(v.sum_vec(), 6);
}

TEST(MatlabVectorTest, AddVectorsOfSameSize){
    Matlab::Vector v1({1, 2});
    Matlab::Vector v2({3, 4});

    ASSERT_NO_THROW({
                        Matlab::Vector add = Matlab::add_vectors(v1, v2);

                        ASSERT_EQ(add.size(), 2U);
                        EXPECT_EQ(add[0], 4);
                        EXPECT_EQ(add[1], 6);

    });
}

TEST(MatlabVectorTest, AddVectorsOfDifferentSize){
    Matlab::Vector v1({1, 2, 3});
    Matlab::Vector v2({4, 5});

    ASSERT_THROW(Matlab::add_vectors(v1, v2), std::invalid_argument);
}

TEST(MatlabVectorAuxTest, exceptionCatchingWhenAddingVectorsOfSameSizes){
    Matlab::Vector v1({1, 2, 3});
    Matlab::Vector v2({4, 5, 6});

    EXPECT_EQ(was_exception_raised_when_adding_vectors(v1, v2), "");
}

TEST(MatlabVectorAuxTest, exceptionCatchingWhenAddingVectorsOfDifferentSizes){
    Matlab::Vector v1({1, 2, 3});
    Matlab::Vector v2({4, 5});

    EXPECT_EQ(was_exception_raised_when_adding_vectors(v1, v2), "Vectors have unequal size ( 3 and 2 )");
}