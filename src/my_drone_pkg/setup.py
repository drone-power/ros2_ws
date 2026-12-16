from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'my_drone_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')), 
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='dry',
    maintainer_email='dronepower@yandex.ru',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'plant_node = my_drone_pkg.plant_node:main',
            'sensor_node = my_drone_pkg.sensor_node:main',
            'pid_node = my_drone_pkg.pid_node:main',
            'logger_node = my_drone_pkg.logger_node:main',
        ],
    },
)
