import scipy
import os
from obspy import Trace, Stream, UTCDateTime
from obspy.clients.fdsn import Client

# --- setting ---
data_center = "SCEDC"
client = Client(data_center)

network = "CI"

station_lst = ["RPV", "MIS"]
location_lst = ["", "00"]
channel_lst = ["BHE", "BHN", "BHZ", 
               "HHE", "HHN", "HHZ",
               "HNE", "HNN", "HNZ",
               ]

year_lst = [2021+i for i in range(6)]
month = 1
day_start = 1

# --- download data ---
for year in year_lst:
    if (year % 4) == 0:
        jday_lst = [i+1 for i in range(366)]
    else:
        jday_lst = [i+1 for i in range(365)]
    for station in station_lst:
        for location in location_lst:
            for channel in channel_lst:
                print(f"Downloading data for {network}.{station}.{location}.{channel} for year {year}")
                folder = f"../data/msnoise_la_landslide/data/{year}/{network}/{station}/{channel}.D/"
                if not os.path.exists(folder):
                    os.makedirs(folder)

                for jday in jday_lst:
                    i = jday - 1
                    starttime = UTCDateTime(year,month,day_start) + i*86400
                    endtime = starttime + 86400
                    print(f"{network}.{station}.{location}.{channel} | starttime={starttime}, endtime={endtime}")
                    file_name_save = f"{folder}{network}.{station}.{location}.{channel}.D.{year}.{starttime.julday:03d}"
                    try:
                        st = client.get_waveforms(network, station, location, channel, starttime, endtime)
                        st.write(file_name_save, format="MSEED")
                    except:
                        print(f"File {file_name_save} not found.")
