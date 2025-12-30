# heart_rate_monitor パッケージ

## 概要

`heart_rate_monitor` は，心拍数を模したデータを ROS 2 のトピックで
やりとりするパッケージです。 
センサノードが `/heart_rate` トピックに脈拍数（BPM）を送信し，
モニタノードがその値を監視して平均値や状態を表示します。

## ノード構成

### heart_rate_sensor ノード

- 役割: 心拍センサを模して，1秒ごとに BPM を publish します。
- トピック
  - `/heart_rate` (`std_msgs/msg/Int16`)
- パラメータ
  - `base_rate` (int, デフォルト 70) 
    平均の心拍数です。
  - `noise` (int, デフォルト 5) 
    ゆらぎの大きさです。

### heart_rate_monitor ノード

- 役割: `/heart_rate` を購読し，直近の値から平均を計算して，
  低すぎる・高すぎる心拍を検出します。
- トピック
  - 購読: `/heart_rate` (`std_msgs/msg/Int16`)
- パラメータ
  - `window_size` (int, デフォルト 10) 
    平均をとるサンプル数です。

## 使い方

### ビルド

```bash
cd ~/ros2_ws
colcon build
source install/setup.bash
```

###ノードを個別に起動
####センサノード
```bash
ros2 run heart_rate_monitor heart_rate_sensor
```

####モニタノード
```bash
ros2 run heart_rate_monitor heart_rate_monitor
```

###launch で同時に起動
```bash
ros2 launch heart_rate_monitor heart_rate_system.launch.py
```

###パラメータを変更して起動する例
```bash
ros2 run heart_rate_monitor heart_rate_sensor \
  --ros-args -p base_rate:=90 -p noise:=10
```

##テスト
```bash
cd ~/ros2_ws
colcon test
colcon test-result --verbose
```

##ライセンス・著作権
SPDX-License-Identifier: BSD-3-Clause
SPDX-FileCopyrightText: 2025 保谷 幸

本パッケージは BSD-3-Clause ライセンスで公開しています。 
詳細は LICENSE ファイルを参照してください。
