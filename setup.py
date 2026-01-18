from setuptools import setup, find_packages

setup(
    name='pec4_projecte_complet',
    version='1.0.0',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    install_requires=[
        'pandas==2.0.3',
        'matplotlib==3.7.1',
        'scipy==1.10.1',
        'numpy==1.24.3',
    ],
    description='Paquet per a la PEC4: Anàlisi de rendiment i abandonament d’estudiants universitaris a Catalunya',
    author='Iker Marginet Ballester',
    author_email='imarginetb@uoc.edu',
    license='MIT',
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.8',
)