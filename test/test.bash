#!/bin/bash


set -e
dir=~
[ "$1" != "" ] && dir="$1"
cd $dir/ros2_ws
source /opt/ros/jazzy/setup.bash
colcon build
source install/setup.bash

timeout 10s ros2 launch fake_sensor_publisher fake_sensor.launch.py > /tmp/fake_sensor_publisher.log 2>&1 || [ $? -eq 124 ]

cat /tmp/fake_sensor_publisher.log
cat /tmp/fake_sensor_publisher.log | grep 'Received temperature:'
