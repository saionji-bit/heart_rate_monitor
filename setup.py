from setuptools import find_packages, setup

package_name = 'heart_rate_monitor'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', [
            'launch/heart_rate_system.launch.py'
        ]),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='yu1313',
    maintainer_email='saionji@yuki.com',
    description='Heart rate monitor ROS 2 package',
    license='BSD-3-Clause',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'heart_rate_sensor = heart_rate_monitor.heart_rate_sensor:main',
            'heart_rate_monitor = heart_rate_monitor.heart_rate_monitor:main',
        ],
    },
)
