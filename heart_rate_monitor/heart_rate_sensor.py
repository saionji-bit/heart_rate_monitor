#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2025 保谷 幸
# SPDX-License-Identifier: BSD-3-Clause

"""Publisher node that simulates a heart rate sensor."""

import random

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int16


class HeartRateSensor(Node):
    """Node that publishes simulated heart rate values."""

    def __init__(self) -> None:
        """Initialize publisher and timer."""
        super().__init__("heart_rate_sensor")

        # /heart_rate に Int16 型で publish
        self.publisher_ = self.create_publisher(Int16, "heart_rate", 10)

        # パラメータ (引数の代わりに ROS でよく使う)
        self.declare_parameter("base_rate", 70)  # 平均心拍
        self.declare_parameter("noise", 5)       # ゆらぎの大きさ

        # 1秒ごとに timer_callback を呼ぶ
        self.timer = self.create_timer(1.0, self.timer_callback)

    def timer_callback(self) -> None:
        """Publish a random heart rate around base_rate."""
        base_rate = int(self.get_parameter("base_rate").value)
        noise = int(self.get_parameter("noise").value)

        bpm = base_rate + random.randint(-noise, noise)

        msg = Int16()
        msg.data = bpm
        self.publisher_.publish(msg)

        self.get_logger().info(f"Publish heart rate: {bpm} bpm")


def main(args=None) -> None:
    """Run the heart rate sensor node."""
    rclpy.init(args=args)
    node = HeartRateSensor()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
