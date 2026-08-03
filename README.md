# CARTA3D

Repository with the code to reproduce the results of the article "Towards the exploration of astrophysical datacubes through volumetric rendering within CARTA", which presents a 3D rendering widget within [CARTA](https://cartavis.org/) and the analysis of its performance. Notice that the widget that is being tested is a prototype and is not part of the official CARTA release.

## Requirements

Install CARTA source from branch `ixaka/render3d`: [Frontend](https://github.com/CARTAvis/carta-frontend/tree/ixaka/render3d) and [backend](https://github.com/CARTAvis/carta-backend/tree/ixaka/render3d).

Install Playwright for JavaScript (Even though our tests are for JavaScript they are easy to translate to Python).

Install environment from `requirements.txt` or `environment.yml`.

## Usage

The Python files in the "code" folder are used to monitor the performance of the frontend and backend processes. The Jupyter notebooks are used to generate plots from the results.

image-generator is used to produce FITS images with Gaussian noise and to insert smaller FITS images into the larger image. The README is included in the "image-generator" folder.

An example test is given in the "tests" folder. Others can be created with create_pw_tests.py in the "code" folder.

Some results are included in the "results" folder, which can be used to generate some of the plots in the "figures" folder. The rest of the results are too large to upload. However, they can be reproduced with the code in this repository.

All figures present in the article can be reproduced with the code in this repository. The figures are included in the "figures" folder.
