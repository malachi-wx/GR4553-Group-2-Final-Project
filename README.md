# GR4553 Group 2 Final Project

This repository contains the code and figures for Group 2’s final project for GR 4553: Computer Methods in Meteorology at Mississippi State University.

The project analyzes the March 24–25, 2023 severe weather event in Mississippi using GFS model output, NEXRAD Level II radar data, and observed sounding data. Included are upper-air maps, a surface map, radar imagery, meteograms, and soundings.

## CONTRIBUTORS

- Jacob Kasitz
- Malachi Magee
- Emily Rocus

## FILES

- `upper_air.py`  
  Creates 300 mb, 500 mb, and 850 mb upper-air maps using GFS model data.

- `surface_map.py`  
  Creates a surface dewpoint and mean sea level pressure map using GFS model data.

- `radar.py`  
  Generates KDGX radar reflectivity, correlation coefficient, and velocity plots.

- `finalmeteograms.py`  
  Creates meteograms for Rolling Fork, Mississippi using GFS forecast data.

- `soundings.py`  
  Retrieves observed sounding data for JAN at 12Z March 24 and 00Z March 25, 2023, and then creates sounding plots using SounderPy.

## DATA

GFS Data:
https://tds.gdex.ucar.edu/thredds/catalog/files/g/d084001/catalog.html

NEXRAD Level II Radar Data:
https://tds-nexrad.scigw.unidata.ucar.edu/thredds/catalog/nexrad/level2/S3/catalog.html

Raw GFS datasets are not included in this repository due to GitHub file size limitations.