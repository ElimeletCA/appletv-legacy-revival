#include "catalogue.h"

#define CHECK(condition) do { if (!(condition)) return __LINE__; } while (0)

static int equals(const char *expected, const char *actual)
{
    while (*expected && *actual == *expected) {
        expected++;
        actual++;
    }
    return *expected == *actual;
}

int main(void)
{
    Catalogue state = {CATALOGUE_LIST, 0};
    catalogue_handle(&state, CATALOGUE_PREVIOUS);
    CHECK(state.index == 0);
    catalogue_handle(&state, CATALOGUE_NEXT);
    CHECK(equals("720p.jpg", catalogue_current(&state)->thumbnail));
    catalogue_handle(&state, CATALOGUE_NEXT);
    catalogue_handle(&state, CATALOGUE_NEXT);
    CHECK(state.index == 2);
    catalogue_handle(&state, CATALOGUE_PREVIOUS);
    catalogue_handle(&state, CATALOGUE_SELECT);
    CHECK(state.page == CATALOGUE_DETAIL);
    catalogue_handle(&state, CATALOGUE_SELECT);
    CHECK(state.page == CATALOGUE_PLAYBACK);
    CHECK(equals("720p.mp4", catalogue_current(&state)->media));
    catalogue_handle(&state, CATALOGUE_END);
    CHECK(state.page == CATALOGUE_DETAIL);
    catalogue_handle(&state, CATALOGUE_BACK);
    CHECK(state.page == CATALOGUE_LIST && state.index == 1);
    return 0;
}
