#ifndef REVIVAL_CATALOGUE_H
#define REVIVAL_CATALOGUE_H

typedef enum {
    CATALOGUE_LIST,
    CATALOGUE_DETAIL,
    CATALOGUE_PLAYBACK
} CataloguePage;

typedef enum {
    CATALOGUE_PREVIOUS,
    CATALOGUE_NEXT,
    CATALOGUE_SELECT,
    CATALOGUE_BACK,
    CATALOGUE_END
} CatalogueInput;

typedef struct {
    const char *title;
    const char *thumbnail;
    const char *media;
} CatalogueSample;

typedef struct {
    CataloguePage page;
    unsigned int index;
} Catalogue;

const CatalogueSample *catalogue_current(const Catalogue *catalogue);
void catalogue_handle(Catalogue *catalogue, CatalogueInput input);

#endif
