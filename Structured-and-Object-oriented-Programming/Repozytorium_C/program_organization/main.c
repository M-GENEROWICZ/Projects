#include <stdlib.h>
#include <stdio.h>
#include "mylib.h"

int main(void) {
    byte mybyte = 4;
    transform(&mybyte);
    printf("%d", mybyte);
    return EXIT_SUCCESS;
}
