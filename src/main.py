import csv

def tinh_diem_tb(diem1, diem2):
    return (diem1 + diem2) / 2

def xep_loai(diem_tb):
    if diem_tb >= 8:
        return "Gioi"
    elif diem_tb >= 6.5:
        return "Kha"
    elif diem_tb >= 5:
        return "Trung binh"
    else:
        return "Yeu"

## Doc file CSV
with open("data/sinhvien.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    danh_sach = []

    for dong in reader:
        ma = dong["Ma_sv"]
        ten = dong["Ho_ten"]
        diem1 = float(dong["Diem_python"])
        diem2 = float(dong["Diem_csdl"])

        diem_tb = tinh_diem_tb(diem1, diem2)
        loai = xep_loai(diem_tb)

        sinh_vien = [ma, ten, diem_tb, loai]
        danh_sach.append(sinh_vien)

## Hien thi danh sach
print ("---Danh sach diem sinh vien---")
print ("MaSV\tHoten\t\tDiem TB\tXeploai")
for sv in danh_sach:
    print(sv[0], "\t", sv[1], "\t" ,round(sv[2], 2), "\t", sv[3])

## Tim sinh vien co diem cao nhat
diem_cao_nhat = danh_sach[0]
for sv in danh_sach:
	if sv[2] > diem_cao_nhat[2]:
		diem_cao_nhat = sv

print ("---Sinh vien co diem cao nhat---")
print ("MaSV:", diem_cao_nhat [0])
print ("Ho ten:", diem_cao_nhat[1])
print ("Diem TB:", round(diem_cao_nhat[2], 2))
print ("Xep loai:", diem_cao_nhat[3])

# Ghi ket qua vao file
with open("result/ketqua.txt", "w", encoding="utf-8") as file:
    file.write("---DANH SACH DIEM SINH VIEN---\n")

    for sv in danh_sach:
        file.write(
            f"{sv[0]} - {sv[1]} - {round(sv[2], 2)} - {sv[3]}\n"
        )

    file.write("\n--- SINH VIEN CO DIEM CAO NHAT ---\n")
    file.write("Ma SV: " + diem_cao_nhat[0] + "\n")
    file.write("Ho ten: " + diem_cao_nhat[1] + "\n")
    file.write("Diem trung binh: " + str(round(diem_cao_nhat[2], 2)) + "\n")
    file.write("Xep loai: " + diem_cao_nhat[3] + "\n")

print("\nDa luu ket qua vao result/ketqua.txt")
