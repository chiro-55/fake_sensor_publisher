from glob import glob
import os

from setuptools import find_packages, setup

package_name = 'fake_sensor_publisher'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Chihiro Watanabe',
    maintainer_email='s25c1130uh@chibatech.ac.jp',
    description='A simple fake temperature sensor publisher',
    license='BSD-3-Clause',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'fake_sensor_node = fake_sensor_publisher.sensor_node:main',
            'temperature_subscriber = fake_sensor_publisher.temperature_subscriber:main',
        ],
    },
)
