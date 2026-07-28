"""Minimal checks for the Pizza Time skin. Run: python test_pizza.py"""
import os
import tempfile

from promptly import pizza_asset_path


def test_fallback_to_green_when_variant_missing():
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, "pizza-green.png"), "w").close()
        # red/yellow poses absent -> fall back to the green pose
        assert pizza_asset_path("red", d).endswith("pizza-green.png")
        assert pizza_asset_path("yellow", d).endswith("pizza-green.png")
        # variant present -> use it
        open(os.path.join(d, "pizza-red.png"), "w").close()
        assert pizza_asset_path("red", d).endswith("pizza-red.png")


if __name__ == "__main__":
    test_fallback_to_green_when_variant_missing()
    print("ok")
