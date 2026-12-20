import csv
import json
import math
from pathlib import Path

RAW_TEXT = """Tahun Kelahiran?  ,Jenis Kelamin?,Kesibukan / kegiatan?,Rata- rata uang saku / pendapatan perbulan,LK1,LK2,LK3,LK4,GF1,GF2,GF3,GF4,PP1,PP2,PP3,PP4,MK1,MK2,MK3,MK4,SK1,SK2,SK3,SK4,SK5
1997 - 2000,Laki - laki,karyawan full time,Diatas 5jt,Netral,Setuju,Nggak Setuju,Netral,Netral,Sangat Nggak Setuju,Setuju,Setuju,Sangat Setuju,Setuju,Sangat Setuju,Sangat Setuju,Nggak Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Setuju,Sangat Setuju,Setuju
2001 - 2004,Perempuan,Freelance,3 - 5jt,Netral,Setuju,Setuju,Sangat Setuju,Nggak Setuju,Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Netral,Nggak Setuju,Setuju,Nggak Setuju,Sangat nggak setuju,Netral,Nggak Setuju,Setuju,Netral,Setuju,Netral,Sangat Setuju
2001 - 2004,Perempuan,Lagi cari kerja,3 - 5jt,Nggak Setuju,Setuju,Setuju,Setuju,Nggak Setuju,Setuju,Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Sangat Setuju,Sangat Setuju,Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju
1997 - 2000,Laki - laki,karyawan full time,Diatas 5jt,Netral,Sangat Setuju,Nggak Setuju,Setuju,Sangat Nggak Setuju,Netral,Nggak Setuju,Netral,Setuju,Sangat Setuju,Sangat Setuju,Setuju,Nggak Setuju,Sangat nggak setuju,Sangat nggak setuju,Sangat nggak setuju,Sangat Setuju,Setuju,Sangat Setuju,Setuju,Sangat Setuju
2005 - 2008,Perempuan,karyawan full time,Diatas 5jt,Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Netral,Netral,Sangat Nggak Setuju,Netral,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Netral,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju
2001 - 2004,Perempuan,Pelajar / mahasiswa,Diatas 5jt,Netral,Setuju,Sangat Setuju,Sangat Setuju,Nggak Setuju,Netral,Nggak Setuju,Netral,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Netral,Sangat Setuju,Setuju,Setuju,Netral,Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Nggak Setuju
2001 - 2004,Perempuan,karyawan full time,Diatas 5jt,Netral,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Nggak Setuju,Netral,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Netral,Netral,Sangat Setuju,Sangat Setuju,Sangat Nggak Setuju,Netral,Sangat Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju
2001 - 2004,Perempuan,karyawan full time,Diatas 5jt,Setuju,Sangat Setuju,Sangat Setuju,Setuju,Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Netral,Sangat Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Setuju,Setuju,Setuju,Netral,Sangat Nggak Setuju,Netral,Nggak Setuju
2001 - 2004,Perempuan,Lagi cari kerja,3 - 5jt,Nggak Setuju,Sangat Setuju,Setuju,Setuju,Nggak Setuju,Setuju,Sangat Nggak Setuju,Netral,Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Netral,Netral,Setuju,Netral,Nggak Setuju,Netral,Nggak Setuju,Netral,Nggak Setuju
1997 - 2000,Laki - laki,karyawan full time,Diatas 5jt,Netral,Netral,Setuju,Setuju,Setuju,Netral,Nggak Setuju,Nggak Setuju,Setuju,Netral,Setuju,Setuju,Netral,Netral,Nggak Setuju,Nggak Setuju,Setuju,Setuju,Setuju,Setuju,Setuju
2001 - 2004,Perempuan,karyawan full time,Diatas 5jt,Nggak Setuju,Setuju,Setuju,Setuju,Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Netral,Netral,Setuju,Sangat Setuju,Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju
2001 - 2004,Laki - laki,Pelajar / mahasiswa,1 - 3jt,Nggak Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Netral,Setuju,Netral,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Netral,Setuju,Setuju,Setuju,Setuju
1997 - 2000,Laki - laki,karyawan full time,Diatas 5jt,Sangat Setuju,Setuju,Nggak Setuju,Nggak Setuju,Netral,Netral,Nggak Setuju,Netral,Netral,Setuju,Nggak Setuju,Netral,Netral,Setuju,Netral,Nggak Setuju,Setuju,Setuju,Nggak Setuju,Setuju,Nggak Setuju
1997 - 2000,Laki - laki,karyawan full time,Diatas 5jt,Netral,Sangat Setuju,Sangat Setuju,Sangat Setuju,Netral,Netral,Nggak Setuju,Netral,Nggak Setuju,Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Netral,Netral,Sangat Setuju,Sangat Setuju,Netral,Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Netral
2001 - 2004,Perempuan,karyawan full time,1 - 3jt,Sangat Nggak Setuju,Sangat Setuju,Sangat Nggak Setuju,Sangat Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Netral,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Sangat Setuju,Netral,Netral,Sangat Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju
1997 - 2000,Laki - laki,Freelance,1 - 3jt,Sangat Setuju,Sangat Setuju,Setuju,Setuju,Netral,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Netral,Netral,Netral,Sangat Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju
2001 - 2004,Laki - laki,karyawan full time,Diatas 5jt,Setuju,Sangat Setuju,Setuju,Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Netral,Sangat Nggak Setuju,Setuju,Setuju,Setuju,Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju
2001 - 2004,Laki - laki,karyawan full time,3 - 5jt,Setuju,Setuju,Setuju,Setuju,Netral,Netral,Netral,Netral,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Setuju,Setuju,Setuju,Netral,Netral,Nggak Setuju,Netral,Netral
2001 - 2004,Laki - laki,karyawan full time,Diatas 5jt,Setuju,Sangat Setuju,Setuju,Setuju,Netral,Netral,Nggak Setuju,Netral,Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Nggak Setuju,Netral,Setuju,Sangat Setuju,Setuju,Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju
2001 - 2004,Laki - laki,karyawan full time,Diatas 5jt,Netral,Sangat Setuju,Setuju,Setuju,Sangat Nggak Setuju,Setuju,Sangat Nggak Setuju,Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Netral,Setuju,Sangat Setuju,Sangat Setuju,Netral,Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Nggak Setuju
2001 - 2004,Laki - laki,karyawan full time,Diatas 5jt,Netral,Setuju,Setuju,Netral,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Netral,Setuju,Setuju,Setuju,Nggak Setuju,Setuju,Nggak Setuju,Setuju,Setuju
1997 - 2000,Perempuan,karyawan full time,Diatas 5jt,Setuju,Sangat Setuju,Netral,Netral,Netral,Setuju,Nggak Setuju,Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Netral,Netral,Setuju,Setuju,Netral,Netral,Sangat Nggak Setuju,Nggak Setuju,Setuju
2001 - 2004,Laki - laki,karyawan full time,3 - 5jt,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Netral,Netral,Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Netral,Nggak Setuju,Sangat Nggak Setuju,Setuju,Setuju
2001 - 2004,Perempuan,karyawan full time,Diatas 5jt,Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Nggak Setuju,Setuju,Nggak Setuju,Netral,Netral,Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Netral,Sangat Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Nggak Setuju
2001 - 2004,Laki - laki,Lagi cari kerja,1 - 3jt,Setuju,Sangat Setuju,Nggak Setuju,Setuju,Nggak Setuju,Netral,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Netral,Sangat Setuju,Setuju,Setuju,Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju
2001 - 2004,Laki - laki,Freelance,3 - 5jt,Setuju,Setuju,Sangat Setuju,Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Setuju,Sangat Setuju,Sangat Setuju,Nggak Setuju,Netral,Nggak Setuju,Nggak Setuju,Nggak Setuju
2001 - 2004,Perempuan,karyawan full time,Diatas 5jt,Setuju,Setuju,Sangat Setuju,Sangat Setuju,Sangat Nggak Setuju,Netral,Sangat Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Netral,Netral,Sangat Setuju,Sangat Setuju,Nggak Setuju,Setuju,Sangat Nggak Setuju,Netral,Sangat Nggak Setuju
2005 - 2008,Laki - laki,karyawan full time,Diatas 5jt,Setuju,Setuju,Setuju,Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Netral,Sangat Nggak Setuju,Setuju,Setuju,Sangat Setuju,Sangat Setuju,Netral,Sangat Nggak Setuju,Sangat Nggak Setuju,Setuju,Netral
2001 - 2004,Perempuan,karyawan full time,1 - 3jt,Nggak Setuju,Netral,Netral,Sangat Setuju,Setuju,Sangat Setuju,Netral,Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Nggak Setuju,Nggak Setuju,Netral,Netral,Nggak Setuju,Netral,Netral,Netral,Setuju,Netral
2001 - 2004,Laki - laki,karyawan full time,Diatas 5jt,Setuju,Sangat Setuju,Netral,Setuju,Sangat Nggak Setuju,Netral,Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Setuju,Setuju,Sangat Setuju,Sangat Setuju,Netral,Netral,Nggak Setuju,Nggak Setuju,Nggak Setuju
2001 - 2004,Laki - laki,karyawan full time,3 - 5jt,Nggak Setuju,Nggak Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Netral,Nggak Setuju,Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Sangat Setuju,Sangat Setuju,Netral,Netral,Sangat Setuju
2001 - 2004,Laki - laki,karyawan full time,3 - 5jt,Nggak Setuju,Nggak Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Netral,Nggak Setuju,Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Sangat Setuju,Sangat Setuju,Netral,Netral,Sangat Setuju
1997 - 2000,Laki - laki,karyawan full time,Diatas 5jt,Netral,Setuju,Nggak Setuju,Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Netral,Netral,Sangat Setuju,Setuju,Netral,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju
2001 - 2004,Perempuan,Freelance,1 - 3jt,Netral,Sangat Setuju,Netral,Sangat Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Netral,Netral,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju
2001 - 2004,Perempuan,Lagi cari kerja,Di bawah 1jt,Netral,Setuju,Sangat Nggak Setuju,Nggak Setuju,Nggak Setuju,Sangat Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Setuju,Setuju,Sangat Setuju,Nggak Setuju
2001 - 2004,Laki - laki,Freelance,1 - 3jt,Nggak Setuju,Netral,Setuju,Nggak Setuju,Setuju,Setuju,Sangat Setuju,Setuju,Setuju,Sangat Setuju,Setuju,Setuju,Nggak Setuju,Nggak Setuju,Sangat nggak setuju,Sangat nggak setuju,Setuju,Netral,Setuju,Netral,Setuju
2001 - 2004,Laki - laki,Freelance,1 - 3jt,Nggak Setuju,Netral,Setuju,Nggak Setuju,Setuju,Setuju,Sangat Setuju,Setuju,Setuju,Sangat Setuju,Setuju,Setuju,Nggak Setuju,Nggak Setuju,Sangat nggak setuju,Sangat nggak setuju,Setuju,Netral,Setuju,Netral,Setuju
1997 - 2000,Perempuan,karyawan full time,Diatas 5jt,Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Setuju,Sangat Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Sangat Setuju,Nggak Setuju,Sangat nggak setuju,Nggak Setuju,Nggak Setuju,Setuju,Setuju,Setuju,Sangat Setuju,Setuju
1997 - 2000,Laki - laki,karyawan full time,Diatas 5jt,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Netral,Sangat Setuju,Netral,Nggak Setuju,Setuju,Netral
2001 - 2004,Laki - laki,karyawan full time,3 - 5jt,Netral,Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat nggak setuju,Nggak Setuju,Nggak Setuju,Sangat nggak setuju,Netral,Netral,Nggak Setuju,Setuju,Setuju
1997 - 2000,Perempuan,karyawan full time,Diatas 5jt,Netral,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Setuju,Sangat Setuju,Netral,Setuju,Setuju,Netral,Nggak Setuju,Netral,Nggak Setuju,Setuju,Netral,Setuju,Nggak Setuju,Setuju
1997 - 2000,Laki - laki,karyawan full time,Diatas 5jt,Setuju,Setuju,Nggak Setuju,Nggak Setuju,Setuju,Setuju,Setuju,Sangat Setuju,Setuju,Setuju,Setuju,Setuju,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Setuju,Netral,Setuju,Nggak Setuju,Netral
2005 - 2008,Laki - laki,Pelajar / mahasiswa,1 - 3jt,Setuju,Setuju,Setuju,Setuju,Nggak Setuju,Nggak Setuju,Netral,Setuju,Netral,Sangat Nggak Setuju,Netral,Netral,Nggak Setuju,Nggak Setuju,Nggak Setuju,Netral,Setuju,Netral,Setuju,Setuju,Nggak Setuju
2001 - 2004,Laki - laki,Pelajar / mahasiswa,1 - 3jt,Netral,Netral,Setuju,Netral,Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Sangat Nggak Setuju,Netral,Netral,Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Nggak Setuju,Setuju,Setuju,Setuju,Netral
2005 - 2008,Laki - laki,karyawan full time,1 - 3jt,Netral,Setuju,Nggak Setuju,Netral,Netral,Nggak Setuju,Nggak Setuju,Nggak Setuju,Netral,Setuju,Netral,Netral,Nggak Setuju,Nggak Setuju,Nggak Setuju,Netral,Setuju,Netral,Setuju,Setuju,Setuju
2001 - 2004,Perempuan,Lagi cari kerja,1 - 3jt,Setuju,Setuju,Sangat Setuju,Setuju,Sangat Nggak Setuju,Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Netral,Netral,Setuju,Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju
2001 - 2004,Laki - laki,karyawan full time,Diatas 5jt,Nggak Setuju,Sangat Setuju,Sangat Nggak Setuju,Setuju,Nggak Setuju,Netral,Netral,Setuju,Nggak Setuju,Sangat Nggak Setuju,Netral,Sangat Nggak Setuju,Netral,Setuju,Sangat Setuju,Sangat Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju
2001 - 2004,Perempuan,Pelajar / mahasiswa,3 - 5jt,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju
2001 - 2004,Laki - laki,Pelajar / mahasiswa,Diatas 5jt,Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Netral,Netral,Sangat Setuju,Sangat Setuju,Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju
1997 - 2000,Laki - laki,karyawan full time,3 - 5jt,Nggak Setuju,Sangat Setuju,Sangat Setuju,Netral,Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Netral,Netral,Setuju,Netral,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju
2001 - 2004,Perempuan,Lagi cari kerja,1 - 3jt,Setuju,Setuju,Sangat Setuju,Sangat Setuju,Setuju,Sangat Setuju,Sangat Nggak Setuju,Sangat Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Netral,Setuju,Sangat Setuju,Sangat Setuju,Setuju,Setuju,Nggak Setuju,Netral,Netral
2001 - 2004,Perempuan,Pelajar / mahasiswa,3 - 5jt,Setuju,Sangat Setuju,Sangat Setuju,Setuju,Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Netral,Nggak Setuju,Setuju,Nggak Setuju,Netral,Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju
1997 - 2000,Laki - laki,karyawan full time,Diatas 5jt,Setuju,Sangat Setuju,Netral,Netral,Netral,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Setuju,Setuju,Sangat Setuju,Sangat Setuju,Netral,Netral,Netral,Netral,Netral
2001 - 2004,Perempuan,Pelajar / mahasiswa,Di bawah 1jt,Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Sangat Setuju,Netral,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Netral
2001 - 2004,Perempuan,karyawan full time,Diatas 5jt,Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Nggak Setuju,Netral,Sangat Nggak Setuju,Netral,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Netral,Sangat Setuju,Sangat Setuju,Sangat Setuju,Setuju,Netral,Sangat Nggak Setuju,Sangat Setuju,Sangat Nggak Setuju
2001 - 2004,Laki - laki,Lagi cari kerja,Di bawah 1jt,Setuju,Netral,Sangat Setuju,Sangat Setuju,Sangat Nggak Setuju,Setuju,Sangat Nggak Setuju,Netral,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Netral,Sangat Setuju,Netral
2001 - 2004,Perempuan,karyawan full time,3 - 5jt,Setuju,Setuju,Sangat Setuju,Netral,Sangat Nggak Setuju,Setuju,Nggak Setuju,Netral,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Setuju,Setuju,Sangat Setuju,Setuju,Netral,Setuju,Sangat Nggak Setuju,Netral,Netral
2001 - 2004,Perempuan,karyawan full time,Di bawah 1jt,Netral,Sangat Setuju,Sangat Setuju,Sangat Setuju,Setuju,Sangat Nggak Setuju,Netral,Netral,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Netral,Netral,Netral,Netral,Netral,Netral,Netral,Netral,Netral
2001 - 2004,Laki - laki,karyawan full time,3 - 5jt,Nggak Setuju,Netral,Netral,Setuju,Setuju,Setuju,Setuju,Netral,Setuju,Setuju,Sangat Setuju,Setuju,Nggak Setuju,Netral,Nggak Setuju,Nggak Setuju,Setuju,Setuju,Netral,Setuju,Netral
1997 - 2000,Laki - laki,karyawan full time,Diatas 5jt,Nggak Setuju,Nggak Setuju,Nggak Setuju,Netral,Setuju,Netral,Netral,Setuju,Netral,Setuju,Setuju,Setuju,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Setuju,Netral,Setuju,Sangat Setuju,Netral
2001 - 2004,Perempuan,karyawan full time,3 - 5jt,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Setuju,Setuju,Setuju,Netral,Setuju,Setuju,Netral,Nggak Setuju,Netral,Netral,Netral,Setuju,Netral,Setuju,Setuju,Setuju
2005 - 2008,Laki - laki,Pelajar / mahasiswa,1 - 3jt,Setuju,Setuju,Setuju,Setuju,Netral,Setuju,Setuju,Netral,Netral,Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Setuju,Nggak Setuju,Netral,Netral,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju
1997 - 2000,Laki - laki,karyawan full time,3 - 5jt,Setuju,Setuju,Setuju,Setuju,Netral,Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Netral,Setuju,Netral,Setuju,Setuju,Setuju,Netral,Setuju,Setuju,Netral,Netral,Setuju,Netral
2005 - 2008,Perempuan,Pelajar / mahasiswa,1 - 3jt,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Netral,Setuju,Sangat Setuju,Netral,Nggak Setuju,Netral,Nggak Setuju,Netral,Setuju,Setuju,Netral,Netral,Setuju,Netral,Setuju,Netral
2001 - 2004,Laki - laki,karyawan full time,Diatas 5jt,Setuju,Setuju,Nggak Setuju,Netral,Nggak Setuju,Netral,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Nggak Setuju,Netral,Setuju,Netral,Netral,Setuju,Netral,Setuju
2005 - 2008,Perempuan,Pelajar / mahasiswa,Di bawah 1jt,Sangat Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Netral,Setuju,Netral,Nggak Setuju,Netral,Nggak Setuju,Netral,Setuju,Netral,Nggak Setuju,Netral,Nggak Setuju,Setuju,Setuju,Netral,Setuju,Netral
1997 - 2000,Laki - laki,Lagi cari kerja,3 - 5jt,Netral,Setuju,Netral,Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Netral,Setuju,Setuju,Nggak Setuju,Setuju,Setuju,Nggak Setuju,Netral,Netral,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju
2001 - 2004,Laki - laki,karyawan full time,Diatas 5jt,Setuju,Netral,Setuju,Setuju,Netral,Netral,Setuju,Nggak Setuju,Setuju,Nggak Setuju,Nggak Setuju,Netral,Sangat Setuju,Sangat Setuju,Setuju,Setuju,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Netral
1997 - 2000,Laki - laki,karyawan full time,Diatas 5jt,Setuju,Setuju,Sangat Setuju,Sangat Setuju,Netral,Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Netral,Netral,Nggak Setuju,Setuju,Setuju,Netral,Setuju,Netral,Netral,Nggak Setuju,Nggak Setuju,Netral
1997 - 2000,Laki - laki,Lagi cari kerja,1 - 3jt,Nggak Setuju,Netral,Nggak Setuju,Nggak Setuju,Netral,Setuju,Setuju,Setuju,Nggak Setuju,Netral,Netral,Setuju,Nggak Setuju,Netral,Nggak Setuju,Nggak Setuju,Netral,Setuju,Netral,Setuju,Setuju
1997 - 2000,Laki - laki,Lagi cari kerja,1 - 3jt,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Netral,Netral,Nggak Setuju,Netral,Netral,Setuju,Netral,Netral,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Setuju,Setuju,Netral,Setuju,Setuju
2005 - 2008,Perempuan,karyawan full time,Diatas 5jt,Netral,Netral,Nggak Setuju,Nggak Setuju,Setuju,Netral,Setuju,Setuju,Nggak Setuju,Netral,Nggak Setuju,Nggak Setuju,Setuju,Nggak Setuju,Nggak Setuju,Netral,Setuju,Netral,Netral,Setuju,Setuju
2005 - 2008,Perempuan,Pelajar / mahasiswa,Di bawah 1jt,Nggak Setuju,Nggak Setuju,Netral,Netral,Netral,Netral,Setuju,Setuju,Netral,Setuju,Setuju,Sangat Setuju,Nggak Setuju,Netral,Netral,Setuju,Setuju,Setuju,Setuju,Setuju,Netral
2005 - 2008,Perempuan,Pelajar / mahasiswa,1 - 3jt,Nggak Setuju,Nggak Setuju,Netral,Netral,Setuju,Netral,Netral,Sangat Setuju,Nggak Setuju,Nggak Setuju,Netral,Netral,Nggak Setuju,Netral,Nggak Setuju,Nggak Setuju,Netral,Setuju,Setuju,Setuju,Setuju
2005 - 2008,Perempuan,Freelance,1 - 3jt,Nggak Setuju,Netral,Netral,Nggak Setuju,Setuju,Setuju,Setuju,Netral,Netral,Netral,Setuju,Setuju,Nggak Setuju,Nggak Setuju,Netral,Sangat nggak setuju,Setuju,Netral,Sangat Setuju,Nggak Setuju,Nggak Setuju
2005 - 2008,Perempuan,Lagi cari kerja,1 - 3jt,Netral,Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Setuju,Netral,Setuju,Setuju,Setuju,Setuju,Setuju,Nggak Setuju,Netral,Nggak Setuju,Netral,Netral,Setuju,Setuju,Netral,Setuju
2005 - 2008,Perempuan,Pelajar / mahasiswa,3 - 5jt,Setuju,Setuju,Sangat Setuju,Sangat Setuju,Nggak Setuju,Nggak Setuju,Netral,Netral,Nggak Setuju,Netral,Netral,Netral,Setuju,Netral,Setuju,Sangat Setuju,Nggak Setuju,Netral,Nggak Setuju,Netral,Setuju
2005 - 2008,Perempuan,Lagi cari kerja,1 - 3jt,Setuju,Setuju,Netral,Netral,Setuju,Setuju,Netral,Netral,Netral,Nggak Setuju,Nggak Setuju,Netral,Setuju,Sangat Setuju,Setuju,Netral,Netral,Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju
1997 - 2000,Perempuan,karyawan full time,Diatas 5jt,Sangat Setuju,Sangat Setuju,Setuju,Netral,Netral,Setuju,Netral,Setuju,Setuju,Nggak Setuju,Netral,Netral,Netral,Setuju,Setuju,Netral,Nggak Setuju,Setuju,Netral,Nggak Setuju,Netral
2005 - 2008,Perempuan,Lagi cari kerja,Diatas 5jt,Nggak Setuju,Netral,Nggak Setuju,Netral,Setuju,Netral,Setuju,Netral,Setuju,Setuju,Setuju,Sangat Setuju,Nggak Setuju,Nggak Setuju,Netral,Netral,Setuju,Setuju,Netral,Sangat Setuju,Setuju
2005 - 2008,Perempuan,karyawan full time,Diatas 5jt,Netral,Setuju,Sangat Setuju,Setuju,Setuju,Setuju,Netral,Netral,Nggak Setuju,Nggak Setuju,Netral,Setuju,Setuju,Netral,Nggak Setuju,Netral,Netral,Setuju,Netral,Setuju,Setuju
1997 - 2000,Perempuan,karyawan full time,Diatas 5jt,Setuju,Netral,Setuju,Setuju,Setuju,Netral,Nggak Setuju,Setuju,Netral,Nggak Setuju,Netral,Setuju,Setuju,Setuju,Netral,Setuju,Setuju,Netral,Netral,Setuju,Setuju
2005 - 2008,Laki - laki,Lagi cari kerja,Di bawah 1jt,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Setuju,Netral,Setuju,Nggak Setuju,Nggak Setuju,Netral,Netral,Nggak Setuju,Nggak Setuju,Sangat nggak setuju,Nggak Setuju,Netral,Setuju,Setuju,Setuju,Setuju
1997 - 2000,Laki - laki,karyawan full time,Diatas 5jt,Setuju,Setuju,Netral,Netral,Setuju,Netral,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Netral,Nggak Setuju,Setuju,Netral,Setuju,Netral,Setuju,Netral,Setuju,Netral,Setuju
2005 - 2008,Laki - laki,Lagi cari kerja,Di bawah 1jt,Netral,Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Setuju,Setuju,Sangat Setuju,Netral,Setuju,Setuju,Netral,Nggak Setuju,Netral,Netral,Nggak Setuju,Setuju,Netral,Setuju,Netral,Netral
1997 - 2000,Laki - laki,karyawan full time,Diatas 5jt,Setuju,Setuju,Netral,Netral,Setuju,Netral,Setuju,Netral,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Netral,Setuju,Setuju,Setuju,Nggak Setuju,Netral,Netral,Netral,Netral
2005 - 2008,Perempuan,Pelajar / mahasiswa,1 - 3jt,Netral,Nggak Setuju,Nggak Setuju,Netral,Setuju,Setuju,Setuju,Netral,Netral,Setuju,Netral,Netral,Nggak Setuju,Nggak Setuju,Nggak Setuju,Netral,Netral,Setuju,Setuju,Netral,Setuju
1997 - 2000,Perempuan,karyawan full time,3 - 5jt,Nggak Setuju,Netral,Nggak Setuju,Netral,Netral,Netral,Nggak Setuju,Nggak Setuju,Setuju,Setuju,Setuju,Netral,Nggak Setuju,Netral,Netral,Netral,Setuju,Netral,Setuju,Sangat Setuju,Netral
2005 - 2008,Laki - laki,Lagi cari kerja,Di bawah 1jt,Setuju,Setuju,Netral,Setuju,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Netral,Nggak Setuju,Nggak Setuju,Nggak Setuju,Netral,Setuju,Setuju,Netral,Nggak Setuju,Netral,Netral,Nggak Setuju,Setuju
1997 - 2000,Laki - laki,Lagi cari kerja,1 - 3jt,Setuju,Setuju,Netral,Setuju,Netral,Netral,Setuju,Netral,Setuju,Netral,Netral,Nggak Setuju,Setuju,Setuju,Netral,Setuju,Nggak Setuju,Netral,Nggak Setuju,Netral,Sangat Setuju
1997 - 2000,Perempuan,Lagi cari kerja,1 - 3jt,Netral,Netral,Nggak Setuju,Nggak Setuju,Setuju,Setuju,Netral,Setuju,Setuju,Netral,Setuju,Sangat Setuju,Nggak Setuju,Netral,Nggak Setuju,Nggak Setuju,Setuju,Sangat Setuju,Sangat Setuju,Setuju,Netral
1997 - 2000,Laki - laki,karyawan full time,Diatas 5jt,Setuju,Netral,Setuju,Setuju,Setuju,Netral,Setuju,Setuju,Netral,Netral,Setuju,Netral,Netral,Setuju,Netral,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju
1997 - 2000,Laki - laki,karyawan full time,3 - 5jt,Nggak Setuju,Nggak Setuju,Nggak Setuju,Netral,Netral,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Netral,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Setuju,Netral,Setuju,Setuju,Netral
2005 - 2008,Perempuan,Freelance,1 - 3jt,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Setuju,Netral,Setuju,Netral,Setuju,Setuju,Netral,Setuju,Netral,Netral,Nggak Setuju,Nggak Setuju,Sangat Setuju,Setuju,Sangat Setuju,Netral,Netral
1997 - 2000,Perempuan,karyawan full time,3 - 5jt,Nggak Setuju,Netral,Nggak Setuju,Sangat Nggak Setuju,Setuju,Netral,Setuju,Sangat Setuju,Netral,Setuju,Netral,Setuju,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Setuju,Setuju,Setuju,Setuju,Sangat Setuju
1997 - 2000,Perempuan,karyawan full time,Diatas 5jt,Setuju,Setuju,Netral,Setuju,Setuju,Netral,Setuju,Netral,Nggak Setuju,Netral,Nggak Setuju,Nggak Setuju,Netral,Setuju,Setuju,Netral,Netral,Nggak Setuju,Nggak Setuju,Nggak Setuju,Netral
2001 - 2004,Laki - laki,karyawan full time,3 - 5jt,Sangat Setuju,Setuju,Setuju,Sangat Setuju,Netral,Netral,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Netral,Nggak Setuju,Setuju,Netral,Netral,Netral,Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju
2005 - 2008,Perempuan,Freelance,3 - 5jt,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Netral,Setuju,Setuju,Setuju,Setuju,Setuju,Netral,Sangat Setuju,Nggak Setuju,Netral,Nggak Setuju,Netral,Sangat Setuju,Setuju,Sangat Setuju,Sangat Setuju,Setuju
1997 - 2000,Perempuan,Freelance,1 - 3jt,Setuju,Setuju,Netral,Netral,Netral,Nggak Setuju,Netral,Netral,Nggak Setuju,Netral,Netral,Setuju,Setuju,Setuju,Netral,Setuju,Nggak Setuju,Netral,Nggak Setuju,Nggak Setuju,Netral
1997 - 2000,Perempuan,Lagi cari kerja,1 - 3jt,Sangat Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Netral,Setuju,Netral,Setuju,Netral,Setuju,Setuju,Nggak Setuju,Netral,Sangat nggak setuju,Nggak Setuju,Sangat Setuju,Netral,Setuju,Netral,Setuju
2005 - 2008,Laki - laki,Pelajar / mahasiswa,1 - 3jt,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Setuju,Netral,Setuju,Setuju,Setuju,Netral,Nggak Setuju,Netral,Nggak Setuju,Nggak Setuju,Netral,Sangat nggak setuju,Setuju,Setuju,Sangat Setuju,Sangat Setuju,Netral
2005 - 2008,Perempuan,Freelance,3 - 5jt,Netral,Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Setuju,Sangat Setuju,Setuju,Netral,Setuju,Sangat Setuju,Netral,Nggak Setuju,Netral,Sangat nggak setuju,Nggak Setuju,Setuju,Setuju,Netral,Sangat Setuju,Netral
2005 - 2008,Perempuan,karyawan full time,Diatas 5jt,Setuju,Netral,Setuju,Setuju,Netral,Netral,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Netral,Netral,Setuju,Setuju,Setuju,Setuju,Netral,Netral,Setuju,Setuju,Netral
1997 - 2000,Perempuan,karyawan full time,3 - 5jt,Nggak Setuju,Netral,Nggak Setuju,Netral,Netral,Netral,Setuju,Sangat Setuju,Netral,Setuju,Setuju,Setuju,Nggak Setuju,Netral,Nggak Setuju,Nggak Setuju,Setuju,Setuju,Setuju,Setuju,Setuju
1997 - 2000,Laki - laki,karyawan full time,Diatas 5jt,Setuju,Netral,Netral,Setuju,Nggak Setuju,Nggak Setuju,Setuju,Setuju,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Setuju,Setuju,Netral,Setuju,Setuju,Netral,Setuju,Setuju,Setuju
2001 - 2004,Perempuan,Pelajar / mahasiswa,1 - 3jt,Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Nggak Setuju,Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Sangat Setuju,Setuju,Sangat Setuju,Netral,Nggak Setuju,Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju
2005 - 2008,Perempuan,Pelajar / mahasiswa,1 - 3jt,Netral,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Nggak Setuju,Netral,Sangat Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Netral,Netral,Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju
2005 - 2008,Perempuan,Pelajar / mahasiswa,1 - 3jt,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat nggak setuju,Nggak Setuju,Setuju,Setuju,Setuju,Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju
2001 - 2004,Perempuan,karyawan full time,Diatas 5jt,Nggak Setuju,Setuju,Netral,Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju
2001 - 2004,Perempuan,Pelajar / mahasiswa,Di bawah 1jt,Netral,Netral,Netral,Netral,Netral,Netral,Netral,Netral,Netral,Netral,Netral,Netral,Netral,Netral,Netral,Netral,Netral,Netral,Netral,Netral,Netral
2005 - 2008,Perempuan,karyawan full time,Diatas 5jt,Netral,Setuju,Setuju,Netral,Netral,Setuju,Nggak Setuju,Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Netral,Setuju,Netral,Setuju,Sangat Nggak Setuju,Setuju,Sangat Nggak Setuju,Nggak Setuju,Netral
2001 - 2004,Perempuan,karyawan full time,3 - 5jt,Netral,Sangat Setuju,Sangat Setuju,Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Netral,Setuju,Setuju,Setuju,Setuju,Setuju,Nggak Setuju,Netral,Netral
2005 - 2008,Perempuan,karyawan full time,Diatas 5jt,Netral,Sangat Setuju,Netral,Netral,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Netral,Sangat Setuju,Sangat Setuju,Sangat Setuju,Netral,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju
2005 - 2008,Perempuan,Pelajar / mahasiswa,1 - 3jt,Netral,Setuju,Netral,Setuju,Netral,Setuju,Nggak Setuju,Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Netral,Netral,Netral,Setuju,Netral,Netral,Sangat Nggak Setuju,Nggak Setuju,Nggak Setuju
2005 - 2008,Perempuan,Pelajar / mahasiswa,1 - 3jt,Nggak Setuju,Sangat Setuju,Sangat Setuju,Sangat Nggak Setuju,Setuju,Netral,Sangat Nggak Setuju,Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Sangat Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju
2005 - 2008,Perempuan,Pelajar / mahasiswa,Di bawah 1jt,Netral,Setuju,Sangat Setuju,Sangat Setuju,Netral,Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Nggak Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Netral,Netral
2001 - 2004,Perempuan,karyawan full time,Diatas 5jt,Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Setuju,Sangat Setuju,Netral,Setuju,Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Netral,Netral,Setuju,Sangat Setuju,Nggak Setuju,Netral,Sangat Nggak Setuju,Nggak Setuju,Nggak Setuju
2001 - 2004,Perempuan,karyawan full time,1 - 3jt,Netral,Netral,Netral,Netral,Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Netral,Setuju,Netral,Setuju,Netral,Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju
1997 - 2000,Laki - laki,karyawan full time,Diatas 5jt,Nggak Setuju,Nggak Setuju,Nggak Setuju,Nggak Setuju,Setuju,Sangat Setuju,Netral,Setuju,Setuju,Setuju,Setuju,Setuju,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Setuju,Setuju,Setuju,Sangat Setuju,Sangat Setuju
1997 - 2000,Perempuan,Freelance,3 - 5jt,Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Sangat Nggak Setuju,Setuju,Netral,Sangat Setuju,Setuju,Setuju,Sangat Setuju,Netral,Setuju,Nggak Setuju,Netral,Sangat nggak setuju,Nggak Setuju,Sangat Setuju,Setuju,Setuju,Sangat Setuju,Sangat Setuju
1997 - 2000,Laki - laki,karyawan full time,Diatas 5jt,Nggak Setuju,Sangat Nggak Setuju,Nggak Setuju,Netral,Setuju,Netral,Sangat Setuju,Netral,Sangat Setuju,Netral,Sangat Setuju,Setuju,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju,Sangat Setuju
2005 - 2008,Perempuan,Pelajar / mahasiswa,Di bawah 1jt,Setuju,Sangat Setuju,Setuju,Netral,Nggak Setuju,Netral,Setuju,Netral,Netral,Nggak Setuju,Netral,Setuju,Setuju,Setuju,Netral,Netral,Netral,Setuju,Netral,Netral,Netral
2005 - 2008,Laki - laki,Pelajar / mahasiswa,1 - 3jt,Setuju,Setuju,Netral,Setuju,Setuju,Setuju,Setuju,Setuju,Setuju,Netral,Netral,Netral,Nggak Setuju,Setuju,Setuju,Netral,Netral,Setuju,Netral,Setuju,Setuju
2001 - 2004,Perempuan,Freelance,3 - 5jt,Netral,Netral,Setuju,Setuju,Setuju,Setuju,Netral,Netral,Setuju,Setuju,Netral,Netral,Nggak Setuju,Nggak Setuju,Nggak Setuju,Netral,Setuju,Setuju,Setuju,Netral,Setuju
2005 - 2008,Perempuan,Freelance,Diatas 5jt,Nggak Setuju,Netral,Nggak Setuju,Nggak Setuju,Netral,Netral,Nggak Setuju,Setuju,Setuju,Setuju,Netral,Setuju,Setuju,Setuju,Netral,Setuju,Nggak Setuju,Nggak Setuju,Netral,Nggak Setuju,Nggak Setuju
1997 - 2000,Laki - laki,Lagi cari kerja,Di bawah 1jt,Setuju,Setuju,Setuju,Netral,Nggak Setuju,Netral,Nggak Setuju,Netral,Netral,Setuju,Netral,Netral,Setuju,Setuju,Netral,Netral,Setuju,Netral,Nggak Setuju,Netral,Netral"""

