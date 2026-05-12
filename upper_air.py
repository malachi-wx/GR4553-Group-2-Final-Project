#%% imports
from numpy import *
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import pygrib
import cartopy.feature as cf #imports the features class
import cartopy.crs as ccrs #imports the coordinate reference

def mstoknots(ms):
    return ms*1.9438444924406
def getWindMagnitude(u, v):
    return sqrt(mstoknots(u)**2 + mstoknots(v)**2)

colors = ["white", "lightskyblue", "mediumslateblue", "#E696DC", "darkmagenta", "crimson", "#FAF064", "#A05A0A"]
cmap_name = "wind_speed_map"
wind_cmap = mcolors.LinearSegmentedColormap.from_list(cmap_name, colors, N=256)


# Set up file
gfsGRB = pygrib.open('data/gfs_4_20230324_1200_006.grb2')
plt.rcParams['figure.figsize'] = (10,10) #Default plot figsize

#testing
#message_types = set(grb.name for grb in gfsGRB)
#print(f"Unique message types: {message_types}")

#predefine map extents
extent = [231.,296.,20.,55.] #for data
extentAx = [-129.,-64.,20.,55.] #for plotting

# get data using pygrib
# 300mb wind and heights. data function will clip the data to the extent for less processing and labeling.
hgt300 = gfsGRB.select(name='Geopotential height', level=300, typeOfLevel='isobaricInhPa')[0]
hgt300Data, hgt300Lats, hgt300Lons = hgt300.data(lat1 = extent[2], lat2 = extent[3], lon1 = extent[0], lon2 = extent[1])

uwnd300 = gfsGRB.select(name='U component of wind', level=300, typeOfLevel='isobaricInhPa')[0]
uwnd300Data, uwnd300Lats, uwnd300Lons = uwnd300.data(lat1 = extent[2], lat2 = extent[3], lon1 = extent[0], lon2 = extent[1])
vwnd300 = gfsGRB.select(name='V component of wind', level=300, typeOfLevel='isobaricInhPa')[0]
vwnd300Data, vwnd300Lats, vwnd300Lons = vwnd300.data(lat1 = extent[2], lat2 = extent[3], lon1 = extent[0], lon2 = extent[1])
wndspd300 = getWindMagnitude(uwnd300Data, vwnd300Data) #convert wind components to magnitudes and knots for contours

# 500mb wind and heights
hgt500 = gfsGRB.select(name='Geopotential height', level=500, typeOfLevel='isobaricInhPa')[0]
hgt500Data, hgt500Lats, hgt500Lons = hgt500.data(lat1 = extent[2], lat2 = extent[3], lon1 = extent[0], lon2 = extent[1])

uwnd500 = gfsGRB.select(name='U component of wind', level=500, typeOfLevel='isobaricInhPa')[0]
uwnd500Data, uwnd500Lats, uwnd500Lons = uwnd500.data(lat1 = extent[2], lat2 = extent[3], lon1 = extent[0], lon2 = extent[1])
vwnd500 = gfsGRB.select(name='V component of wind', level=500, typeOfLevel='isobaricInhPa')[0]
vwnd500Data, vwnd500Lats, vwnd500Lons = vwnd500.data(lat1 = extent[2], lat2 = extent[3], lon1 = extent[0], lon2 = extent[1])
wndspd500 = getWindMagnitude(uwnd500Data, vwnd500Data) #convert wind components to magnitudes and knots for contours

# 850mb wind barbs, heights, and temperature
hgt850 = gfsGRB.select(name='Geopotential height', level=850, typeOfLevel='isobaricInhPa')[0]
hgt850Data, hgt850Lats, hgt850Lons = hgt850.data(lat1 = extent[2], lat2 = extent[3], lon1 = extent[0], lon2 = extent[1])

temp850 = gfsGRB.select(name='Temperature', level=850, typeOfLevel='isobaricInhPa')[0]
temp850Data, temp850Lats, temp850Lons = temp850.data(lat1 = extent[2], lat2 = extent[3], lon1 = extent[0], lon2 = extent[1])

uwnd850 = gfsGRB.select(name='U component of wind', level=850, typeOfLevel='isobaricInhPa')[0]
uwnd850Data, uwnd850Lats, uwnd850Lons = uwnd850.data(lat1 = extent[2], lat2 = extent[3], lon1 = extent[0], lon2 = extent[1])
vwnd850 = gfsGRB.select(name='V component of wind', level=850, typeOfLevel='isobaricInhPa')[0]
vwnd850Data, vwnd850Lats, vwnd850Lons = vwnd850.data(lat1 = extent[2], lat2 = extent[3], lon1 = extent[0], lon2 = extent[1])

