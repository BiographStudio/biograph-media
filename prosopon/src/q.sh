source /tmp/w/e6h.sh; P=/tmp/px; M=/tmp/q; X="-c:v libx264 -preset medium -pix_fmt yuv420p -an -movflags +faststart -color_primaries bt709 -color_trc bt709 -colorspace bt709 -profile:v high -level 5.1 -maxrate 16M -bufsize 24M"
R="format=gray,curves=all='0/0 .12/.02 .30/.27 .5/.52 .8/.9 1/1',format=gbrp,curves=r='0/.03 .3/.50 .6/.78 1/1':g='0/.002 .45/.03 .75/.30 1/.90':b='0/.006 .45/.05 .75/.30 1/.86'"
B="format=gbrp,curves=r='0/.02 .5/.47 1/.95':g='0/.02 .5/.455 1/.925':b='0/.026 .5/.445 1/.90',vignette=PI/5"
case $1 in 1) lp $P/b2/6652294.mp4 0.3 "crop=3500:1969:150:0,scale=2560:1440:flags=lanczos,$R" fin 20;;
2) lp $P/9155067.mp4 5.2 "crop=2160:1215:0:1320,scale=2160:1214,$B" mk-breath 19;;
3) lp $P/n/8259628.mp4 5.6 "crop=3840:2160:0:0,scale=2560:1440:flags=lanczos,$G" mk-glass 21;;esac