LIKERT_MAP = {
    "sangat nggak setuju": 1,
    "sangat tidak setuju": 1,
    "nggak setuju": 2,
    "tidak setuju": 2,
    "netral": 3,
    "setuju": 4,
    "sangat setuju": 5,
}

def stats(vals):
    n = len(vals)
    s = sorted(vals)
    mean = sum(vals) / n
    var = sum((x - mean) ** 2 for x in vals) / (n - 1)
    std = math.sqrt(var)
    def pct(p):
        k = (n - 1) * p
        f = math.floor(k)
        c = math.ceil(k)
        if f == c:
            return s[int(k)]
        return s[f] + (k - f) * (s[c] - s[f])
    return {
        "count": n,
        "mean": round(mean, 6),
        "std": round(std, 6),
        "min": round(s[0], 6),
        "q25": round(pct(0.25), 6),
        "q50": round(pct(0.50), 6),
        "q75": round(pct(0.75), 6),
        "max": round(s[-1], 6),
    }

def corr(a, b):
    ma = sum(a) / len(a)
    mb = sum(b) / len(b)
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    da = math.sqrt(sum((x - ma) ** 2 for x in a))
    db = math.sqrt(sum((y - mb) ** 2 for y in b))
    return round(num / (da * db), 3)

rows = list(csv.DictReader(RAW_TEXT.strip().splitlines()))[:123]
print(f"Total rows parsed (Bab 4 N=123): {len(rows)}")

