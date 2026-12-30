import pandas as pd, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from pathlib import Path
BASE=Path(__file__).parent if '__file__' in globals() else Path('/home/hatch/workspace/proactivity/airbnb-barcelona-portfolio')
df=pd.read_csv(BASE/'data/listings.csv.gz',low_memory=False)
df['price_eur']=pd.to_numeric(df.price.astype(str).str.replace(r'[$,]','',regex=True),errors='coerce')
g=df.groupby(['neighbourhood_cleansed','neighbourhood_group_cleansed']).agg(
 listings=('id','count'),median_price=('price_eur','median'),
 median_minimum_nights=('minimum_nights','median'),total_reviews=('number_of_reviews','sum'),
 median_availability=('availability_365','median')).reset_index()
g=g[(g.listings>=30)&g.median_price.notna()&g.median_minimum_nights.notna()].copy()
g.to_csv(BASE/'output/neighbourhood_bubble.csv',index=False)
colors={'Eixample':'#e11d48','Ciutat Vella':'#7c3aed','Sants-Montjuïc':'#0f766e','Sant Martí':'#0284c7','Gràcia':'#f59e0b','Sarrià-Sant Gervasi':'#65a30d','Horta-Guinardó':'#db2777','Les Corts':'#0891b2','Sant Andreu':'#9333ea','Nou Barris':'#57534e'}
rng=np.random.default_rng(7)
g['y']=g.median_minimum_nights+rng.normal(0,.55,len(g))
g['x']=g.median_price+rng.normal(0,1.2,len(g))
fig,ax=plt.subplots(figsize=(16,9),dpi=200)
fig.patch.set_facecolor('white'); ax.set_facecolor('#f8fafc')
fig.suptitle('Precio, estancia mínima y demanda por barrio',fontsize=26,fontweight='bold',color='#0f172a',x=.055,ha='left',y=.97)
fig.text(.055,.918,'Cada burbuja = un barrio (≥30 anuncios) · Tamaño = reseñas acumuladas, proxy de demanda · NO son reservas ni noches alojadas',fontsize=13.5,color='#64748b')
# bands
ax.axhspan(0,7,color='#ccfbf1',alpha=.55,zorder=0)
ax.axhspan(26,36,color='#ede9fe',alpha=.65,zorder=0)
ax.text(62,5.6,'ESTANCIA CORTA\nmediana 2–3 noches',fontsize=11,fontweight='bold',color='#0f766e',va='center')
ax.text(58,34.6,'ESTANCIA LARGA\nmediana ≈31 noches',fontsize=11,fontweight='bold',color='#6d28d9',va='center')
for dist,sub in g.groupby('neighbourhood_group_cleansed'):
    ax.scatter(sub.x,sub.y,s=70+1900*np.sqrt(sub.total_reviews/g.total_reviews.max()),c=colors[dist],alpha=.72,edgecolors='white',linewidths=1.2,label=dist,zorder=3)
labels=['la Dreta de l\'Eixample','la Sagrada Família','la Vila de Gràcia','el Raval','el Barri Gòtic','Sant Pere, Santa Caterina i la Ribera','la Barceloneta']
offsets={'la Dreta de l\'Eixample':(8,10),'la Sagrada Família':(8,-16),'la Vila de Gràcia':(-70,12),'Sant Antoni':(8,12),'el Poble Sec':(-62,-18),'el Raval':(10,8),'el Barri Gòtic':(10,-15),'Sant Pere, Santa Caterina i la Ribera':(10,10),'la Barceloneta':(-72,8),'el Poblenou':(10,10),'la Vila Olímpica del Poblenou':(-95,12)}
for _,r in g[g.neighbourhood_cleansed.isin(labels)].iterrows():
    dx,dy=offsets[r.neighbourhood_cleansed]
    short=r.neighbourhood_cleansed.replace('Sant Pere, Santa Caterina i la Ribera','Sant Pere i la Ribera')
    ax.annotate(f"{short}\n{r.median_price:.0f} € · {r.total_reviews:,.0f} reseñas".replace(',','.'),(r.x,r.y),xytext=(dx,dy),textcoords='offset points',fontsize=10,fontweight='bold',color='#0f172a',zorder=5,
      bbox=dict(boxstyle='round,pad=0.25',fc='white',ec='#cbd5e1',alpha=.93),arrowprops=dict(arrowstyle='-',color='#94a3b8',lw=.8))
ax.set_xlim(55,292); ax.set_ylim(-1.5,37)
ax.set_xlabel('Precio mediano por noche (€) →',fontsize=13,fontweight='bold')
ax.set_ylabel('Noches mínimas exigidas (mediana del barrio) →',fontsize=13,fontweight='bold')
ax.set_yticks([2,3,5,10,15,20,25,31,35]); ax.grid(color='white',lw=1.2); ax.set_axisbelow(True)
for s in ['top','right']: ax.spines[s].set_visible(False)
# district legend + size legend
handles=[Line2D([0],[0],marker='o',color='w',markerfacecolor=c,markersize=11,label=k) for k,c in colors.items()]
leg1=ax.legend(handles=handles,title='Distrito',loc='center',bbox_to_anchor=(.52,.50),ncol=5,fontsize=10,title_fontsize=11,framealpha=.95)
ax.add_artist(leg1)
size_handles=[Line2D([0],[0],marker='o',color='w',markerfacecolor='#94a3b8',alpha=.7,markersize=np.sqrt(70+1900*np.sqrt(v/g.total_reviews.max()))/2.2,label=f'{v:,.0f}'.replace(',','.')) for v in [10000,50000,200000]]
ax.legend(handles=size_handles,title='Reseñas acumuladas',loc='upper right',fontsize=10,title_fontsize=11,framealpha=.95)
fig.text(.055,.025,'Fuente: Inside Airbnb 17/09/2026 (CC BY 4.0). El snapshot no contiene reservas ni noches reales; reseñas = proxy histórico de demanda. Puntos con jitter vertical para separar barrios.',fontsize=10.5,color='#64748b')
fig.subplots_adjust(left=.07,right=.98,top=.87,bottom=.1)
out=BASE/'charts/07_bubble_price_min_nights_reviews.png'
fig.savefig(out,facecolor='white'); print(out, len(g))
