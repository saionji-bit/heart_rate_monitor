#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2025 保谷 幸
# SPDX-License-Identifier: BSD-3-Clause

"""Subscriber node that monitors heart rate values."""

from typing import List

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int16


class HeartRateMonitor(Node):
    """Node that monitors heart rate and prints average and status."""

    def __init__(self) -> None:
        """Initialize subscriber and buffer."""
        super().__init__("heart_rate_monitor")

        self.subscription = self.create_subscription(
            Int16,
            "heart_rate",
            self.callback,
            10,
        )

        self.declare_parameter("window_size", 10)
        self.window: List[int] = []

    def callback(self, msg: Int16) -> None:
        """Update buffer, compute moving average, and log status."""
        window_size = int(self.get_parameter("window_size").value)

        self.window.append(int(msg.data))
        if len(self.window) > window_size:
            self.window.pop(0)

        avg = sum(self.window) / len(self.window)

        status = "normal"
        if avg < 50:
            status = "low"
        elif avg > 120:
            status = "high"

        self.get_logger().info(
            f"BPM: {msg.data} (avg={avg:.1f}) status={status}"
        )


def main(args=None) -> None:
    """Run the heart rate monitor node."""
    rclpy.init(args=args)
    node = HeartRateMonitor()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
