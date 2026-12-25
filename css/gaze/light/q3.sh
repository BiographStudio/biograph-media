export BOTH=1
r(){ python3 $1 $2 $3 $4 k-$5.png && python3 post.py k-$5.png K-$5.png && python3 post.py k-$5-r.png K-$5-r.png; }
r light3.py 1080 1920 24 eye-m; r light3.py 2400 1350 22 eye-d
r web3.py 1080 1920 20 web-m; r web3.py 2000 1125 20 web-d; touch K3done
