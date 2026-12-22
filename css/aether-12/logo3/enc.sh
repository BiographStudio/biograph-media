# enc.sh <k> <fps in> : εμπρός, στάση, πίσω, στάση
cd ~/ae/r4; k=$1; f=$2; O=/mnt/project-files/fix-website-bugs/aether-12/v3; mkdir -p l$k; rm -f l$k/*; n=0
L=($(ls $k/[0-9][0-9][0-9].png)); N=${#L[@]}; i=0; add(){ ln -s ~/ae/r4/$1 l$k/$(printf %04d $i).png; i=$((i+1)); }
for x in "${L[@]}"; do add $x; done; for ((j=0;j<f*22/10;j++)); do add ${L[N-1]}; done; for ((j=N-2;j>0;j--)); do add ${L[j]}; done; for ((j=0;j<f*8/10;j++)); do add ${L[0]}; done
V=null; [ "$3" ] && V="minterpolate=fps=$3:mi_mode=blend"
ffmpeg -v error -y -framerate $f -i l$k/%04d.png -vf "$V,format=yuv420p" -c:v libx264 -preset slow -crf 17 -level 4.2 -an -movflags +faststart /tmp/$k-m.mp4; cp /tmp/$k-m.mp4 $O/
convert $k/s_poster.png $O/$k-m.jpg 2>/dev/null || convert ${L[N-1]} -quality 90 $O/$k-m.jpg; ls -l $O/$k-m.*
