#%%
import sounderpy as spy
#retreive and load the data on 12z the 24th and 0z the 25th for the soundings into sounderpy.
obs_data12z = spy.get_obs_data('JAN', '2023', '03', '24', '12')
obs_data0z = spy.get_obs_data('JAN', '2023', '03', '25', '00')

#plot the soundings. radar is disabled as it is not revelant to the timings
spy.build_sounding(obs_data12z, radar=None, save=True, filename='figures/sounding_12z')
#plot the soundings. radar is disabled as it is not revelant to the timings
spy.build_sounding(obs_data0z, radar=None, save=True, filename='figures/sounding_0z')
# %%
