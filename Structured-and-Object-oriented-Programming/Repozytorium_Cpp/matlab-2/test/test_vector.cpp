#include "gtest/gtest.h"
#include "matlab.hpp"

TEST(MatlabVectorTest, add) {
    MatVect v1(2U);
    v1.set_elem(0, 1);
    v1.set_elem(1, 2);

    MatVect v2(2U);
    v2.set_elem(0, 4);
    v2.set_elem(1, 5);

    MatVect v_sum = add_vectors(v1, v2);

    ASSERT_EQ(v_sum.size(), 2U);
    EXPECT_EQ(v_sum.get_elem(0), 5);
    EXPECT_EQ(v_sum.get_elem(1), 7);
}

TEST(MatVectTest, create_and_check){
    MatVect v_test(8);
    ASSERT_EQ(v_test.size(), 8);
    EXPECT_EQ(v_test.get_elem(0), 0);
    v_test.set_elem(1, 3);
    EXPECT_EQ(v_test.get_elem(1), 3);
}

TEST(MatVectTest, norm){
    MatVect v_norm_test(3);
    v_norm_test.set_elem(0,3);
    v_norm_test.set_elem(1,4);
    v_norm_test.set_elem(2,0);
    EXPECT_EQ(v_norm_test.norm(), 5);

}