from sourcesites import SourceSites
import pandas as pd

try:
    # read data from xlsx file
    df = pd.read_excel("sources.xlsx")
    
    print()
    print(df.to_string()) 

    # build the objects from the data, several objects
    # push the data to the database
    
    site1 = SourceSites("https://www.supplychainbrain.com", "Supply Chain", "daily","rb9594")
    #site1.display_info()

except Exception as e:
    print(f"Error: {e}")    




