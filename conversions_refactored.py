# conversions_refactored.py

class ConversionNotPossible(Exception):
    pass

def convert(fromUnit, toUnit, value):
    fromUnit = fromUnit.lower()
    toUnit = toUnit.lower()

    # Conversion factors
    temperature_units = ["celsius", "fahrenheit", "kelvin"]
    distance_units = ["miles", "yards", "meters"]

    if fromUnit == toUnit:
        return float(value)

    # Temperature conversions
    if fromUnit in temperature_units and toUnit in temperature_units:
        if fromUnit == "celsius":
            if toUnit == "kelvin":
                return value + 273.15
            elif toUnit == "fahrenheit":
                return (value * 9/5) + 32
        elif fromUnit == "fahrenheit":
            if toUnit == "celsius":
                return (value - 32) * 5/9
            elif toUnit == "kelvin":
                return (value - 32) * 5/9 + 273.15
        elif fromUnit == "kelvin":
            if toUnit == "celsius":
                return value - 273.15
            elif toUnit == "fahrenheit":
                return (value - 273.15) * 9/5 + 32

    # Distance conversions
    if fromUnit in distance_units and toUnit in distance_units:
        # Convert everything to meters first
        to_meters = {
            "miles": 1609.34,
            "yards": 0.9144,
            "meters": 1.0
        }

        meters_value = value * to_meters[fromUnit]
        result = meters_value / to_meters[toUnit]
        return result

    raise ConversionNotPossible(f"Cannot convert from {fromUnit} to {toUnit}")
