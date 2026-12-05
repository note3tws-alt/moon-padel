import os,re,shutil
C='/mnt/project-files/moon-padel/instagram-plan/creatives/png'
OUT='/mnt/project-files/moon-padel/instagram-plan/posters'
shutil.rmtree(OUT,ignore_errors=True)
NAMES={'P01-teaser-rising':'Teaser - Something is rising','P02-teaser-big-screen':'Teaser - Your name on the big screen','P03-teaser-numbers':'Teaser - One night do the maths','P04-teaser-secret-round':'Teaser - Scores locked','P05-reveal':'Reveal - Padel nights where every point counts','P08-find-your-league':'Find your league','P10-story-join-mission':'Story - Join the mission','P11-story-league-quiz':'Story - Which league are you','P12-first-night-poster':'First night poster','P13-story-founding-16':'Story - The founding players','P09-story-countdown-tonight':'Story - Tonight','L01-event-poster-d':'Event poster - D League','L02-event-poster-c':'Event poster - C League','L16-ad-start-at-d':'Ad start in the D League','L18-reel-cover-reveal':'Spare reel cover - reveal','L19-reel-cover-americano':'Spare reel cover - americano','L20-reel-cover-first-night':'Spare reel cover - first night','L09-leaderboard-month':'Leaderboard of the month'}
out=[]
for f in sorted(os.listdir(C)):
    if f.startswith('_') or not f.endswith('.png'): continue
    b=f[:-4]
    if b.startswith('P09-story-countdown-') and b!='P09-story-countdown-tonight': continue
    m=re.match(r'P06-how-(\d\d)-(.*)',b); n=re.match(r'P07-medals-(\d\d)-(.*)',b)
    if b in NAMES: nm=NAMES[b]
    elif m: nm=f'Carousel How a night works - slide {chr(64+int(m.group(1)))} - {m.group(2).replace("-"," ")}'
    elif n: nm=f'Carousel Medal journey - slide {chr(64+int(n.group(1)))} - {n.group(2).replace("-"," ")}'
    else:
        nm=re.sub(r'^[A-Z]\d+[a-z]?-','',b).replace('-',' '); nm=nm[0].upper()+nm[1:]
    sub='Launch' if b[0] in 'PR' else 'After launch'
    if 'reel-cover' in b: sub='Reel covers'
    nm=re.sub(r'\b16\b','sixteen',nm) if 'founding' in nm else nm
    os.makedirs(f'{OUT}/{sub}',exist_ok=True); shutil.copy(f'{C}/{f}',f'{OUT}/{sub}/{nm}.png'); out.append(f'{sub}/{nm}.png')
print('\n'.join(out))
