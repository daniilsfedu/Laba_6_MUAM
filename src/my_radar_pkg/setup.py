from setuptools import find_packages, setup

package_name = 'my_radar_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='daniil',
    maintainer_email='daniilmva9@inbox.ru',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'radar_publisher = my_radar_pkg.radar_publisher:main',
            'radar_subscriber = my_radar_pkg.radar_subscriber:main',
        ],
    },
)
