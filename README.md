# fake_sensor_publisher

![test](https://github.com/chiro-55/fake_sensor_publisher/actions/workflows/test.yml/badge.svg)

## 概要
- ROS２を使用した疑似温度センサのPublisherとSubscriberを実装したパッケージです。
- Publisherは設定された温度範囲内でランダムな温度データを生成し、`temperature` トピックに配信します。
- Subscriberは `temperature` トピックを購読し、受信した温度データを表示します。

## テスト環境

- ROS 2 Jazzy
- Ubuntu 24.04
- Python 3

## 機能

### Publisher（fake_sensor_node）

- 設定された最低温度と最高温度の範囲内で、ランダムな温度データを生成する。
- 生成した温度データを `temperature` トピックに配信する。
- 設定された配信間隔で温度データを配信する。
- パラメータ変更時に、温度範囲や配信間隔が正しい値か検証する。
- 配信間隔の変更を実行中に反映する。

### Subscriber（temperature_subscriber）

- `temperature` トピックを購読する。
- 受信した温度データを小数点以下1桁で表示する。

### Launch

- PublisherとSubscriberを同時に起動する。
- Publisherの初期パラメータを設定する。

## ビルド方法

- ROS２ワークスペースのルートディレクトリで以下のコマンドを実行します。

```
$ cd ~/ros2_ws
$ colcon build --packages-select fake_sensor_publisher
$ source install/setup.bash
```

## 起動方法

### Publisherの起動

```
$ ros2 run fake_sensor_publisher fake_sensor_node
```

### Subscriberの起動

- 別のターミナルで以下を実行します。

```
$ ros2 run fake_sensor_publisher temperature_subscriber
```

### Launchファイルによる同時起動

```
$ ros2 launch fake_sensor_publisher fake_sensor.launch.py
```

## パラメータ

- Publisherでは、以下のパラメータを設定できます。

| パラメータ名 | 初期値 | 説明 |
|---|---:|---|
| `min_temperature` | 20.0 | 生成する温度の最低値（℃） |
| `max_temperature` | 30.0 | 生成する温度の最高値（℃） |
| `publish_interval` | 1.0 | 温度データの配信間隔（秒） |

### パラメータの変更

- 実行中のPublisherに対して、以下のコマンドでパラメータを変更できます。

```
$ ros2 param set /fake_sensor_node min_temperature 15.0
$ ros2 param set /fake_sensor_node max_temperature 35.0
$ ros2 param set /fake_sensor_node publish_interval 2.0
```

- 最低温度が最高温度以上の場合や、配信間隔が0以下の場合は、パラメータの変更を拒否します。

### Launch時のパラメータ設定

- LaunchファイルからPublisherの初期パラメータを以下のように設定しています。

| パラメータ名 | Launch時の設定値 |
|---|---:|
| `min_temperature` | 15.0 |
| `max_temperature` | 35.0 |
| `publish_interval` | 2.0 |

## ライセンス

- このパッケージは BSD-3-Clause ライセンスのもとで公開されています。
- 詳細は `LICENSE` ファイルを参照してください。
- © 2026 Chihiro Watanabe
