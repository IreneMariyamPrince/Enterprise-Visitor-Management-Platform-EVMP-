from setuptools import setup, find_packages

import os
requirements = []
if os.path.exists("requirements.txt"):
    with open("requirements.txt") as f:
        requirements = f.read().strip().split("\n")

setup(
	name="evmp",
	version="0.0.1",
	description="Enterprise Visitor Management Platform",
	author="Irene",
	author_email="irenemariyamprince@gmail.com",
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=requirements
)
