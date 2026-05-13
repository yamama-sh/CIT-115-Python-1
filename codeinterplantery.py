# Name: [Yamama shikh othman]
# Assignment: Planetary Weights Dictionaries
# Reflection:
# - I liked how the dictionary can hold different data types.
# - The hardest part was getting the numbers to line up perfectly.
# - Pickling is a great way to save progress between sessions.
# - I learned how to use f-strings for formatting and how to handle file errors.
import pickle

def main():
    dictGravityFactorsYS = {
        "Mercury": 0.38, "Venus": 0.91, "Moon": 0.165,
        "Mars": 0.38, "Jupiter": 2.34, "Saturn": 0.93,
        "Uranus": 0.92, "Neptune": 1.12, "Pluto": 0.066
    }

    sDbFileYS = "ysPlanetaryWeights.db"
    
    try:
        fOpenYS = open(sDbFileYS, "rb")
        dictPlanetHistoryYS = pickle.load(fOpenYS)
        fOpenYS.close()
    except:
        dictPlanetHistoryYS = {}

    sUserChoiceYS = input("Would you like to see the history y/n: ").strip().lower()
    if sUserChoiceYS == 'y':
        for sPrevUserYS in dictPlanetHistoryYS:
            print(f"\n{sPrevUserYS}, here are your weights on our Solar System's planets.")
            for sPlanetNameYS in dictPlanetHistoryYS[sPrevUserYS]:
                fPrevWeightYS = dictPlanetHistoryYS[sPrevUserYS][sPlanetNameYS]
                print(f"Weight on {sPlanetNameYS:12}: {fPrevWeightYS:10.2f}")

    while True:
        sCurrentNameYS = input("\nWhat is your name (enter key to quit): ")
        if sCurrentNameYS == "":
            break
        
        if sCurrentNameYS in dictPlanetHistoryYS:
            print(f"{sCurrentNameYS} is already in the history file. Enter an unique name.")
            continue

        bValidYS = False
        while not bValidYS:
            sWeightInputYS = input("What is your weight: ")
            try:
                fEarthMassYS = float(sWeightInputYS)
                bValidYS = True
            except:
                print("Invalid input. Numeric value required.")

        dictNewResultsYS = {}
        print(f"\n{sCurrentNameYS}, here are your weights on our Solar System's planets.")
        
        for sPlanetKeyYS in dictGravityFactorsYS:
            fResultWeightYS = fEarthMassYS * dictGravityFactorsYS[sPlanetKeyYS]
            dictNewResultsYS[sPlanetKeyYS] = fResultWeightYS
            print(f"Weight on {sPlanetKeyYS:12}: {fResultWeightYS:10.2f}")

        dictPlanetHistoryYS[sCurrentNameYS] = dictNewResultsYS

    fWriteYS = open(sDbFileYS, "wb")
    pickle.dump(dictPlanetHistoryYS, fWriteYS)
    fWriteYS.close()

if __name__ == "__main__":
    main()
