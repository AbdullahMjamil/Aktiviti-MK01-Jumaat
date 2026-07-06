from datetime import datetime

def sahkan_input(nama, nokp):
    if nama.strip() == "":
        return False, "Nama tidak boleh kosong."

    if len(nokp) != 12 or not nokp.isdigit():
        return False, "Nombor kad pengenalan mestilah 12 digit angka."

    tarikh_str = nokp[:6]

    try:
        datetime.strptime(tarikh_str, "%y%m%d")
    except ValueError:
        return False, "6 digit pertama No. KP mestilah tarikh yang sah (YYMMDD)."

    return True, ""


def dapatkan_nama_berformat(nama, nokp):
    digit_akhir = int(nokp[-1])

    if digit_akhir % 2 == 1:
        gelaran = "Encik"
    else:
        gelaran = "Cik"

    return gelaran + " " + nama


def kira_umur(nokp):
    yy = int(nokp[:2])
    bulan_lahir = int(nokp[2:4])

    hari_ini = datetime.now()
    tahun_semasa = hari_ini.year
    bulan_semasa = hari_ini.month

    dua_digit_tahun_semasa = tahun_semasa % 100

    if yy <= dua_digit_tahun_semasa:
        tahun_lahir = 2000 + yy
    else:
        tahun_lahir = 1900 + yy

    beza_bulan = (tahun_semasa * 12 + bulan_semasa) - (tahun_lahir * 12 + bulan_lahir)

    umur_tahun = beza_bulan // 12
    umur_bulan = beza_bulan % 12

    return f"Anda berumur {umur_tahun} tahun {umur_bulan} bulan"