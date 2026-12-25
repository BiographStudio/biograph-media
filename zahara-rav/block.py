# Φτιάχνει το code block «REELS: ΡΑΒΔΩΣΕΙΣ» της σελίδας Zahara. python3 block.py <en|el> <βάση url videos>
import sys
def block(lang,base):
    col,sec,txt,nxt={'en':('6af4c1ca4945ca6cf249e8ea','6af4c1ca4945ca6cf249f004','a1b2c3d4e5f607180401','6af4c1ca4945ca6cf249f005'),
      'el':('6b113d64727bc93e63b93046','6b113d64727bc93e63b93056','b7e8c49e8d1d95c1d5e9','6b113d64727bc93e63b9305a')}[lang]
    P=f'html body#collection-{col}:not(#r1):not(#r2) #page '
    S=P+f'.page-section[data-section-id="{sec}"]'
    return f'''<style>
/* ZAHARA REELS: ΡΑΒΔΩΣΕΙΣ (25 DEC). Λευκό section, η λέξη Reels είναι μέσα στο video, το κείμενο από κάτω. Μόνο αυτό το section. */
{S}{{height:auto!important;background:#fff!important}}
{S} .content-wrapper{{position:relative!important;top:auto!important;height:auto!important;min-height:0!important;overflow:visible!important;background:#fff!important;box-shadow:none!important}}
{S} .section-background{{background:#fff!important}}
{S} .content{{height:auto!important}}
{S} .fluid-engine{{animation:none!important;transform:none!important;display:block!important;height:auto!important;margin:0!important;padding:128px 64px!important}}
{S} .fluid-engine>.fe-block{{position:relative!important;width:auto!important;height:auto!important;max-width:none!important;margin:0!important;transform:none!important}}
{S} .fluid-engine{{display:flex!important;flex-direction:column!important;align-items:stretch!important;gap:0!important}}
{S} :is(.fe-block,.sqs-block,.sqs-block-content,.sqs-code-container){{background:none!important}}
{S} .fluid-engine>.fe-block-{txt}{{order:2;margin-top:27px!important}}
{S} .fe-block-{txt} h3{{position:absolute!important;width:1px!important;height:1px!important;margin:0!important;overflow:hidden!important;clip-path:inset(50%)!important}}
{S} .fe-block-{txt} p{{margin:0!important;color:#5c5a55!important;text-align:center!important}}
{P}.page-section[data-section-id="{nxt}"]{{margin-top:0!important}}
{P}.page-section[data-section-id="{nxt}"] .content-wrapper{{box-shadow:none!important}}
{S} .rv{{position:relative;width:min(100%,1156px);aspect-ratio:1920/2376;margin:0 auto;background:#fff url({base}/rav-d.jpg) 0 0/100% 100% no-repeat}}
{S} .rv video{{position:relative;z-index:1;display:block!important;width:100%!important;height:100%!important;object-fit:fill!important}}
@media (max-width:767px){{
{S} .fluid-engine{{padding:88px 20px!important}}
{S} .fluid-engine>.fe-block-{txt}{{margin-top:16px!important}}
{S} .rv{{width:100%;max-width:440px;aspect-ratio:1080/2302;background-image:url({base}/rav-m.jpg)}}
}}
</style><div class="rv"><data class="bio-pl" aria-hidden="true" style="--pm:url({base}/rav-m.jpg);--pd:url({base}/rav-d.jpg)"></data><video autoplay muted loop playsinline webkit-playsinline preload="auto" disablepictureinpicture disableremoteplayback><source media="(max-width:767px)" src="{base}/rav-m-hevc.mp4" type='video/mp4; codecs="hvc1.1.6.L153.90"'><source media="(max-width:767px)" src="{base}/rav-m-h264.mp4" type="video/mp4"><source src="{base}/rav-d-h264.mp4" type="video/mp4"></video></div>'''
if __name__=='__main__': print(block(sys.argv[1],sys.argv[2]))
