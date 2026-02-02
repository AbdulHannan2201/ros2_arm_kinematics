from setuptools import setup

package_name = 'planer_arm'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/arm_launch.py']),
        ('share/' + package_name + '/config', ['config/arm.YAML']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='hannan',
    maintainer_email='abdulhannan220105@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'joint_state_publisher = planer_arm.joint_state_pub:main',
            'fk_solver = planer_arm.fk_solver:main'
        ],
    },
)
