#!/bin/bash


set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WORKSPACE_DIR="$(cd "$SCRIPT_DIR/../../.." && pwd)"
cd "$WORKSPACE_DIR"
source /opt/ros/jazzy/setup.bash
colcon build --packages-select fake_sensor_publisher
source install/setup.bash

timeout 10s ros2 launch fake_sensor_publisher fake_sensor.launch.py > /tmp/fake_sensor_publisher.log 2>&1 || [ $? -eq 124 ]

cat /tmp/fake_sensor_publisher.log
cat /tmp/fake_sensor_publisher.log | grep 'Received temperature:'
