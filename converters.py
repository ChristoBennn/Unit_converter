# converters.py
# This file handles the mathematical logic for the unit conversions.

# All length values are stored relative to 1 meter
LENGTH_TO_METER = {
    "Meter":      1.0,
    "Kilometer":  1000.0,
    "Centimeter": 0.01,
    "Millimeter": 0.001,
    "Mile":       1609.344,
    "Yard":       0.9144,
    "Foot":       0.3048,
    "Inch":       0.0254,
}

# All weight values are stored relative to 1 kilogram
WEIGHT_TO_KG = {
    "Kilogram":  1.0,
    "Gram":      0.001,
    "Milligram": 0.000001,
    "Pound":     0.453592,
    "Ounce":     0.0283495,
    "Ton":       1000.0,
}

# Temperature units that require formulas
TEMPERATURE_UNITS = ["Celsius", "Fahrenheit", "Kelvin"]


def convert_length(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a length value from one unit to another via meters."""
    in_meters = value * LENGTH_TO_METER[from_unit]
    return in_meters / LENGTH_TO_METER[to_unit]


def convert_weight(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a weight value from one unit to another via kilograms."""
    in_kg = value * WEIGHT_TO_KG[from_unit]
    return in_kg / WEIGHT_TO_KG[to_unit]


def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a temperature value between Celsius, Fahrenheit, and Kelvin."""
    # Step 1: Convert everything to Celsius first
    if from_unit == "Celsius":
        celsius = value
    elif from_unit == "Fahrenheit":
        celsius = (value - 32) * 5 / 9
    elif from_unit == "Kelvin":
        celsius = value - 273.15
    else:
        celsius = value

    # Step 2: Convert from Celsius to the target unit
    if to_unit == "Celsius":
        return celsius
    elif to_unit == "Fahrenheit":
        return (celsius * 9 / 5) + 32
    elif to_unit == "Kelvin":
        return celsius + 273.15
    
    return celsius
