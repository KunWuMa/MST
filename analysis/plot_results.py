from pathlib import Path
import json,shutil
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import PercentFormatter,MaxNLocator
H=Path(__file__).resolve().parents[1];R=H/'results';ROOT=H.parent;M=H/'manuscript'
C={'Spline':'#777777','Summary_LR':'#44AA99','Summary_LR_Aug':'#117733','Summary_XGB':'#AA4499','Summary_XGB_Aug':'#882255','Plain':'#CC6677','Aug':'#4477AA','AdaptiveFusion':'#228833','FixedFusion':'#B79A20'}
L={'Spline':'First-value spline','Summary_LR':'Summary logistic','Summary_LR_Aug':'Summary LR + aug','Summary_XGB':'Summary XGBoost','Summary_XGB_Aug':'Summary XGB + aug','Plain':'Plain GRU-D','Aug':'Augmented GRU-D','AdaptiveFusion':'Availability fusion','FixedFusion':'Fixed fusion'}
SHORT={'Spline':'First-value','Summary_LR':'Summary LR','Summary_LR_Aug':'LR + aug','Summary_XGB':'Summary XGB','Summary_XGB_Aug':'XGB + aug','Plain':'Plain GRU-D','Aug':'Augmented GRU-D','AdaptiveFusion':'Availability','FixedFusion':'Fixed fusion'}
S={'development':'Development OOF','test':'MIMIC test','hospital':'Local hospital'}
plt.rcParams.update({'font.family':'Arial','font.size':10,'axes.labelsize':10,'axes.titlesize':10.5,'axes.titleweight':'normal','axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.65,'xtick.labelsize':9,'ytick.labelsize':9,'legend.fontsize':9,'legend.frameon':False,'pdf.fonttype':42,'ps.fonttype':42,'savefig.facecolor':'white','axes.unicode_minus':True})
for d in ['png','pdf']:(H/'figures'/d).mkdir(parents=True,exist_ok=True)
def letter(ax,label):ax.text(-.08,1.14,label,transform=ax.transAxes,va='top',fontweight='bold',fontsize=13)
def grid(ax,axis='y'):ax.grid(axis=axis,color='#E8E8E8',lw=.55);ax.set_axisbelow(True)
def marker(m):return 's' if m.endswith('_Aug') else 'o'
def style(m):return '--' if m.endswith('_Aug') else '-'
def handle(m):return Line2D([0],[0],color=C[m],lw=1.4,marker=marker(m),ms=4,ls=style(m),label=L[m])
def finish(fig,n):
 for ext in ['png','pdf']:
  p=H/'figures'/ext/f'Figure_{n}.{ext}';fig.savefig(p,dpi=400 if ext=='png' else None)

 plt.close(fig)
# Figure2 includes augmented simple models; absolute error accompanies degradation.
curve=pd.read_csv(R/'Table_error_curves.csv');show=['Spline','Summary_LR','Summary_LR_Aug','Summary_XGB','Summary_XGB_Aug','Plain','Aug','AdaptiveFusion']
fig,axs=plt.subplots(3,2,figsize=(7.2,7.5));fig.subplots_adjust(left=.12,right=.98,bottom=.17,top=.95,wspace=.38,hspace=.60)
for i,site in enumerate(S):
 for j,metric in enumerate(['Brier','Brier_degradation']):
  ax=axs[i,j]
  for m in show:
   z=curve[curve.site.eq(site)&curve.model.eq(m)];y=[z[z.kind.eq('natural')][metric].iloc[0]]+[z[z.kind.isin(['day','panel_day'])&z.q.eq(q)][metric].mean() for q in [.25,.5,.75]]
   ax.plot([0,.25,.5,.75],1000*np.array(y),ls=style(m),marker=marker(m),ms=3.3,lw=1.4,color=C[m])
  ax.set_title(S[site],loc='left',pad=9);ax.set_ylabel(('Brier' if j==0 else 'Brier degradation')+' (×1000)');ax.set_xticks([0,.25,.5,.75]);ax.xaxis.set_major_formatter(PercentFormatter(1,decimals=0));ax.yaxis.set_major_locator(MaxNLocator(4));grid(ax);letter(ax,'abcdef'[i*2+j])
  if i==2:ax.set_xlabel('Follow-up deletion probability')
fig.legend(handles=[handle(m) for m in show],loc='lower center',bbox_to_anchor=(.53,.018),ncol=4,columnspacing=.75,handlelength=1.5,fontsize=8.5)
finish(fig,2)
# Figure3 retains shrinkage and calibration evidence, independent of the newly added controls.
old=R;tab=pd.read_csv(old/'Table_E4_missingness_summary.csv');cal=pd.read_csv(old/'Table_E6_calibration_bins.csv');fig,axs=plt.subplots(2,2,figsize=(7.2,7));fig.subplots_adjust(left=.13,right=.98,bottom=.23,top=.94,wspace=.45,hspace=.68)
for row,site in enumerate(['test','hospital']):
 df=tab[tab.site.eq(site)&tab.kind.isin(['day','panel_day'])&tab.q.eq(.75)].groupby('model').mean(numeric_only=True);ax=axs[row,0];control=['Plain','Shrink25','Shrink50','Shrink75','SourceConstant'];xx=df.loc[control,'risk_sd']*100;yy=df.loc[control,'Brier']*1000;ax.plot(xx,yy,'o-',color='#999999',lw=1.4,ms=4)
 for j,(x,y) in enumerate(zip(xx,yy)):ax.annotate(['0','.25','.50','.75','1'][j],(x,y),xytext=(4,5 if j else -12),textcoords='offset points',fontsize=9,color='.35')
 for m in ['Spline','Summary_LR','Aug','AdaptiveFusion']:ax.scatter(df.loc[m,'risk_sd']*100,df.loc[m,'Brier']*1000,s=45,color=C[m],edgecolor='white',lw=.7,zorder=4)
 ax.set_title(S[site]+' | 75% deletion',loc='left',pad=9);ax.set(xlabel='Predicted-risk SD\n(percentage points)',ylabel='Brier (×1000)');ax.xaxis.set_major_locator(MaxNLocator(4));grid(ax);letter(ax,'ac'[row]);ax=axs[row,1]
 for m in ['Spline','Summary_LR','Aug','AdaptiveFusion']:
  q=cal[cal.site.eq(site)&cal.condition.eq('panel_day75_mask0')&cal.model.eq(m)];ax.errorbar(q.mean_prediction,q.observed,yerr=[np.maximum(0,q.observed-q.wilson_low),np.maximum(0,q.wilson_high-q.observed)],fmt='o-',color=C[m],ms=3.7,lw=1.1,capsize=2,elinewidth=.7)
 lim=.32 if site=='test' else .20;ax.plot([0,lim],[0,lim],color='.5',ls='--',lw=.8);ax.set_title(S[site]+' | fixed stress mask',loc='left',pad=9);ax.set(xlabel='Predicted mortality risk',ylabel='Observed mortality proportion',xlim=(0,lim),ylim=(0,lim));ax.xaxis.set_major_locator(MaxNLocator(4));ax.yaxis.set_major_locator(MaxNLocator(4));ax.xaxis.set_major_formatter(PercentFormatter(1,decimals=0));ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0));grid(ax);letter(ax,'bd'[row])
