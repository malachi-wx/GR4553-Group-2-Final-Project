import cartopy.crs as ccrs
import cartopy.feature as cfeature
import matplotlib.pyplot as plt
import numpy as np

from metpy.calc import azimuth_range_to_lat_lon
from metpy.io import Level2File
from metpy.plots import USCOUNTIES
from metpy.units import units


# Open the Level 2 file

f = Level2File('data/KDGX20230325_010651_V06')


# Reflectivity and RHO sweep
sweep = 0

# Get azimuth angle for each ray
az = np.array([ray[0].az_angle for ray in f.sweeps[sweep]])

diff = np.diff(az)
crossed = diff < -180
diff[crossed] += 360.0
avg_spacing = diff.mean()

az = (az[:-1] + az[1:]) / 2.0
az[crossed] += 180.0
az = np.concatenate(([az[0] - avg_spacing], az, [az[-1] + avg_spacing]))
az = units.Quantity(az, 'degrees')

cent_lon = f.sweeps[0][0][1].lon
cent_lat = f.sweeps[0][0][1].lat

crs = ccrs.LambertConformal(central_longitude=cent_lon, central_latitude=cent_lat)


# Reflectivity
ref_hdr = f.sweeps[sweep][0][4][b'REF'][0]
ref_range = (np.arange(ref_hdr.num_gates + 1) - 0.5) * ref_hdr.gate_width + ref_hdr.first_gate
ref_range = units.Quantity(ref_range, 'kilometers')

ref = np.array([ray[4][b'REF'][1] for ray in f.sweeps[sweep]])

ref = np.ma.array(ref)
ref[np.isnan(ref)] = np.ma.masked
ref[ref < 5] = np.ma.masked

xlocs, ylocs = azimuth_range_to_lat_lon(az, ref_range, cent_lon, cent_lat)

fig = plt.figure(figsize=(8, 8))
ax = fig.add_subplot(1, 1, 1, projection=crs)

ax.add_feature(cfeature.STATES, linewidth=0.5)
ax.add_feature(USCOUNTIES, linewidth=0.3)

mesh = ax.pcolormesh(xlocs, ylocs, ref, cmap='turbo', vmin=0, vmax=70, transform=ccrs.PlateCarree())

ax.set_extent([-91.6, -90.2, 32.3, 33.5])

cbar = plt.colorbar(mesh, ax=ax, pad=0.02, shrink=0.8)
cbar.set_label('Reflectivity (dBZ)')

ax.set_title(f'KDGX Level 2 Reflectivity\n{f.dt}')
plt.savefig('figures/KDGX_reflectivity.png', dpi=300, bbox_inches='tight')
plt.show()


# Correlation Coefficient
rho_hdr = f.sweeps[sweep][0][4][b'RHO'][0]
rho_range = (np.arange(rho_hdr.num_gates + 1) - 0.5) * rho_hdr.gate_width + rho_hdr.first_gate
rho_range = units.Quantity(rho_range, 'kilometers')

rho = np.array([ray[4][b'RHO'][1] for ray in f.sweeps[sweep]])

rho = np.ma.array(rho)
rho[np.isnan(rho)] = np.ma.masked

xlocs, ylocs = azimuth_range_to_lat_lon(az, rho_range, cent_lon, cent_lat)

fig = plt.figure(figsize=(8, 8))
ax = fig.add_subplot(1, 1, 1, projection=crs)

ax.add_feature(cfeature.STATES, linewidth=0.5)
ax.add_feature(USCOUNTIES, linewidth=0.3)

mesh = ax.pcolormesh(xlocs, ylocs, rho, cmap='viridis', vmin=0.7, vmax=1.0, transform=ccrs.PlateCarree())
ax.set_extent([-91.6, -90.2, 32.3, 33.5])
cbar = plt.colorbar(mesh, ax=ax, pad=0.02, shrink=0.8)
cbar.set_label('Correlation Coefficient')

ax.set_title(f'KDGX Correlation Coefficient\n{f.dt}')
plt.savefig('figures/KDGX_rho.png', dpi=300, bbox_inches='tight')
plt.show()


# Velocity sweep
sweep = 1


az = np.array([ray[0].az_angle for ray in f.sweeps[sweep]])

diff = np.diff(az)
crossed = diff < -180
diff[crossed] += 360.0
avg_spacing = diff.mean()

az = (az[:-1] + az[1:]) / 2.0
az[crossed] += 180.0
az = np.concatenate(([az[0] - avg_spacing], az, [az[-1] + avg_spacing]))
az = units.Quantity(az, 'degrees')


# Velocity
vel_hdr = f.sweeps[sweep][0][4][b'VEL'][0]
vel_range = (np.arange(vel_hdr.num_gates + 1) - 0.5) * vel_hdr.gate_width + vel_hdr.first_gate
vel_range = units.Quantity(vel_range, 'kilometers')

vel = np.array([ray[4][b'VEL'][1] for ray in f.sweeps[sweep]])

vel = np.ma.array(vel)
vel[np.isnan(vel)] = np.ma.masked

xlocs, ylocs = azimuth_range_to_lat_lon(az, vel_range, cent_lon, cent_lat)

fig = plt.figure(figsize=(8, 8))
ax = fig.add_subplot(1, 1, 1, projection=crs)

ax.add_feature(cfeature.STATES, linewidth=0.5)
ax.add_feature(USCOUNTIES, linewidth=0.3)

mesh = ax.pcolormesh(xlocs, ylocs, vel, cmap='seismic', vmin=-60, vmax=60, transform=ccrs.PlateCarree())

ax.set_extent([-91.6, -90.2, 32.3, 33.5])

cbar = plt.colorbar(mesh, ax=ax, pad=0.02, shrink=0.8)
cbar.set_label('Velocity')

ax.set_title(f'KDGX Level 2 Velocity\n{f.dt}')
plt.savefig('figures/KDGX_velocity.png', dpi=300, bbox_inches='tight')
plt.show()