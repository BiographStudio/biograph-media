cd ~/w/cloth

export OMP_NUM_THREADS=4; mkdir -p s
C="8.2 0 13 .95 30"
for m in silk red chrome velvet gold blue latex clay glass copper linen; do python3 ren.py f_chair.npz 89 $m 720 1280 32 s/f-$m- $C >/dev/null 2>&1; done
python3 ren.py t_house.npz 44 silk 720 1280 32 s/v-house- 9 0 13 .7 30 >/dev/null 2>&1
python3 ren.py b_test.npz 39 black 720 1280 32 s/v-bottle- 7.4 0 13 .7 30 >/dev/null 2>&1
python3 ren.py t_phone.npz 44 silk 720 1280 32 s/v-phone- 8.2 28 13 .7 30 >/dev/null 2>&1
touch s/done