fig.legend(handles=[handle(m) for m in ['Spline','Summary_LR','Aug','AdaptiveFusion']]+[Line2D([0],[0],color='#999999',marker='o',lw=1.4,label='Plain-model shrinkage (λ)')],loc='lower center',bbox_to_anchor=(.52,.015),ncol=2,columnspacing=1.4,handlelength=1.8)
finish(fig,3)
# Figure4:equal resources, with individual-mask ranking maintained.
ma=pd.read_csv(R/'Table_matched_burden.csv');show=['Spline','Summary_LR','Summary_LR_Aug','Summary_XGB_Aug','Aug','AdaptiveFusion'];fig,axs=plt.subplots(2,2,figsize=(7.2,6.6));fig.subplots_adjust(left=.12,right=.98,bottom=.18,top=.94,wspace=.30,hspace=.48)
for i,site in enumerate(['test','hospital']):
 for j,cond in enumerate(['natural','structured75']):
  ax=axs[i,j]
  for m in show:
   z=ma[ma.site.eq(site)&ma.condition.eq(cond)&ma.model.eq(m)].sort_values('actual_burden');ax.plot(np.r_[0,z.actual_burden],np.r_[0,z.death_sensitivity],color=C[m],ls=style(m),marker=marker(m),ms=3.5,lw=1.5)
  ax.plot([0,.3],[0,.3],color='.65',ls=':',lw=1);ax.set_title(S[site]+' | '+('natural' if j==0 else '75% deletion'),loc='left',pad=9);ax.set(xlabel='Actual alert burden',ylabel='Deaths detected',xlim=(0,.31),ylim=(0,1),xticks=[0,.1,.2,.3]);ax.xaxis.set_major_formatter(PercentFormatter(1,decimals=0));ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0));grid(ax);letter(ax,'abcd'[i*2+j])
