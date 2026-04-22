# KONSTANTA
pi = 3.14

# DATA SOAL
dV_dt = 2   # m^3/menit
h = 6       # meter

# HUBUNGAN KERUCUT
r = h / 3

# 1) dh/dt
dh_dt = (9 * dV_dt) / (pi * h**2)

# 2) dr/dt
dr_dt = dh_dt / 3

# 3) dA/dt
dA_dt = 2 * pi * r * dr_dt

print("dh/dt =", round(dh_dt, 3), "m/menit")
print("dr/dt =", round(dr_dt, 3), "m/menit")
print("dA/dt =", round(dA_dt, 3), "m^2/menit")
