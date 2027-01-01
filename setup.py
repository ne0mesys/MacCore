#!/usr/bin/env python3

from setuptools import setup, find_packages

setup(
    name="maccore",
    version="1.0.0",
    description="MAC address changer CLI for Linux and Windows",
    author="ne0mesys",
    license="MIT",
    python_requires=">=3.8",
    packages=find_packages(include=["mac_core", "mac_core.*"]),
    package_data={"mac_core": ["data/*.json"]},
    include_package_data=True,
    entry_points={
        "console_scripts": [
            "maccore=mac_core.main:main",
        ],
    },
    install_requires=[],
)
