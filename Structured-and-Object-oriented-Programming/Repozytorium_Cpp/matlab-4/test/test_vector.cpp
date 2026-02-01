#include "gtest/gtest.h"
#include "matlab.hpp"

TEST(MatlabVectorTest, add) {
    MatVect v1(std::vector<int>{1, 2});

    MatVect v2(std::vector<int>{4, 5});

    MatVect v_sum = add_vectors(v1, v2);

    ASSERT_EQ(v_sum.size(), 2U);
    EXPECT_EQ(v_sum[0], 5);
    EXPECT_EQ(v_sum[1], 7);
}

TEST(MatVectTest, create_and_check){
    MatVect v_test(8);
    ASSERT_EQ(v_test.size(), 8);
    EXPECT_EQ(v_test[0], 0);
    v_test[1] = 3;
    EXPECT_EQ(v_test[1], 3);
}

TEST(MatVectTest, norm){
    MatVect v_norm_test(3);
    v_norm_test[0] = 3;
    v_norm_test[1] = 4;
    EXPECT_EQ(v_norm_test.norm(), 5);
}

TEST(MatVectTest, MatVect){
    std::vector<int> v_t = {1, 2 ,3};
    MatVect v_(v_t);
    EXPECT_EQ(v_[0], 1);
    EXPECT_EQ(v_[1], 2);
    EXPECT_EQ(v_[2], 3);
}

TEST(MatVectTest, str){
    std::vector<int> v_t = {1, 2 ,3};
    MatVect v(v_t);
    EXPECT_EQ(to_string(v) , "[ 1, 2, 3 ]");
}

TEST(MatVectTest, sum){
    MatVect v({1, 2, 3});
    EXPECT_EQ(v.sum_vec(), 6);
}