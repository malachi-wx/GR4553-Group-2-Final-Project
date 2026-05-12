#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Apr 27 13:09:17 2026

@author: emilyrocus
"""

#importing requirements for making the meteograms
import pygrib
import matplotlib.pyplot as plt
import numpy as np
import os
from datetime import datetime, timedelta

#set base folder location
base_folder = r"data/final meteogram data"

#setting the date and times
forecast_hours = range(0,37,3) #forecast hours f000-f036 in steps of 3
init_dt = datetime(2023,3,24,0) #date of March 24, 2023

#lists that hold our time series
times = []
temps = []
rhs = []
wind_speeds = []
wind_dirs = []
gusts = []
pressures = []
capes = []
cins = []
lis = []

#initializing a loop through the forecast hours
for fh in forecast_hours:
    fh_str = f"{fh:03d}" #f000-f030
    filename = f"gfs_4_20230324_0000_{fh_str}.grb2" #sets the whole filename
    filepath = os.path.join(base_folder, filename) #finds file
    
    if not os.path.isfile(filepath):
        print(f"File {filepath} not found. Skipping...") #avoids a crash if a file cannot be opened/found
        continue
    
    try:
        grb = pygrib.open(filepath)
        
        for i in grb:
            try:
                lats, lons= i.latlons()
                break
            except:
                continue

        #temperature and relative humidity
        temp = grb.select(name='2 metre temperature')[0].values - 273.15 #putting Kelvin into Celsius
        rh = grb.select(name='2 metre relative humidity')[0].values
        
        #u and v wind components
        uwind = grb.select(name='10 metre U wind component')[0].values
        vwind = grb.select(name='10 metre V wind component')[0].values
        
        #wind gusts
        try:
            gust = grb.select(name='Wind speed (gust)')[0].values
        except:
            gust = np.full_like(uwind,np.nan)
            
        #instability values
        pressure = grb.select(name='Surface pressure')[0].values / 100
        cape = grb.select(name='Convective available potential energy')[0].values
        cin = grb.select(name='Convective inhibition')[0].values
        li = grb.select(name='Best (4-layer) lifted index')[0].values
        
        # Rolling Fork, MS
        lat = 32.903
        lon = -90.878

        # convert lon to 0–360
        if lon < 0:
            lon = lon + 360

        # find nearest grid indices
        ilat = (np.abs(lats[:,0] - lat)).argmin()
        ilon = (np.abs(lons[0,:] - lon)).argmin()
        i_c = ilat
        j_c = ilon
        
        #making the variables with the grid point
        #temps and relative humidity
        temps.append(temp[i_c,j_c])
        rhs.append(rh[i_c,j_c])
        
        #winds
        u = uwind[i_c,j_c]
        v = vwind[i_c,j_c]
        wspd = np.sqrt(u**2 + v**2)
        wdir = (270 - np.degrees(np.arctan2(v,u))) % 360
        
        wind_speeds.append(wspd)
        wind_dirs.append(wdir)
        gusts.append(gust[i_c,j_c])
        
        #instability fields
        pressures.append(pressure[i_c,j_c])
        capes.append(cape[i_c,j_c])
        cins.append(cin[i_c,j_c])
        lis.append(li[i_c,j_c])
        
        #time for current forecast hour
        times.append(init_dt + timedelta(hours=fh))
        
    except Exception as e:
        print(f"Failed to process {filename}: {e}")
        continue

#plotting
fig, axs = plt.subplots(4,1, figsize=(14,18), sharex=True)

#temperature and relative humidity
ax1 = axs[0]
ax1.plot(times,temps,color='red',linewidth=2)
ax1.fill_between(times,temps,color='salmon',alpha=0.3)
ax1.set_ylabel("Temperature (ºC)",color='red')
ax1.tick_params(axis='y',labelcolor='red')

ax2 = ax1.twinx()
ax2.plot(times,rhs,color='blue',linewidth=2)
ax2.fill_between(times,rhs,color='lightblue',alpha=0.3)
ax2.set_ylabel("RH (%)",color='blue')
ax2.tick_params(axis='y',labelcolor='blue')

ax1.set_title('2m Temperature and Relative Humidity')

#wind speeds, gusts, and direction
ax3 = axs[1]
ax3.plot(times,wind_speeds,color='dodgerblue',linewidth=2)
ax3.fill_between(times,wind_speeds,color='dodgerblue',alpha=0.3)

ax3.scatter(times,gusts,color='red',s=25,label="Gusts")

ax3.set_ylabel("Wind Speed (m/s)",color='dodgerblue')
ax3.tick_params(axis='y',labelcolor='dodgerblue')

ax4 = ax3.twinx()
ax4.scatter(times,wind_dirs,color='black',s=20)
ax4.set_ylabel("Wind Direction (º)",color='black')
ax4.set_ylim(0,360)
ax4.tick_params(axis='y',labelcolor='black')

ax3.legend(loc='upper left')
ax3.set_title("10m Wind Speed, Gusts, and Direction")

#pressure and CAPE
ax5 = axs[2]
ax5.plot(times,pressures,color='firebrick',linewidth=2)
ax5.fill_between(times,pressures,color='lightcoral',alpha=0.3)
ax5.set_ylabel("Surface Pressure (hPa)",color='firebrick')
ax5.tick_params(axis='y',labelcolor='firebrick')
ax5.invert_yaxis()

ax6 = ax5.twinx()
ax6.plot(times,capes,color='darkgreen',linewidth=2)
ax6.fill_between(times,capes,color='mediumseagreen',alpha=0.3)
ax6.set_ylabel("CAPE (J/kg)",color='darkgreen')
ax6.tick_params(axis='y',labelcolor='darkgreen')

ax5.set_title("Surface Pressure and CAPE")

#CIN and lifted index
ax7 = axs[3]

ax7.plot(times,cins,color='navy',linewidth=2)
ax7.fill_between(times,cins,color='cornflowerblue',alpha=0.3)
ax7.set_ylabel("CIN (J/kg)",color='navy')
ax7.tick_params(axis='y',labelcolor='navy')

ax8 = ax7.twinx()
ax8.plot(times,lis,color='purple',linewidth=2)
ax8.fill_between(times,lis,color='plum',alpha=0.3)
ax8.set_ylabel("Lifted Index (°C)",color='purple')
ax8.tick_params(axis='y',labelcolor='purple')

ax7.set_title("CIN and Lifted Index")

#other plotting necessities
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("figures/finalmeteograms.png")
plt.show()
        

        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
