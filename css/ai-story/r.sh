cd ~/w/cloth; export OMP_NUM_THREADS=4
MARK=1.6 python3 ren.py h_mark.npz 10-90 silk 720 1280 20 v_mark/ 8.2 0 13 .95 30 > r3.log 2>&1
bash st.sh
