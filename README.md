# CARTA3D

Repository with the code to reproduce the results of the article "Towards the exploration of astrophysical datacubes through volumetric rendering within CARTA", which presents a 3D rendering widget within the [Cube Analysis and Rendering Tool for Astronomy](https://cartavis.org/) and the analysis of the widget's performance. Notice that the widget is a prototype and is not part of a public CARTA release.

## Requirements

Install CARTA source from branch `ixaka/render3d`, use tag `render3d-v0.1` to be safe: [Frontend](https://github.com/CARTAvis/carta-frontend/tree/render3d-v0.1) and [backend](https://github.com/CARTAvis/carta-backend/tree/render3d-v0.1).

Install Playwright for JavaScript (Even though our tests are for JavaScript they are easy to translate to Python).

Install environment from `requirements.txt` or `environment.yml`.

## Usage

The Python files in the "code" folder are used to monitor the performance of the frontend and backend processes. The Jupyter notebooks are used to generate plots from the results.

image-generator is used to produce FITS images with Gaussian noise and to insert smaller FITS images into the larger image. The README is included in the "image-generator" folder.

An example test is given in the "tests" folder. Others can be created with create_pw_tests.py in the "code" folder.

Some results are included in the "results" folder, which can be used to generate some of the plots in the "figures" folder. The rest of the results are too large to upload. However, they can be reproduced with the code in this repository.

All figures present in the article can be reproduced with the code in this repository. The figures are included in the "figures" folder.
