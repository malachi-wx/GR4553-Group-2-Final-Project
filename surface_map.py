# Surface Dewpoint Map
import pygrib
import cartopy.feature as cf
import cartopy.crs as ccrs
import matplotlib.pyplot as plt
import numpy as np
import cartopy


# Open GRIB file
gfs = pygrib.open('data/gfs.0p25.2023032418.f000.grib2')


# Dewpoint
surface_dewpoint = gfs[582]

surface_dewpoint_values = surface_dewpoint.values
surface_dewpoint_F = (9/5 * (surface_dewpoint_values - 273.15)) + 32


# Mean Sea Level Pressure
mslp = gfs[1]

mslp_values = mslp.values / 100
lats, lons = surface_dewpoint.latlons()


# Plot Map
plt.figure(figsize=(8,8))

proj = ccrs.LambertConformal(central_longitude=-96., central_latitude=30., standard_parallels=(20.,20.))

ax = plt.axes(projection=proj)
ax.set_extent([-110., -70., 22., 45.])

ax.add_feature(cf.LAND, color='antiquewhite')
ax.add_feature(cf.OCEAN, color='aliceblue')
ax.add_feature(cf.COASTLINE, edgecolor='lightgray')
ax.add_feature(cf.STATES, edgecolor='lightgray')
ax.add_feature(cf.BORDERS, edgecolor='lightgray')
ax.add_feature(cf.LAKES, color='aliceblue')


# Latitude and Longitude Grid
gl = ax.gridlines(crs=ccrs.PlateCarree(), draw_labels=True, linewidth=1,color='gray', alpha=0.5, linestyle='--')

gl.top_labels = False
gl.right_labels = False


# Dewpoint shading
levels = np.linspace(40, 75, 8)
dewpoint_plot = plt.contourf(lons, lats,surface_dewpoint_F, levels=levels, cmap='YlGn', transform=ccrs.PlateCarree())

# Pressure contours
pressure_levels = np.arange(980, 1030, 4)

pressure_plot = plt.contour(lons, lats, mslp_values, levels=pressure_levels, colors='black', linewidths=1, transform=ccrs.PlateCarree())

plt.clabel(pressure_plot, fontsize=8)
# Colorbar
cbar = plt.colorbar(dewpoint_plot, orientation='horizontal', pad=0.05)
cbar.set_label('Dewpoint Temperature (F)')

plt.title('Surface Dewpoint and MSLP \n 1800 UTC 24 March 2023')
plt.savefig('figures/surface_dewpoint_pressure.png', dpi=300, bbox_inches='tight')
plt.show()