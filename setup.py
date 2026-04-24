from setuptools import setup

package_name = 'tf2_demo'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    install_requires=['setuptools'],
    entry_points={
        'console_scripts': [
            'tf2_broadcaster = tf2_demo.tf2_broadcaster:main',
            'tf2_listener = tf2_demo.tf2_listener:main',
        ],
    },
)
