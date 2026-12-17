"""
ADS1260 driver scaffold for NEUROARM X.

WARNING:
This is NOT a validated ADS1260 driver. Confirm the exact breakout schematic,
logic voltage, supplies, SPI mode/timing, command framing, register map and
reference configuration against the current TI datasheet before use.

No electrode connection or human testing is supported by this scaffold.
"""
import spidev


class ADS1260:
    def __init__(self, bus=0, device=0, speed_hz=100_000, spi_mode=1):
        self.spi = spidev.SpiDev()
        self.spi.open(bus, device)
        self.spi.max_speed_hz = speed_hz
        self.spi.mode = spi_mode
        self.spi.bits_per_word = 8

    def transfer(self, data):
        return self.spi.xfer2(list(data))

    def reset(self):
        # Verify the exact RESET command and timing in the ADS1260 datasheet
        # before enabling this operation on real hardware.
        raise NotImplementedError(
            "Implement and verify ADS1260 command framing for your board."
        )

    def read_register(self, address):
        # The earlier three-byte example was incomplete. Do not use it.
        raise NotImplementedError(
            "Implement the datasheet-correct register read sequence, "
            "including required byte count and CRC configuration."
        )

    def read_conversion(self):
        raise NotImplementedError(
            "Implement verified DRDY handling, data framing, status/CRC "
            "handling and signed conversion decoding."
        )

    def close(self):
        self.spi.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self.close()
