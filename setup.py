from setuptools import setup, find_packages

setup(
    name='heanalytics',
    version='1.0.0',
    description='本地同态加密数据分析库 - 支持SEAL和OpenFHE',
    author='Your Name',
    author_email='your.email@example.com',
    packages=find_packages(exclude=['tests*', 'examples*']),
    python_requires='>=3.8',
    install_requires=[
        'numpy>=1.21.0',
        'typing-extensions>=4.0.0',
    ],
    extras_require={
        'seal': ['seal-python>=4.0.0'],
        'openfhe': ['openfhe-python>=1.0.0'],
        'all': ['seal-python>=4.0.0', 'openfhe-python>=1.0.0'],
    },
    include_package_data=True,
    zip_safe=False,
)
