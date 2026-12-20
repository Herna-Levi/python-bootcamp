# TODO: Import pytest and apply_discount
import pytest
from discount import apply_discount


# TODO: test_twenty_percent: 20% off 500 is 400
def test_twenty_percent():
   assert apply_discount(500, 20) == 400

# TODO: test_no_discount: 0% off 500 is still 500
def test_no_discount():
   assert apply_discount(500, 0) == 500

# TODO: test_percent_too_high: 150% raises ValueError
def test_percent_too_high():
  with pytest.raises(ValueError):
     apply_discount(0, 150)