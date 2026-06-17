import piwars_bot_display
from unittest import TestCase
from unittest.mock import Mock, patch

class TestLedsPhysical(TestCase):
    """Tests for the LED Physical output for PiWarsDisplay module"""
    def make_patch(self, patch_name, *args, **kwargs):
        _p = patch(patch_name, *args, **kwargs)
        self.addCleanup(_p.stop)
        return _p.start()

    def setUp(self):
        self.ws2801_mock = self.make_patch('piwars_bot_display.Adafruit_WS2801', Mock())
        self.spi_mock = self.make_patch('piwars_bot_display.SPI', Mock())
        self.gpio_mock = self.make_patch('piwars_bot_display.GPIO', Mock())

    def default_runner(self):
        sut = piwars_bot_display.LedsPhysical()
        return sut
    
    def test_it_should_initialise_pixels(self):
        # Setup
        # Test
        sut = self.default_runner()
        # Assert
        self.ws2801_mock.WS2801Pixels.assert_called_with(
            12,
            spi=self.spi_mock.SpiDev.return_value,
            gpio=self.gpio_mock
        )
        self.assertEqual(sut.front_panel,
            [
                piwars_bot_display.LedsPhysical.black,
                piwars_bot_display.LedsPhysical.black,
                piwars_bot_display.LedsPhysical.black,
                piwars_bot_display.LedsPhysical.black,
                piwars_bot_display.LedsPhysical.black,
                piwars_bot_display.LedsPhysical.black
            ]
        )
    
