# Gaussian noise FITS image generator

This is a script for generating arbitrarily large FITS images filled with Gaussian noise, suitable for testing. The method for generating images larger than the available memory is taken from [the AstroPy documentation](https://docs.astropy.org/en/stable/generated/examples/io/skip_create-large-fits.html). This version has been adapted from the [idia-astro/image-generator](https://github.com/idia-astro/image-generator). We added the option to include smaller FITS images within the larger image.

Various additional options are provided, for example for adding different distributions of NAN and INF pixels. Not all of these options are fully compatible with the option to restrict memory usage.

## Requirements

Python 3, numpy, astropy.

## Installation

This is a single-file script. Copy or symlink it into your path.

## Usage

Type `make_image.py -h` for a list of options.

The 128 GB datacube used for the analysis made in the article was created with the following command:

```python make_image.py 4000 4000 2000 --insert-cubes HCG90_freq.fits HCG91.fits bigM81.fits hcg16_line60_masked.image_vopt.fits nan_1055_1083_120.fits NGC2997_CUBE.FITS --header header.txt -o generated_image.fits
```

We include two additional FITS files that could be used with this command. The rest are to large to upload. However, any cube should be valid in order to complete and reproduce the tests.

## Files

- header.txt: A sample FITS header to use for the generated images.

- make_image.py: The script for generating the images.

- HCG16.fits: A small FITS image to be inserted into the generated image.

- HCG91.fits: A small FITS image to be inserted into the generated image.

