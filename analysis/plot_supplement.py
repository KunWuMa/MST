"""Rebuild Figures S1-S4 from the published aggregate tables. Run from any directory."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.lines import Line2D
from matplotlib.ticker import PercentFormatter
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
for ext in ("png", "pdf"):
    (OUT / ext).mkdir(parents=True, exist_ok=True)


def data(name):
    return pd.read_csv(ROOT / "results" / (name + ".csv"), float_precision="round_trip")


plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "DejaVu Sans"],
                     "font.size": 9, "axes.labelsize": 9, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.linewidth": .65, "axes.edgecolor": "#425058",
                     "axes.labelcolor": "#19292f", "text.color": "#17272D", "pdf.fonttype": 42,
                     "legend.frameon": False, "xtick.labelsize": 8.5, "ytick.labelsize": 8.5,
                     "xtick.color": "#2F3C44", "ytick.color": "#2F3C44"})
sites = ["development", "test", "hospital"]
titles = ["Development OOF", "MIMIC-IV test", "Anhui Chest Hospital"]
t = data("Supplement_metrics").pivot(index=["site","model"],columns="cond",values="Brier") * 1000
assert t.shape == (36,14) and not t.isna().any().any()
blue, coral, teal, purple = "#4477AA", "#BC5368", "#258675", "#995097"


def save(fig, number):
    for ext in ("png", "pdf"):
        fig.savefig(OUT / ext / f"Figure_S{number}.{ext}", dpi=500, facecolor="white",
                    metadata={"Creator":"MST supplementary analysis"})
    plt.close(fig)


def grid(ax, axis):
    ax.set_axisbelow(True)
    ax.grid(axis=axis, lw=.5, color="#D8E0E3")
    ax.tick_params(length=2.5, pad=3)


def ablation():
    models = ["Plain", "CleanClean", "SparseOnly", "Aug", "StructuredAug"]
    labels = ["Plain","Dual-clean","Sparse-only","Random aug.","Structured aug."]
    fig, axes = plt.subplots(3, 1, figsize=(7.15,6.95))
    fig.subplots_adjust(top=.881, bottom=.088, left=.20, right=.845, hspace=.69)
    for i, (site, ax) in enumerate(zip(sites, axes)):
        a = t.loc[site].loc[models]
        y = np.arange(5)
        ax.hlines(y, a.natural, a.structured75, color="#A7B5BF", lw=2)
        ax.scatter(a.natural,y,s=35,facecolor="white",edgecolor=blue,lw=1.6,zorder=4,label="Natural inputs")
        ax.scatter(a.structured75,y,s=34,marker="s",color=coral,zorder=4,label="75% structured deletion")
        ax.set_yticks(y,labels)
        ax.set_ylim(4.55,-.55)
        ax.set_xlim((62,78) if i<2 else (37,45))
        ax.set_xticks(np.arange(62,79,2) if i<2 else np.arange(37,46))
        grid(ax,"x")
        ax.spines["left"].set_visible(False)
        ax.tick_params(axis="y",length=0,pad=7)
        ax.text(-.215,1.12,"abc"[i],transform=ax.transAxes,weight="bold",fontsize=12)
        ax.text(0,1.12,titles[i],transform=ax.transAxes,weight="bold",fontsize=10)
        ax.text(1.10,1.12,"Change",ha="center",transform=ax.transAxes,weight="bold")
        for j, change in enumerate(a.structured75-a.natural):
            ax.text(1.10,j,f"+{change:.2f}",ha="center",va="center",transform=ax.get_yaxis_transform())
    axes[-1].set_xlabel("Brier score × 1000")
    fig.legend(*axes[0].get_legend_handles_labels(),loc="upper center",ncol=2,bbox_to_anchor=(.5,1))
    save(fig,1)


def heatmap():
    models = ["Spline","Summary_LR","Summary_XGB","Plain","Aug","FixedFusion","AdaptiveFusion",
              "Summary_LR_Aug","Summary_XGB_Aug","CleanClean","SparseOnly","StructuredAug"]
    labels = ["First-value spline","Summary LR","Summary XGB","Plain GRU-D","Aug. GRU-D","Fixed fusion",
              "Availability fusion","Aug. summary LR","Aug. summary XGB","Dual-clean","Sparse-only","Structured aug."]
    cols = [f"{m}{q}" for m in ("random_timestamp","day","panel_day") for q in (25,50,75)]
    fig, axes = plt.subplots(3,1,figsize=(7.3,8.28))
    fig.subplots_adjust(left=.225,right=.985,top=.924,bottom=.095,hspace=.37)
    # A single continuous scale for all panels, with white at zero.
    cmap = LinearSegmentedColormap.from_list("brier",[(0,"#59ACAA"),(1/15,"#FAFBFC"),
              (4/15,"#F7CEAD"),(9/15,"#D97061"),(1,"#872D4E")],N=751)
    norm = Normalize(-1,14)
    for i, (site,ax) in enumerate(zip(sites,axes)):
        a = t.loc[site].loc[models]
        v = a[cols].sub(a.natural,axis=0).to_numpy()
        assert v.min()>=-1 and v.max()<=14
        im = ax.imshow(v, aspect="auto", cmap=cmap, norm=norm, interpolation="nearest")
        ax.set_xticks(range(9),["25%","50%","75%"]*3)
        ax.set_yticks(range(12),labels)
        ax.xaxis.tick_top()
        ax.tick_params(axis="both",length=0,labelsize=7.7,pad=2.2)
        ax.text(-.27,1.15,"abc"[i],transform=ax.transAxes,weight="bold",fontsize=11)
        ax.text(-.279,1.032,titles[i],transform=ax.transAxes,weight="bold",fontsize=8.1)
        for x,lab in zip([1,4,7],["Timestamp","Day","Panel-day"]):
            ax.text(x,1.145,lab,ha="center",transform=ax.get_xaxis_transform(),weight="bold",fontsize=8.8)
        for y in range(12):
            for x in range(9):
                n = v[y,x]
                txt = f"{n:.2f}".replace("-","−") if abs(n)>=.005 else "0.00"
                ax.text(x,y,txt,fontsize=7.45,ha="center",va="center",color="white" if n>=7.6 else "#152A31")
        for x in np.arange(.5,8): ax.axvline(x,c="white",lw=2.5 if x in (2.5,5.5) else .5)
        for y in np.arange(.5,11): ax.axhline(y,c="#72828A" if y==8.5 else "white",lw=.65)
        for sp in ax.spines.values(): sp.set_visible(False)
    cb = fig.colorbar(im,cax=fig.add_axes([.225,.050,.76,.014]),orientation="horizontal",ticks=[-1,0,2,4,6,8,10,12,14])
    cb.ax.tick_params(labelsize=8,length=2,pad=1)
    cb.outline.set_linewidth(.35)
    cb.set_label("Change in Brier score × 1000 from natural inputs",labelpad=2)
    save(fig,2)


def alert_burden():
    f = data("Table_frozen_alerts")
    f = f[(f.policy=="strict_calibration") & (f.burden_target==.2)]
    d = ["natural","latency1","latency2"]
    models = ["Summary_LR","Summary_XGB","Plain","Aug"]
    colors = [teal,purple,coral,blue]
    names = ["Summary LR","Summary XGB","Plain GRU-D","Aug. GRU-D"]
    fig, axes = plt.subplots(2,2,figsize=(7.3,5.82))
    fig.subplots_adjust(left=.085,right=.985,bottom=.1,top=.839,wspace=.21,hspace=.37)
    for i,site in enumerate(sites[1:]):
        for j,key in enumerate(["alert_rate","death_sensitivity"]):
            ax = axes[i,j]
            grid(ax,"y")
            a = f[f.site==site].pivot(index="condition",columns="model",values=key).loc[d,models]*100
            assert a.notna().all().all()
            for m,model in enumerate(models):
                v = a[model].to_numpy()
                x = np.arange(3)+(m-1.5)*.195
                ax.bar(x,v,color=colors[m],width=.175,label=names[m])
                for xx,vv in zip(x,v):
                    ax.text(xx,vv+1.6,f"{vv:.0f}",ha="center",va="bottom",fontsize=7.4)
            ax.set_xticks(range(3),["Natural","1 day","2 days"])
            ax.set_ylim(0,100)
            ax.set_yticks(range(0,101,20))
            ax.yaxis.set_major_formatter(PercentFormatter(100))
            ax.text(-.16,1.07,"abcd"[i*2+j],transform=ax.transAxes,weight="bold",fontsize=12)
            ax.set_title(titles[i+1],loc="left",weight="bold",fontsize=9.6,pad=8)
            if i==0:
                ax.text(.5,1.24,["Patients flagged","Deaths flagged (sensitivity)"][j],
                        transform=ax.transAxes,fontsize=10,ha="center",weight="bold")
            if i==1: ax.set_xlabel("Reporting delay")
    fig.legend(*axes[0,0].get_legend_handles_labels(),loc="upper center",ncol=4,columnspacing=1.5,handlelength=1.3)
    save(fig,3)


def realized():
    df = data("TableS12_information_loss")
    d = df[df.mechanism.isin(["day","panel_day"])]
    assert len(d)==18 and d.groupby(["site","nominal_pct"]).size().eq(2).all()
    d = d.groupby(["site","nominal_pct"]).mean(numeric_only=True)
    fig,axes = plt.subplots(2,1,figsize=(7.15,6.0))
    fig.subplots_adjust(left=.1,right=.975,bottom=.096,top=.867,hspace=.39)
    for i,(ax,key) in enumerate(zip(axes,["nodes_lost_pct","patients_affected_pct"])):
        grid(ax,"y")
        for j,site in enumerate(sites):
            x = np.arange(3)+(j-1)*.224
            v = d.loc[site].loc[[25,50,75],key].to_numpy()
            ax.bar(x,v,width=.208,color=[teal,blue,coral][j],label=titles[j])
            for xx,vv in zip(x,v):
                ax.text(xx,vv+1.4,f"{vv:.2f}",ha="center",va="bottom",fontsize=8.4)
        ax.set_xticks(range(3),["25%","50%","75%"])
        ax.set_ylim(0,100 if i else 82)
        ax.set_yticks(range(0,101 if i else 81,20))
        ax.yaxis.set_major_formatter(PercentFormatter(100))
        ax.text(-.09,1.075,"ab"[i],transform=ax.transAxes,weight="bold",fontsize=12)
        ax.set_title(["Observed daily nodes lost","Patients with a lost node or a changed value"][i],
                     loc="left",weight="bold",fontsize=10,pad=9)
        if not i:
            for j,q in enumerate([25,50,75]):
                ax.hlines(q,j-.37,j+.37,color="#454C52",ls="--",lw=1.05)
    axes[-1].set_xlabel("Nominal deletion probability")
    handles,labels=axes[0].get_legend_handles_labels()
    fig.legend(handles+[Line2D([0],[0],lw=1.1,color="#454C52",ls="--")],
               ["Development", *labels[1:], "Nominal (a)"],loc="upper center",ncol=4,columnspacing=1.4,handlelength=1.5)
    save(fig,4)


if __name__ == "__main__":
    ablation()
    heatmap()
    alert_burden()
    realized()
