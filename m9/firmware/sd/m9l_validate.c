#include "m9l_validate.h"
#define MASK ((63u << 22) | (127u << 11) | 127u)
static uint32_t u32(const uint8_t *p) {
    return (uint32_t)p[0] | ((uint32_t)p[1]<<8) | ((uint32_t)p[2]<<16) | ((uint32_t)p[3]<<24);
}
static int alnum8(uint8_t c) {
    return (c >= 'A' && c <= 'Z') || (c >= 'a' && c <= 'z') || (c >= '0' && c <= '9');
}
static int namechar(uint8_t c) {
    return alnum8(c) || c==' ' || c=='_' || c=='+' || c=='.' || c=='-';
}
static uint32_t crc_raw(const uint8_t *p, size_t n) {
    uint32_t v=0;
    while (n--) {
        v ^= *p++;
        for (unsigned i=0; i<8; i++) v=(v>>1)^((0u-(v&1u))&0xedb88320u);
    }
    return v;
}
int m9l_validate(const uint8_t *data, size_t length, size_t *payload_offset) {
    size_t i;
    if (payload_offset) *payload_offset = 0;
    if (!data || length != M9L_FILE_BYTES) return M9L_LENGTH;
    if (u32(data)!=0x314c394du || u32(data+4)!=1u || u32(data+8)!=M9L_HEADER_BYTES
        || u32(data+12)!=M9L_PAYLOAD_BYTES || u32(data+16)!=1u
        || u32(data+20)!=1u || u32(data+24)!=0u || u32(data+28)!=0u) return M9L_HEADER;
    if (!alnum8(data[32])) return M9L_NAME;
    for (i=32; i<64 && data[i]; i++) {
        if (!namechar(data[i])) return M9L_NAME;
    }
    if (i==64) return M9L_NAME;
    while (i<64) {
        if (data[i++]) return M9L_NAME;
    }
    if (crc_raw(data,length)!=0u) return M9L_CRC;
    for (i=M9L_HEADER_BYTES; i<M9L_HEADER_BYTES+M9L_PAYLOAD_BYTES; i+=4) {
        if (u32(data+i)&~MASK) return M9L_WORD;
    }
    if (payload_offset) *payload_offset=M9L_HEADER_BYTES;
    return M9L_OK;
}