# Plots
# %%300mb
#projection and basemap features
proj=ccrs.Mercator(central_longitude=-96.)
ax=plt.axes(projection=proj)
ax.set_extent(extentAx, crs=ccrs.PlateCarree())
#basics in grey to contrast with height contours
ax.add_feature(cf.COASTLINE, edgecolor='grey')
ax.add_feature(cf.STATES, edgecolor='grey')
ax.add_feature(cf.BORDERS, edgecolor='grey')

#winds filled contour and legend bar
contentWndSpd300 = plt.contourf(uwnd300Lons,uwnd300Lats,wndspd300,cmap=wind_cmap,levels=linspace(0,180,91),transform=ccrs.PlateCarree())
bar = plt.colorbar(contentWndSpd300, orientation='horizontal', label='knots')
#heights contors
contentHgt300 = plt.contour(hgt300Lons,hgt300Lats,hgt300Data/10,levels=arange(830, 970, 6),colors='black',linewidths=0.5,transform=ccrs.PlateCarree())
#wind barbs
thin=8
ax.clabel(contentHgt300, inline=True, fontsize=10)
ax.barbs(uwnd300Lons[::thin, ::thin], uwnd300Lats[::thin, ::thin], mstoknots(uwnd300Data)[::thin, ::thin], mstoknots(vwnd300Data)[::thin, ::thin], length=5.5, linewidth=0.5, barbcolor='black', flagcolor='none', transform=ccrs.PlateCarree())
#title, gridlines and plotting
ax.gridlines(draw_labels=True, color='white', alpha=0.5, linestyle='dashed', lw=2)
tl = plt.title("300 mb Heights (dm) and Winds (kt)")
plt.tight_layout()
plt.savefig('figures/300chart.png')
plt.plot()

# 500mb, same structure as 300mb
plt.figure()
ax=plt.axes(projection=proj)
ax.set_extent(extentAx, crs=ccrs.PlateCarree())
ax.add_feature(cf.COASTLINE, edgecolor='grey')
ax.add_feature(cf.STATES, edgecolor='grey')
ax.add_feature(cf.BORDERS, edgecolor='grey')

contentWndSpd500 = plt.contourf(uwnd500Lons,uwnd500Lats,wndspd500,cmap=wind_cmap,levels=linspace(0,180,91),transform=ccrs.PlateCarree())
bar = plt.colorbar(contentWndSpd500, orientation='horizontal', label='knots')
contentHgt500 = plt.contour(hgt850Lons,hgt850Lats,hgt850Data/10,levels=arange(500, 588, 6),colors='black',linewidths=0.5,transform=ccrs.PlateCarree())
thin=8
ax.clabel(contentHgt500, inline=True, fontsize=10)
ax.barbs(uwnd500Lons[::thin, ::thin], uwnd500Lats[::thin, ::thin], mstoknots(uwnd500Data)[::thin, ::thin], mstoknots(vwnd500Data)[::thin, ::thin], length=5.5, linewidth=0.5, barbcolor='black', flagcolor='none', transform=ccrs.PlateCarree())
ax.gridlines(draw_labels=True, color='white', alpha=0.5, linestyle='dashed', lw=2)
tl = plt.title("500 mb Heights (dm) and Winds (kt)")
plt.tight_layout()
plt.savefig('figures/500chart.png')
plt.plot()
# 850mb mostly same structure
#plt.figure()
plt.figure()
ax=plt.axes(projection=proj)
ax.set_extent(extentAx, crs=ccrs.PlateCarree())
ax.add_feature(cf.COASTLINE, edgecolor='grey')
ax.add_feature(cf.STATES, edgecolor='grey')
ax.add_feature(cf.BORDERS, edgecolor='grey')

#temps filled contour and legend bar
contentTemp850 = plt.contourf(temp850Lons,temp850Lats,temp850Data-273.15,cmap='coolwarm',levels=linspace(-40,40,41),transform=ccrs.PlateCarree())
bar = plt.colorbar(contentTemp850, orientation='horizontal', label='knots')

contentHgt850 = plt.contour(hgt850Lons,hgt850Lats,hgt850Data/10,levels=arange(115, 170, 3),colors='black',linewidths=0.5,transform=ccrs.PlateCarree())
thin=8
ax.clabel(contentHgt850, inline=True, fontsize=10)
ax.barbs(uwnd850Lons[::thin, ::thin], uwnd850Lats[::thin, ::thin], mstoknots(uwnd850Data)[::thin, ::thin], mstoknots(vwnd850Data)[::thin, ::thin], length=5.5, linewidth=0.5, barbcolor='black', flagcolor='none', transform=ccrs.PlateCarree())
ax.gridlines(draw_labels=True, color='white', alpha=0.5, linestyle='dashed', lw=2)
tl = plt.title("850 mb Heights (dm) and Temperature (C)")
plt.tight_layout()
plt.savefig('figures/850chart.png')
plt.plot()

# Closing
gfsGRB.close()

# %%
