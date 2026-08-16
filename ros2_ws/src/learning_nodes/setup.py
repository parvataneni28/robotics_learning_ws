from setuptools import find_packages, setup

package_name = "learning_nodes"

setup(
    name=package_name,
    version="0.0.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="harsha",
    maintainer_email="harsha@todo.todo",
    description="TODO: Package description",
    license="TODO: License declaration",
    extras_require={
        "test": [
            "pytest",
        ],
    },
    entry_points={
        "console_scripts": [
            "publisher = learning_nodes.publisher_node:main",
            'subscriber = learning_nodes.subscriber_node:main',
            'add_server = learning_nodes.service_server:main',
            'add_client = learning_nodes.service_client:main',
            'fibonacci_server = learning_nodes.action_server:main',
        ],
    },
)