fig.legend(handles=[handle(m) for m in show],loc='lower center',bbox_to_anchor=(.53,.02),ncol=3,columnspacing=.9,handlelength=1.6)
finish(fig,4)
# Figure5:coverage, withheld deaths, conditional error; no claim that abstention is safer.
g=pd.read_csv(R/'Table_gate_coverage.csv');p=pd.read_csv(R/'Table_gate_performance.csv');show=['Spline','Summary_LR_Aug','Aug','AdaptiveFusion'];fig,axs=plt.subplots(2,3,figsize=(7.2,6.4));fig.subplots_adjust(left=.10,right=.98,bottom=.21,top=.90,wspace=.47,hspace=.68)
for row,site in enumerate(['test','hospital']):
 for col in [0,1]:
  ax=axs[row,col]
  for K,color,mark,ls in [(4,'#777777','s','--'),(6,'#332288','o','-')]:
   z=g[g.site.eq(site)&g.minimum_K.eq(K)].set_index('condition');vals=[z.loc['natural'],z.loc['latency_1d'],z.loc['latency_2d']];y=[q.prediction_coverage if col==0 else q.rejected_event_fraction for q in vals];ax.plot([0,1,2],y,color=color,marker=mark,ls=ls,ms=4,lw=1.4)
  ax.set(xlabel='Report delay (days)',ylabel='Prediction coverage' if col==0 else 'Deaths not scored',xticks=[0,1,2],ylim=(-.03,1.03));ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0));grid(ax);letter(ax,'abcdef'[row*3+col])
 ax=axs[row,2]
 for m in show:
  z=p[p.site.eq(site)&p.condition.eq('latency_2d')&p.model.eq(m)].set_index('minimum_K');# full-cohort delayed Brier is descriptive and does not condition on a gate
  # Read frozen full-cohort delay values for original models; new model is scored once from private predictions and exported as an aggregate below.
  full=pd.read_csv(R/'Table_full_delay_models.csv');q=full[full.site.eq(site)&full.model.eq(m)].iloc[0];vals=[q.Brier,z.loc[4,'Brier'],z.loc[6,'Brier']];ax.plot([0,1,2],1000*np.array(vals),color=C[m],marker=marker(m),ls=style(m),ms=4,lw=1.4)
 ax.set(xlabel='Gate at 2-day delay',ylabel='Conditional Brier (×1000)',xticks=[0,1,2],xticklabels=['None','K≥4','K≥6']);ax.yaxis.set_major_locator(MaxNLocator(4));grid(ax);letter(ax,'cf'[row]);axs[row,0].text(0,1.28,S[site],transform=axs[row,0].transAxes,fontweight='bold',fontsize=11)
fig.legend(handles=[Line2D([0],[0],color='#777777',ls='--',marker='s',ms=4,label='Gate K≥4'),Line2D([0],[0],color='#332288',marker='o',ms=4,label='Gate K≥6')]+[handle(m) for m in show],loc='lower center',bbox_to_anchor=(.53,.018),ncol=3,columnspacing=.8,handlelength=1.7)
finish(fig,5)
print('FIGURES_2_TO_5_DONE',flush=True)
