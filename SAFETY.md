# Safety and verification checklist

- [ ] Confirm exact ADS1260 board schematic and all supply rails.
- [ ] Verify SPI mode, command framing, register read/write and CRC behavior.
- [ ] Verify ADC reference, input range, gain and signed data decoding.
- [ ] Test ADC with a safe, isolated electrical test source.
- [ ] Validate analog front end, input protection and electrical isolation.
- [ ] No direct electrode-to-ADS1260 connection.
- [ ] No human-connected tests until the EEG front end has qualified safety review.
- [ ] Bench-test servos unloaded with current-limited supply.
- [ ] Verify mechanical travel limits and independent hardware power cutoff.
- [ ] Implement watchdog and fail-safe behavior for lost communications.
- [ ] Keep the arm away from people during prototype testing.
