# fake_sensor_publisher

## 概要

ROS2を使用した疑似温度センサのPublisherとSubscriberを実装したパッケージです。
Publisherは設定された温度範囲内でランダムな温度データを生成し、`temperature` トピックに配信します。
Subscriberは `temperature` トピックを購読し、受信した温度データを表示します。

## 動作環境

- ROS 2 Jazzy
- Ubuntu 24.04
- Python 3
