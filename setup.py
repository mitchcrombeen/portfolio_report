"""Packaging for the portfolio_report command-line tool."""
from setuptools import find_packages, setup

setup(
    name='portfolio_report',
    version='0.1.0',
    packages=find_packages(exclude=['tests*']),
    install_requires=['requests>=2'],
    entry_points={
        'console_scripts': [
            'portfolio_report=portfolio_report.cli:main',
        ],
    },
)
