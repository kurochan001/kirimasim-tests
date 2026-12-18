/* Enable VPI for the DPI import without registering any callbacks. */
#ifdef __cplusplus
extern "C" {
#endif
void (*vlog_startup_routines[])(void) = {0};
#ifdef __cplusplus
}
#endif
