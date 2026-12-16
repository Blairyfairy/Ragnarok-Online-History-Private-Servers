/*
 * Native C example.
 * This is compiled by a C compiler.
 */
#include <stdio.h>

int add_reward(int base, int bonus) {
    return base + bonus;
}

int main(void) {
    printf("%d\n", add_reward(10, 5));
    return 0;
}
