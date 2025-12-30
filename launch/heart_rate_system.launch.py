# SPDX-FileCopyrightText: 2025 保谷 幸
# SPDX-License-Identifier: BSD-3-Clause

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription(
        [
            Node(
                package="heart_rate_monitor",
                executable="heart_rate_sensor",
                name="heart_rate_sensor",
                output="screen",
            ),
            Node(
                package="heart_rate_monitor",
                executable="heart_rate_monitor",
                name="heart_rate_monitor",
                output="screen",
            ),
        ]
    )
