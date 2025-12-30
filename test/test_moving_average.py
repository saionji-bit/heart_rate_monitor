# SPDX-FileCopyrightText: 2025 保谷 幸
# SPDX-License-Identifier: BSD-3-Clause

"""Tests for the moving_average helper function."""


def moving_average(values, window_size):
    """Compute a simple moving average."""
    values = list(values)
    if len(values) == 0:
        return 0.0
    if len(values) <= window_size:
        return sum(values) / len(values)
    return sum(values[-window_size:]) / window_size


def test_moving_average_basic():
    """Test that a simple average is computed correctly."""
    assert moving_average([60, 70, 80], 3) == 70.0


def test_moving_average_window():
    """Test that the window size affects the result."""
    assert moving_average([60, 70, 80, 90], 2) == 85.0