records = []
for idx, r in enumerate(rows, 1):
    lk = sum(LIKERT_MAP[r[f"LK{i}"].strip().lower()] for i in range(1, 5)) / 4.0
    gf = sum(LIKERT_MAP[r[f"GF{i}"].strip().lower()] for i in range(1, 5)) / 4.0
    pp = sum(LIKERT_MAP[r[f"PP{i}"].strip().lower()] for i in range(1, 5)) / 4.0
    mk = sum(LIKERT_MAP[r[f"MK{i}"].strip().lower()] for i in range(1, 5)) / 4.0
    sk = sum(LIKERT_MAP[r[f"SK{i}"].strip().lower()] for i in range(1, 6)) / 5.0
    records.append({
        "id": idx,
        "tahun": r["Tahun Kelahiran?  "].strip(),
        "gender": r["Jenis Kelamin?"].strip(),
        "kesibukan": r["Kesibukan / kegiatan?"].strip(),
        "pendapatan": r["Rata- rata uang saku / pendapatan perbulan"].strip(),
        "LK": round(lk, 4),
        "GF": round(gf, 4),
        "PP": round(pp, 4),
        "MK": round(mk, 4),
        "SK": round(sk, 4),
    })

for col in ["LK", "GF", "PP", "MK", "SK"]:
    print(col, stats([rec[col] for rec in records]))

vars_list = ["LK", "GF", "PP", "MK", "SK"]
print("Correlation Matrix:")
for v1 in vars_list:
    print(v1, [corr([r[v1] for r in records], [r[v2] for r in records]) for v2 in vars_list])

out_dir = Path("d:/semester9/SKRIPSI/deploySkripsi/data")
out_dir.mkdir(parents=True, exist_ok=True)
with open(out_dir / "respondents_123.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "tahun", "gender", "kesibukan", "pendapatan", "LK", "GF", "PP", "MK", "SK"])
    writer.writeheader()
    writer.writerows(records)
print("Saved respondents_123.csv")
