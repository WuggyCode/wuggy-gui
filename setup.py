import setuptools

with open("README.md", "r") as fh:
    long_description = fh.read()

setuptools.setup(
    name="wuggy-gui",
    version="1.0.0",
    author="Emmanuel Keuleers",
    author_email="E.A.Keuleers@tilburguniversity.edu",
    description="Desktop GUI for the Wuggy pseudoword generator",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/WuggyCode/wuggy-gui",
    packages=setuptools.find_packages(),
    install_requires=[
        "wuggy >= 1.1.2",
        "flask >= 2.0",
        "pywebview >= 4.0",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
)
