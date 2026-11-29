import matplotlib as m
m.use('Agg')
import matplotlib.pyplot as p
from matplotlib.ticker import MultipleLocator
from matplotlib.patches import Rectangle
from pathlib import Path

FIGURES = Path(__file__).resolve().parent.parent / 'figures'
FIGURES.mkdir(exist_ok=True)
ink='#17374B'; teal='#087B78'; amber='#A55221'; soft='#D1E8E6'; gray='#51626B'
m.rcParams.update({'font.size':8,'font.family':'DejaVu Sans','text.color':ink,'axes.labelcolor':gray,'xtick.color':gray,'ytick.color':gray,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#A7B6B9','pdf.fonttype':42,'axes.linewidth':.65})
def panel(title):
 f,a=p.subplots(figsize=(3.42,2.18));f.subplots_adjust(left=.17,right=.95,top=.78,bottom=.23)
 f.text(.035,.92,title,fontsize=10.6,fontweight='bold',va='center')
 a.tick_params(length=2.5,width=.6,pad=3)
 return f,a
f,a=panel('A floor on billable demand')
a.plot([0,40.8,50],[40.8,40.8,50],color=teal,lw=2.6)
a.plot([0,50],[0,50],ls=':',lw=1,color=gray);a.text(17,12,'Measured peak',color=gray,rotation=20,fontsize=7)
a.plot([30,30],[30,40.8],color=amber,lw=1.3);a.scatter([30,30],[30,40.8],c=[amber,teal],s=21,zorder=4)
a.text(1,44,'40.8 MW billing floor',fontsize=7.7,color=teal);a.set(xlim=(0,51),ylim=(0,56),xlabel='Current measured peak (MW)',ylabel='Demand (MW)');a.set_xticks([0,10,20,30,40,50]);a.set_yticks([0,20,40]);f.savefig(FIGURES / 'Billing.pdf');p.close()
f,a=panel('From initial interest to signed capacity')
f.subplots_adjust(left=.34,right=.81,top=.78,bottom=.19)
for i,(n,c,l) in enumerate([(30,'#8196A1','≈30.0'),(13.023,'#547A8C','13.0'),(5.642,teal,'5.6')]):
 a.barh(2-i,n,color=c,height=.48);a.text(n+.7,2-i,l,va='center',fontsize=8.4,fontweight='bold')
a.set(xlim=(0,34),ylim=(-.5,2.5));a.set_yticks([2,1,0],['Initial requests','Paid studies','Signed contracts']);a.set_xticks([0,10,20,30]);a.tick_params(axis='y',length=0);a.spines['left'].set_visible(False);f.text(.82,.035,'gigawatts',fontsize=7.5,color=gray);f.savefig(FIGURES / 'Ohio_Capacity.pdf');p.close()
f,a=panel('Which sites meet the Dutch definition?')
a.add_patch(Rectangle((10,70),4,30,facecolor=soft,edgecolor='none'));a.plot([10,10],[70,100],ls='--',color=teal);a.plot([10,14],[70,70],color=teal)
a.scatter([11],[80],s=23,color=teal);a.annotate('Example site',(11,80),xytext=(11.22,84),fontsize=7.4);a.text(6.25,49,'Outside the hyperscale definition',fontsize=7.3,color=gray);a.set(xlim=(6,14),ylim=(40,100),xlabel='Built floor area (hectares)',ylabel='Connection (MW)');a.set_xticks([6,8,10,12,14]);a.set_yticks([40,55,70,85,100]);f.savefig(FIGURES / 'Dutch_Siting.pdf');p.close()
