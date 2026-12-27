/* SD-only model. The caller serializes operations and drains both output
 * paths before reusing the one file buffer. No internal look is compiled in. */
#ifndef MPD_CARD_H
#define MPD_CARD_H
#include "../firmware/sd/m9l_validate.h"
typedef struct {
    _Alignas(4) uint8_t file[M9L_READ_LIMIT];
    unsigned users, published;
    int ready;
} Card;
typedef struct { const uint8_t *table; unsigned pending; } Shot;
enum { JPEG_PATH=1, THUMB_PATH=2 };
enum CardStatus { OFF, ON, BUSY };
typedef int (*ReadRoot)(void *, const char *, uint8_t *, size_t);
enum CardStatus mount_card(Card *, ReadRoot, void *);
void remove_card(Card *);
int start_shot(Card *, Shot *, int);
int finish_path(Card *, Shot *, unsigned);
#endif
