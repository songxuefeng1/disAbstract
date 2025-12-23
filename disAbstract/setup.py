from setuptools import setup, find_packages

setup(
    name="disAbstract",
    version="0.1.0",
    author="Your Name",  # 作者名可保留也可删除
    description="Unfold nested Python functions to specified abstraction levels",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/songxuefeng1/disAbstract",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        "astor>=0.8.1",
        "black>=23.0.0",
    ],
)