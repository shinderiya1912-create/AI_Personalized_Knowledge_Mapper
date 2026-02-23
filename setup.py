from setuptools import setup,find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="Personalized Knowledge Mapping AGENT",
    version="0.1",
    author="Riya-Shinde",
    packages=find_packages(),
    install_requires = requirements,
)