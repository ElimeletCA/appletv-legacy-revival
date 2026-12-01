#include "catalogue.h"

static const CatalogueSample samples[] = {
    {"Patron 480p", "480p.jpg", "480p.mp4"},
    {"Patron 720p", "720p.jpg", "720p.mp4"},
    {"Patron 1080p", "1080p.jpg", "1080p.mp4"},
};

const CatalogueSample *catalogue_current(const Catalogue *catalogue)
{
    return &samples[catalogue->index];
}

void catalogue_handle(Catalogue *catalogue, CatalogueInput input)
{
    const unsigned int count = sizeof(samples) / sizeof(samples[0]);

    switch (catalogue->page) {
    case CATALOGUE_LIST:
        if (input == CATALOGUE_PREVIOUS && catalogue->index > 0)
            catalogue->index--;
        if (input == CATALOGUE_NEXT && catalogue->index + 1 < count)
            catalogue->index++;
        if (input == CATALOGUE_SELECT)
            catalogue->page = CATALOGUE_DETAIL;
        break;
    case CATALOGUE_DETAIL:
        if (input == CATALOGUE_BACK)
            catalogue->page = CATALOGUE_LIST;
        if (input == CATALOGUE_SELECT)
            catalogue->page = CATALOGUE_PLAYBACK;
        break;
    case CATALOGUE_PLAYBACK:
        if (input == CATALOGUE_BACK || input == CATALOGUE_END)
            catalogue->page = CATALOGUE_DETAIL;
        break;
    }
}
