// Wersje bibliotek standardowych znanych z języka C, ale zaimplementowanych
// dla C++, mają przedrostek "c" (np. stdlib.h -> cstdlib).
#include <cstdlib>
#include "matlab.hpp"

int main() {
    int vec[ ] = {1, 2, 3, 4};
    print_vector(vec, 4);
    return EXIT_SUCCESS;
}
