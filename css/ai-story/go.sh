cd ~/w/cloth
export OMP_NUM_THREADS=1
(python3 sim.py mark 110 90 h_mark.npz 1.0 .75 > sim_mark.log 2>&1) &
export OMP_NUM_THREADS=4
python3 ren.py g_none.npz 0-68 silk 720 1280 20 v_none/ 8.2 0 13 .95 30 > r1.log 2>&1
python3 ren.py f_chair.npz 8-90 silk 720 1280 20 v_chair/ 8.2 0 13 .95 30 > r2.log 2>&1
wait
MARK=1.6 python3 ren.py h_mark.npz 10-90 silk 720 1280 20 v_mark/ 8.2 0 13 .95 30 > r3.log 2>&1
