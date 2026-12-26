/* Original M Private Darkroom research; host/reference C parser.
 * It is NOT Blackfin-integrated firmware. No allocation, no file writes. */
#ifndef M9L_VALIDATE_H
#define M9L_VALIDATE_H
#include <stddef.h>
#include <stdint.h>
#define M9L_HEADER_BYTES 64u
#define M9L_PAYLOAD_BYTES 6084u
#define M9L_FILE_BYTES 6152u
#define M9L_READ_LIMIT 6153u
enum m9l_result { M9L_OK = 0, M9L_LENGTH, M9L_HEADER, M9L_NAME, M9L_CRC, M9L_WORD };
/* Result is payload offset 64 only on success. A failed validation leaves
 * *payload_offset zero. No pointer may be published before success.
 * Caller must keep the whole validated buffer immutable while in use. */
int m9l_validate(const uint8_t *data, size_t length, size_t *payload_offset);
#endif
