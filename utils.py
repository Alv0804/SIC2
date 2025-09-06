def konversi_suhu(nilai, dari, ke):
    dari = dari.lower()
    ke = ke.lower()

    if dari not in ["c", "f", "k"] or ke not in ["c", "f", "k"]:
        return "Error: Satuan hanya boleh 'C', 'F', atau 'K'."

    if dari == "k" and nilai < 0:
        return "Error: Nilai Kelvin tidak boleh negatif."

    if dari == "c":
        celsius = nilai
    elif dari == "f":
        celsius = (nilai - 32) * 5 / 9
    elif dari == "k":
        celsius = nilai - 273.15

    if dari == ke:
        return nilai

    if ke == "c":
        return round(celsius, 2)
    elif ke == "f":
        return round((celsius * 9 / 5) + 32, 2)
    elif ke == "k":
        kelvin = celsius + 273.15
        if kelvin < 0:
            return "Error: Hasil konversi Kelvin tidak valid."
        return round(kelvin, 2)
