from sourcesites import SourceSites

try:
    with open("sources.txt", "r", encoding="utf-8") as file:
        for line in file:

            # split the line into columns based on the delimiter "|"
            cols = line.split("|")    

            # build site object and display info
            site = SourceSites(cols[0],cols[1],cols[2],cols[3])
            site.display_info()

            #cleanup
            del site

   


except Exception as e:
    print(f"Error: {e}")    




