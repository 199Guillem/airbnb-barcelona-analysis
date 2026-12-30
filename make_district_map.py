import pandas as pd, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib.lines import Line2D
from pathlib import Path
BASE=str(Path(__file__).parent)+'/'
df=pd.read_csv(BASE+'data/listings.csv.gz',usecols=['neighbourhood_group_cleansed','latitude','longitude'])
d=pd.read_csv(BASE+'output/districts.csv')
cent=df.groupby('neighbourhood_group_cleansed').agg(lat=('latitude','median'),lon=('longitude','median')).reset_index()
d=d.merge(cent,left_on='neighbourhood_group_cleansed',right_on='neighbourhood_group_cleansed')
TEAL='#0f766e'; CORAL='#e11d48'; DARK='#0f172a'; GREY='#64748b'
fig=plt.figure(figsize=(16,9),dpi=200)
fig.patch.set_facecolor('white')
gs=fig.add_gridspec(1,2,width_ratios=[1.25,1],wspace=.18,left=.045,right=.975,top=.86,bottom=.09)
ax=fig.add_subplot(gs[0]); ax2=fig.add_subplot(gs[1])
fig.suptitle('¿Dónde están los anuncios de Airbnb en Barcelona?',fontsize=25,fontweight='bold',color=DARK,x=.045,ha='left',y=.97)
fig.text(.045,.915,'Cada burbuja está en la posición mediana de su distrito · Tamaño = número de anuncios · 15.236 anuncios',fontsize=13.5,color=GREY)
# faint context dots
ax.scatter(df.longitude,df.latitude,s=1.2,c='#cbd5e1',alpha=.35,linewidths=0,zorder=1)
# sea hint
ax.text(2.213,41.363,'MAR MEDITERRÁNEO →',fontsize=10,color='#0369a1',ha='center',va='center',fontweight='bold',rotation=-38)
# bubbles area proportional
for _,r in d.iterrows():
    col=CORAL if r.neighbourhood_group_cleansed in ['Eixample','Ciutat Vella'] else TEAL
    ax.scatter([r.lon],[r.lat],s=350+5200*r.listings/d.listings.max(),c=col,edgecolors='white',linewidths=2,alpha=.88,zorder=3)
# manual labels: name, dx, dy, ha
labels={
'Eixample':(-.013,-.002,'right'),'Ciutat Vella':(.010,-.006,'left'),
'Sants-Montjuïc':(-.002,-.011,'center'),'Sant Martí':(.008,.009,'center'),
'Gràcia':(.012,.007,'left'),'Sarrià-Sant Gervasi':(-.004,.013,'center'),
'Horta-Guinardó':(-.008,.006,'right'),'Les Corts':(-.006,-.008,'right'),
'Sant Andreu':(.006,.006,'left'),'Nou Barris':(.006,.004,'left')}
for _,r in d.iterrows():
    dx,dy,ha=labels[r.neighbourhood_group_cleansed]
    txt=f"{r.neighbourhood_group_cleansed}\n{r.listings:,.0f} · {r.share_pct:.1f}%".replace(',','.')
    ax.annotate(txt,(r.lon,r.lat),xytext=(r.lon+dx,r.lat+dy),ha=ha,va='center',fontsize=10.5,fontweight='bold',color=DARK,zorder=5,
      bbox=dict(boxstyle='round,pad=0.25',fc='white',ec='#cbd5e1',alpha=.92),
      arrowprops=dict(arrowstyle='-',color='#94a3b8',lw=.8,connectionstyle='arc3,rad=0'))
ax.set_xlim(2.095,2.225); ax.set_ylim(41.345,41.455); ax.set_aspect(1.32)
ax.set_xticks([]); ax.set_yticks([])
for s in ax.spines.values(): s.set_color('#cbd5e1')
ax.set_title('Mapa por distritos (posición real aproximada)',fontsize=15,fontweight='bold',color=DARK,loc='left',pad=10)
ax.annotate('',xy=(2.216,41.448),xytext=(2.216,41.436),arrowprops=dict(arrowstyle='-|>',color=DARK,lw=2))
ax.text(2.216,41.451,'N',ha='center',fontsize=13,fontweight='bold')
# legend sizes
legend=[Line2D([0],[0],marker='o',color='w',markerfacecolor=CORAL,markersize=22,label='Centro: Eixample + Ciutat Vella = 59,7%'),
Line2D([0],[0],marker='o',color='w',markerfacecolor=TEAL,markersize=13,label='Resto de distritos'),
Line2D([0],[0],marker='o',color='w',markerfacecolor='#cbd5e1',markersize=5,label='Anuncios individuales (fondo)')]
ax.legend(handles=legend,loc='lower left',fontsize=10,frameon=True,facecolor='white',framealpha=.95)
# ranking bars
dd=d.sort_values('listings')
colors=[CORAL if x in ['Eixample','Ciutat Vella'] else TEAL for x in dd.neighbourhood_group_cleansed]
ax2.barh(dd.neighbourhood_group_cleansed,dd.listings,color=colors,height=.62)
for i,(_,r) in enumerate(dd.iterrows()):
    ax2.text(r.listings+110,i,f"{r.listings:,.0f}  ({r.share_pct:.1f}%)".replace(',','.'),va='center',fontsize=11,fontweight='bold',color=DARK)
ax2.set_xlim(0,7600); ax2.set_xlabel('Anuncios',fontsize=12); ax2.tick_params(labelsize=11.5)
ax2.set_title('Ranking: anuncios y % del total',fontsize=15,fontweight='bold',color=DARK,loc='left',pad=10)
ax2.grid(axis='x',color='#e2e8f0',lw=.8); ax2.set_axisbelow(True)
for s in ['top','right']: ax2.spines[s].set_visible(False)
ax2.annotate('6 de cada 10 anuncios\nestán en solo 2 distritos',xy=(5845,9),xytext=(3600,7.2),fontsize=13,fontweight='bold',color=CORAL,
 arrowprops=dict(arrowstyle='->',color=CORAL,lw=2),bbox=dict(boxstyle='round,pad=0.4',fc='#fff1f2',ec='#fecdd3'))
fig.text(.045,.025,'Fuente: Inside Airbnb, snapshot 17/09/2026 (CC BY 4.0). Coordenadas difuminadas; burbujas en la mediana geográfica de cada distrito.',fontsize=10,color=GREY)
out=BASE+'charts/05_district_map.png'
fig.savefig(out,bbox_inches='tight',facecolor='white')
print(out)
