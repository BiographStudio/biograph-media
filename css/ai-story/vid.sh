# καρέ → loop: πτώση, στάση, σβήσιμο. Ανάλυση 1080x1920
cd ~/w/cloth; O=/mnt/project-files/capabilities/ai-story/m
go(){ # φάκελος πρώτο αριθμός_καρέ όνομα extra
 local d=$(python3 -c "print($3/24)")
 nice ffmpeg -v error -y -framerate 24 -start_number $2 -i $1/%03d.png -frames:v $4 -vf "$5scale=1080:1920:flags=lanczos,noise=alls=2:allf=t,format=yuv420p" -c:v libx264 -profile:v high -level 4.1 -crf 17 -preset slow -movflags +faststart $O/$6.mp4; }
go v_none 0 69 120 "tpad=stop_mode=clone:stop_duration=2.2,fade=t=in:st=0:d=0.25,fade=t=out:st=4.45:d=0.5," c-none
go v_chair 8 82 120 "tpad=stop_mode=clone:stop_duration=2,fade=t=out:st=4.45:d=0.5," c-chair
