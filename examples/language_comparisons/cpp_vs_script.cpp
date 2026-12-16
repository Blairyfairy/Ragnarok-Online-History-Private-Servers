/*
 * Native C++ example.
 * This is compiled by a C++ compiler.
 */
#include <iostream>

class Reward {
public:
    int amount;

    explicit Reward(int value) : amount(value) {}
};

int main() {
    Reward reward(15);
    std::cout << reward.amount << '\n';
}
