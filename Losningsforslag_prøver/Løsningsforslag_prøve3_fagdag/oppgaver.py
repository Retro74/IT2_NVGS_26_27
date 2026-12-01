import pandas as pd
from io import StringIO
from shared import data # (Om filnavet ikke er "shared.py" kan du Rename filen ved å høyreklikke på den)
biler_df = pd.read_csv(StringIO(data))  #Denne inneholder nå alle bilene

#2 
#print(len(biler_df))
#print(biler_df["RegNr"].nunique())

#3 - 4 -5
#print(len(biler_df.query("Merke == 'Volvo' and Girkasse=='Automat' and Årsmodell>2023")))

#6
#print(len(biler_df.query("Merke == 'Volvo' or Merke == 'Toyota'")))

#7
#print(len(biler_df.query("(Merke == 'Skoda' and Årsmodell>2015) or (Merke == 'Volkswagen' and Årsmodell>2015)")))

#9
#makspris = int(list(biler_df[["Pris"]].max())[0])
#print(biler_df.query("Pris == @makspris"))

#10
#print(biler_df[["Farge"]].nunique())

#11
#tmp_df = biler_df.query("Merke == 'Ford'")
#print(tmp_df[["Farge"]].nunique())

#12
#print(len(biler_df.query("Merke not in ['Skoda', 'Toyota', 'BMW', 'Nissan'] and Farge=='Hvit'")))

#13
#print(biler_df.groupby("Farge")["RegNr"].count())

#14
#print(biler_df.groupby("Farge")["RegNr"].count())

#15
#print(biler_df["Km"].mean())

#16
#tmp_df = biler_df.query("Merke == 'Audi' and Årsmodell> 2020")
#print(tmp_df["Pris"].mean())

#17
#print(biler_df.groupby("Merke")["Pris"].mean().sort_values())

#18
#tmp_df = biler_df.query("Merke == 'Audi'")
#print(tmp_df.sort_values(["Km"]).to_string())

#19
#tmp_df = biler_df.query("Drivstoff == 'Diesel'")
#tmp_df = tmp_df.loc[:,["RegNr","Pris", "Merke", "Modell", "Km", "CO2", "Drivstoff"]]
#print(tmp_df.sort_values(["Pris"]).head().to_string())

#20
#tmp_df = biler_df.query("Drivstoff == 'Bensin'")
#tmp_df = tmp_df.loc[:,["RegNr","Pris", "Merke", "Modell", "Km", "CO2", "Drivstoff"]]
#print(tmp_df.sort_values(["CO2", "Pris"]).head().to_string())

#21
#biler_df["Verdifall"] = biler_df["Nypris"]-biler_df["Pris"]
#tmp_df = biler_df.loc[:,["RegNr","Årsmodell", "Pris","Km", "Nypris", "Merke", "Modell","Verdifall"]]
#tmp_df= tmp_df.sort_values(["Verdifall"],ascending=False)
#print(tmp_df["RegNr"].head(1).to_string())


#22
#biler_df["ÅrligVerdifall"] = (biler_df["Nypris"]-biler_df["Pris"])/(2027-biler_df["Årsmodell"])
#tmp_df = biler_df.loc[:,["RegNr","Årsmodell", "Pris", "Nypris", "Merke", "Modell","ÅrligVerdifall"]]
#tmp_df= tmp_df.sort_values(["ÅrligVerdifall"],ascending=False)
#print(tmp_df.head(10).to_string())


#24
kolonner = ["Merke", "Land"]
land_merker_data = {
    "USA": ["Tesla", "Ford", "Chevrolet"],    
    "England": ["Land Rover", "Bentley", "Mini", "Jaguar"],    
    "Tyskland": ["Porsche", "BMW", "Audi", "Mercedes-Benz", "Volkswagen"],    
    "Japan": ["Suzuki", "Lexus", "Subaru", "Toyota", "Honda", "Nissan", "Mazda"],    
    "Sverige": ["Saab", "Volvo", "Polestar"],    
    "Frankrike": ["DS", "Peugeot", "Renault"],   
    "Spania": ["Cupra", "Seat"],    
    "Italia": ["Alfa Romeo", "Maserati", "Fiat"],    
    "Tsjekkia": ["Skoda"],  
    "Kina": ["BYD", "NIO", "XPeng", "MG"],  
    "Sør-Korea": ["Hyundai", "Kia"]}

