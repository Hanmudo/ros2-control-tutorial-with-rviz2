from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'hexapod_robot_description'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
        (os.path.join('share', package_name, 'urdf'), glob('urdf/*')),
        (os.path.join('share', package_name, 'meshes', 'phantomX'), glob('meshes/phantomX/*.stl')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Ricky van Rijn',
    maintainer_email='rickyvanrijn@gmail.com',
    description='Package to display urdf files in rviz2',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
        ],
    },
)
