from sourcesites import SourceSites

try:
    site1 = SourceSites("https://www.supplychainbrain.com", "Supply Chain", "daily","rb9594")
    site1.display_info()
except Exception as e:
    print(f"Error: {e}")    

site1 = SourceSites("https://www.supplychainbrain.com", "Supply Chain", "daily","rb9594")

site1.display_info()



# psuedo code
# read data from xlsx file
# build the objects from the data, several objects
# push the data to the database
