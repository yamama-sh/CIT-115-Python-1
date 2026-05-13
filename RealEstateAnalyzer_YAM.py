# Name: yamama shikh othaman
# Assignment: Real Estate and Files

def getMedianYAM(listPricesYAM):
    listPricesYAM.sort()
    iCountYAM = len(listPricesYAM)
    if iCountYAM % 2 != 0:
        fMedianYAM = listPricesYAM[iCountYAM // 2]
    else:
        fMid1YAM = listPricesYAM[iCountYAM // 2]
        fMid2YAM = listPricesYAM[(iCountYAM // 2) - 1]
        fMedianYAM = (fMid1YAM + fMid2YAM) / 2
    return float(fMedianYAM)

def getDataInputYAM():
    listAllLinesYAM = []
    
    with open('RealEstateData.csv', 'r') as fileYAM:
        next(fileYAM) 
        for sLineYAM in fileYAM:
            listAllLinesYAM.append(sLineYAM.strip().split(','))
    return listAllLinesYAM

def main():
    listDataYAM = getDataInputYAM()
    listPricesYAM = []
    dictCityYAM = {}
    dictTypeYAM = {}
    dictZipYAM = {}

    for listRowYAM in listDataYAM:
        sCityYAM = listRowYAM[1]
        sZipYAM = listRowYAM[2]
        sTypeYAM = listRowYAM[7]
        fPriceYAM = float(listRowYAM[8])

        listPricesYAM.append(fPriceYAM)
        dictCityYAM[sCityYAM] = dictCityYAM.get(sCityYAM, 0) + fPriceYAM
        dictZipYAM[sZipYAM] = dictZipYAM.get(sZipYAM, 0) + fPriceYAM
        dictTypeYAM[sTypeYAM] = dictTypeYAM.get(sTypeYAM, 0) + fPriceYAM

    fMinYAM = min(listPricesYAM)
    fMaxYAM = max(listPricesYAM)
    fSumYAM = sum(listPricesYAM)
    fAvgYAM = fSumYAM / len(listPricesYAM)
    fMedYAM = getMedianYAM(listPricesYAM)

    print(f"Minimum: ${fMinYAM:,.2f}")
    print(f"Maximum: ${fMaxYAM:,.2f}")
    print(f"Sum:     ${fSumYAM:,.2f}")
    print(f"Avg:     ${fAvgYAM:,.2f}")
    print(f"Median:  ${fMedYAM:,.2f}")

    print("\nSummary by Property Type:")
    for sKeyYAM, fValYAM in dictTypeYAM.items():
        print(f"{sKeyYAM}: ${fValYAM:,.2f}")

    print("\nSummary by City:")
    for sKeyYAM, fValYAM in dictCityYAM.items():
        print(f"{sKeyYAM}: ${fValYAM:,.2f}")

if __name__ == "__main__":
    main()
