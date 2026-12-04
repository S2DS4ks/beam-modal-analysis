"""Solve the first six dimensionless clamped-free Euler–Bernoulli roots."""
import math


def characteristic(value):
    # Scaled cosh(value) * cos(value) + 1, with the same zeros.
    return math.cos(value) + 1 / math.cosh(value)


def root(mode):
    center = (mode - 0.5) * math.pi
    low, high = center - math.pi / 4, center + math.pi / 4
    low_value = characteristic(low)
    if low_value * characteristic(high) >= 0:
        raise ValueError("Root is not bracketed.")
    for _ in range(48):
        mid = (low + high) / 2
        if characteristic(mid) * low_value > 0:
            low = mid
        else:
            high = mid
    return (low + high) / 2


def main():
    modes = [root(index) for index in range(1, 7)]
    assert abs(modes[0] - 1.8751040687) < 1e-9
    assert all(abs(characteristic(value)) < 1e-12 for value in modes)
    print("mode,dimensionless_wavenumber,dimensionless_angular_frequency")
    for mode, value in enumerate(modes, 1):
        print(f"{mode},{value:.10f},{value**2:.10f}")


if __name__ == "__main__":
    main()

