#include "card.h"
#include <limits.h>
#include <string.h>
/* CRC identifies catalogue entries for accidental error checking only.
 * Trust decisions and exact SHA-256 comparison belong to the host. */
static int known(const uint8_t *b) {
    static const struct {char name[32]; uint32_t crc;} cat[] = {
        {"Amber Negative",0x438c8eb0u},{"CCD Classic",0x0f6d59fau},
        {"Cinema 250",0x82804c44u},{"Forest Chrome",0x6a6f60b7u},
        {"Portrait 160",0xa49f71a1u},{"Tokyo Night",0xe63d36e9u},
        {"Tungsten 500",0x259bfd84u}
    };
    const uint8_t *p=b+M9L_FILE_BYTES-4;
    uint32_t v=p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24);
    for(unsigned i=0;i<sizeof cat/sizeof cat[0];i++)
        if(cat[i].crc==v && !memcmp(b+32,cat[i].name,32))return 1;
    return 0;
}
void remove_card(Card *c) { c->ready=0; }
enum CardStatus mount_card(Card *c, ReadRoot read_root, void *ctx) {
    remove_card(c);
    if(c->users) return BUSY;
    if(c->published)return OFF;
    if(!read_root)return OFF;
    int n=read_root(ctx,"M9LOOK.M9L",c->file,sizeof c->file);
    size_t off=0;
    if(n!=(int)M9L_FILE_BYTES || m9l_validate(c->file,(size_t)n,&off)!=M9L_OK ||
        off!=M9L_HEADER_BYTES || !known(c->file))return OFF;
    c->ready=1; c->published=1;
    return ON;
}
int start_shot(Card *c, Shot *s, int enable) {
    if(s->pending || c->users==UINT_MAX)return 0;
    s->pending=JPEG_PATH|THUMB_PATH;
    s->table=(enable && c->ready)?c->file+M9L_HEADER_BYTES:NULL;
    if(s->table)c->users++;
    return 1;
}
int finish_path(Card *c, Shot *s, unsigned path) {
    if((path!=JPEG_PATH && path!=THUMB_PATH) || !(s->pending&path))return 0;
    if(s->table && (s->table!=c->file+M9L_HEADER_BYTES || !c->users))return 0;
    s->pending&=~path;
    if(!s->pending && s->table){c->users--;s->table=NULL;}
    return 1;
}