merke_land_data=[]
for land, merker in land_merker_data.items():
    for merke in merker:
        merke_land_data.append([merke, land])
#print(merke_land_data)
merke_land_df = pd.DataFrame(merke_land_data, columns=kolonner)
biler_land_df = pd.merge(biler_df, merke_land_df, how="left", on="Merke")
#print(biler_land_df.query("Land.isna()"))

#25
#print(len(biler_land_df.query("Land=='Tyskland'")))

#26
#tmp_bilerland = biler_land_df.query("Land=='England'")
#print(len(tmp_bilerland["Merke"].unique()))

#27
#print(len(biler_land_df.query("Land not in ['USA']")))

#29
#print(biler_land_df.query("Land == 'Japan'")["Pris"].sum())

#30
#tmp_bil_land =biler_land_df.query("Land in ['Japan', 'Kina', 'Sør-Korea']")
#print(tmp_bil_land.sort_values(["Pris"], ascending=True).head(1).to_string())

#31
import seaborn as sns
import matplotlib.pyplot as plt

#plt.figure(figsize=(15,8))
#sns.set_theme()
#sns.countplot(
#    data=biler_land_df,
#    y="Merke"
#)

#plt.title("Antall biler pr. merke")
#plt.xlabel("Antall biler")
#plt.ylabel("Bilmerke")
#plt.show()

#32
#import seaborn as sns
#import matplotlib.pyplot as plt
#plt.figure(figsize=(15,8))
#sns.set_theme()
#farger = plt.cm.autumn([i/(len(biler_land_df["Merke"].unique())-1) for i in range(len(biler_land_df["Merke"].unique()))])
#soyler = sns.countplot(
#    data=biler_land_df,
#    y="Merke",
#    palette=farger
#)
#for container in soyler.containers:
#    plt.bar_label(container)
#plt.title("Antall biler pr. merke")
#plt.xlabel("Antall biler")
#plt.ylabel("Bilmerke")
#plt.show()


#33
land_farge = {
"USA": "#B22234",      # flaggrød    
"England": "#FFFFFF",  # hvit    
"Tyskland": "#000000", # svart    
"Japan": "#BC002D",    # rød    
"Sverige": "#FECC00",  # gul    
"Frankrike": "#0055A4",# blå    
"Spania": "#FFC400",   # gul    
"Italia": "#009246",   # grønn    
"Tsjekkia": "#11457E", # blå    
"Kina": "#DE2910",     # rød    
"Sør-Korea": "#003478" # blå
}



#plt.figure(figsize=(15,8))
#sns.set_theme()
#merke_antall_ds = biler_df["Merke"].value_counts().sort_index()
#legends = []
#for merke, ant in merke_antall_ds.items():
#    land = biler_land_df.query("Merke == @merke")["Land"].unique()[0]
#    if land not in legends:
#        legends.append(land)
#        plt.barh(merke,merke_antall_ds[merke],
#            color = land_farge[land],
#            label=land)
#    else:
#        plt.barh(merke,merke_antall_ds[merke],
#        color = land_farge[land])


#plt.legend()
#plt.title("Antall biler pr. merke")
#plt.xlabel("Antall biler")
#plt.ylabel("Bilmerke")
#plt.show()

#34
#sns.set_theme()
#tmp_ds = biler_df.groupby("Drivstoff")["RegNr"].count()
#plt.pie(tmp_ds.to_list(), labels=tmp_ds.index, autopct='%1.1f%%')
#plt.title("Fordeling av drivstoff-typer i bilparken")
#plt.savefig("pie.png")
#plt.show()

#35
#startaar = int(input("Startår: "))
#sluttaar = int(input("Sluttår: "))
#tmp_df = biler_df.query("Årsmodell >= @startaar and Årsmodell <= @sluttaar ")
#sns.set_theme()
#tmp_ds = tmp_df.groupby("Drivstoff")["RegNr"].count()
#plt.pie(tmp_ds.to_list(), labels=tmp_ds.index, autopct='%1.1f%%')
#plt.title(f"Fordeling av drivstoff-typer i bilparken ({startaar}-{sluttaar})")
#plt.show()
