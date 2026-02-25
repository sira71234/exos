trajet = [150, 230, 310, 80] 

distance_totale = sum(trajet)
print("distance totale :", distance_totale, "km")

consommation_totale = (((8 * distance_totale) / 100) * 1.90)
print("consommation totale :", consommation_totale)

pause = distance_totale // 400
print("pauses :", pause)