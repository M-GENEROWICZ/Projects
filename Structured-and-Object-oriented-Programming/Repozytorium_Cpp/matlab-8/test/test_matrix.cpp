//
// Created by Marek Generowicz on 11/04/2024.
//
#include "matlab.hpp"
#include "gtest/gtest.h"

TEST(MatlabMatrixTest, create){
    Matlab::Matrix<int> mat_t_1 (3, 2);
    EXPECT_EQ(mat_t_1.size(), 3);
    EXPECT_EQ(mat_t_1[0].size(), 2);
    EXPECT_EQ(mat_t_1[0][0], 0);

    Matlab::Matrix<int> mat_t_2 (std::vector<std::vector<int>>{
     std::vector {2,3,4},
     std::vector {1,2}
    });
    EXPECT_EQ(mat_t_2.size(), 2);
    EXPECT_EQ(mat_t_2[0].size(), 3);
    EXPECT_EQ(mat_t_2[1].size(), 2);
    EXPECT_EQ(mat_t_2[0][2], 4);
}

TEST(MatlabMatrixTest, sum){
    Matlab::Matrix<int> mat_sum(std::vector<std::vector<int>>{
        std::vector {1, 2, 3},
        std::vector {4, 5, 6}
    });
    EXPECT_EQ(mat_sum.sum(), 21);
}

TEST(MatlabMatrixTest, to_string){
    Matlab::Matrix<int> mat_str(std::vector<std::vector<int>>{
            std::vector {1, 2, 3},
            std::vector {4, 5, 6}
    });
    auto r1 = to_string(mat_str[0]);
    auto r2 = to_string(mat_str[1]);
    std::string m_str_expect = std::string("")
                               + "[\n"
                               + r1 + ",\n"
                               + r2 + "\n"
                               + "]";
    ASSERT_EQ(to_string(mat_str), m_str_expect);
}

TEST(MatlabMatrixTest, add) {
    Matlab::Matrix<int> m1(std::vector<std::vector<int>>{
            std::vector<int>{1, 2},
            std::vector<int>{4, 5}
    });

    Matlab::Matrix<int> m2(std::vector<std::vector<int>>{
            std::vector<int>({0, 1}),
            std::vector<int>({2, 3})
    });

    auto m_sum = Matlab::add_matrices(m1, m2);

    ASSERT_EQ(m_sum.size(), 2U);

    ASSERT_EQ(m_sum[0].size(), 2U);
    EXPECT_EQ(m_sum[0][0], 1);
    EXPECT_EQ(m_sum[0][1], 3);

    ASSERT_EQ(m_sum[1].size(), 2U);
    EXPECT_EQ(m_sum[1][0], 6);
    EXPECT_EQ(m_sum[1][1], 8);
}
