from setuptools import setup, find_packages

setup(
    name="medibot",
    version="0.1.0",
    description="MEDIBOT package",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.8",
)
