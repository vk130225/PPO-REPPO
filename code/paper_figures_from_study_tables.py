"""Re-draw the paper's result figures and write the result tables as CSV.

IMPORTANT: every number in this script is TRANSCRIBED from the slides of
MyCobot280Pi_Comparison_Study.pptx (26 real-arm moves, 325 real states,
72 simulated scenarios, 300-episode training curves). This script only plots
and tabulates them. The raw logs and the programs that produced them are not
part of this script.
Run:  python paper_figures_from_study_tables.py
"""
import os, csv
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
(ROOT/"results"/"figures").mkdir(parents=True, exist_ok=True)
(ROOT/"results"/"tables").mkdir(parents=True, exist_ok=True)
(ROOT/"paper"/"figs").mkdir(parents=True, exist_ok=True)
os.chdir(ROOT)
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
plt.rcParams.update({'font.family':'serif','font.serif':['Times New Roman','Liberation Serif','DejaVu Serif'],'font.size':8,'axes.linewidth':0.6,'axes.labelsize':8,'legend.fontsize':7,'xtick.labelsize':7,'ytick.labelsize':7,'savefig.dpi':300})
G='#7f7f7f'; B='#1f4e9c'; O='#d9822b'; T='#2a8c82'; R='#b23a3a'; K='#222222'
W=3.45
# ---- Fig real arm
moves=['J1','J2','J3','J4','J5','J6']
fin=[0.74,0.61,0.23,0.08,0.12,0.52,0.76,0.52,0.65,1.05,0.72,0.79, 0.74,0.70,0.23,0.43,0.12,0.52,0.76,0.52,0.65,0.96,0.72,0.70, 1.00,0.96]
rate=[14.8,15.8,13.5,14.6,14.6,15.0,14.5,19.6,13.1,13.8,14.5,15.1,15.0,14.4,15.3,15.9,14.8,14.7,14.4,14.4,14.0,14.1,14.0,14.4,14.4,14.3]
cols=[]
for i in range(26):
    j = 6 if i>=24 else (i%12)//2
    cols.append([B,O,T,R,'#8e5ea2','#555555','#000000'][j])
fig,ax=plt.subplots(2,1,figsize=(W,3.2),sharex=True)
x=np.arange(26)
ax[0].bar(x,fin,color=cols,width=0.75); ax[0].axhline(0.61,color=K,ls='--',lw=0.7); ax[0].text(0,1.33,'- - mean 0.61 degrees',ha='left',fontsize=6.5)
ax[0].set_ylabel('Final error (degrees)'); ax[0].set_ylim(0,1.5)
ax[1].bar(x,rate,color=cols,width=0.75); ax[1].axhline(14.73,color=K,ls='--',lw=0.7); ax[1].set_ylabel('Rate (degrees per second)'); ax[1].set_ylim(0,23)
ax[1].text(0,20.3,'- - mean 14.7 degrees per second',ha='left',fontsize=6.5)
labs=['J1o','J1b','J2o','J2b','J3o','J3b','J4o','J4b','J5o','J5b','J6o','J6b']*2+['ALLo','ALLb']
ax[1].set_xticks(x); ax[1].set_xticklabels(labs,rotation=90,fontsize=5.5)
for a in ax: a.spines[['top','right']].set_visible(False)
fig.tight_layout(pad=0.3); fig.savefig('paper/figs/fig_real.pdf'); plt.close()
# ---- Fig gate pass rate
names=['Fixed\nnominal','Fixed\nstiff','PPO\ndirect','REPPO\ndirect','MLP\ncandidate','Gate\noutput']
pas=[100,100,0,69.54,73.85,100]
fig,ax=plt.subplots(figsize=(W,1.9))
b=ax.bar(range(6),pas,color=[G,G,R,R,O,T],width=0.65)
for i,v in enumerate(pas): ax.text(i,v+2,f'{v:.1f}' if 0<v<100 else f'{v:.0f}',ha='center',fontsize=7)
ax.set_xticks(range(6)); ax.set_xticklabels(names,fontsize=6.5); ax.set_ylabel('States passing (percent)'); ax.set_ylim(0,115)
ax.spines[['top','right']].set_visible(False); fig.tight_layout(pad=0.3); fig.savefig('paper/figs/fig_gate.pdf'); plt.close()
# ---- Fig sim
c=['Fixed\nnominal','PPO','REPPO','Full\npipeline','Fixed\nstiff']
rms=[6.0008,7.3529,7.8787,5.0545,2.3975]; pk=[17.113,20.148,20.367,13.674,7.261]
fig,ax=plt.subplots(1,2,figsize=(W,1.9))
cc=[G,R,R,T,G]
for a,v,t in zip(ax,[rms,pk],['RMS Cartesian error (mm)','Peak Cartesian error (mm)']):
    a.bar(range(5),v,color=cc,width=0.7)
    for i,y in enumerate(v): a.text(i,y+0.02*max(v),f'{y:.2f}',ha='center',fontsize=6)
    a.set_xticks(range(5)); a.set_xticklabels(c,fontsize=5.5); a.set_title(t,fontsize=7); a.spines[['top','right']].set_visible(False); a.set_ylim(0,max(v)*1.15)
fig.tight_layout(pad=0.3); fig.savefig('paper/figs/fig_sim.pdf'); plt.close()
# ---- Fig training
ep=np.arange(25,301,25)
ppo=[-47.69,-82.17,-74.06,-58.34,-64.98,-72.57,-54.92,-73.17,-75.57,-71.50,-53.61,-75.31]
rep=[-74.02,-76.44,-59.62,-41.95,-82.03,-68.57,-66.77,-75.24,-57.92,-63.89,-45.24,-59.80]
kp=[0.01340,0.00571,0.00450,0.00754,0.00798,0.00569,0.00906,0.00610,0.00515,0.00388,0.00612,0.00290]
kr=[0.2637,0.3993,0.3268,0.4004,0.4169,0.3158,0.2981,0.3542,0.4675,0.3045,0.1197,0.0633]
fig,ax=plt.subplots(2,1,figsize=(W,3.0),sharex=True)
ax[0].plot(ep,ppo,'-o',color=R,ms=3,lw=1,label='PPO'); ax[0].plot(ep,rep,'-s',color=B,ms=3,lw=1,label='REPPO')
ax[0].set_ylabel('Filtered episode return'); ax[0].legend(frameon=False,loc='lower right',ncol=2)
ax[1].semilogy(ep,kp,'-o',color=R,ms=3,lw=1); ax[1].semilogy(ep,kr,'-s',color=B,ms=3,lw=1)
ax[1].axhline(0.1,color=K,ls='--',lw=0.7); ax[1].text(30,0.115,'REPPO KL target 0.1',fontsize=6.5)
ax[1].set_ylabel('Policy-update KL divergence'); ax[1].set_xlabel('Episode number')
for a in ax: a.spines[['top','right']].set_visible(False)
fig.tight_layout(pad=0.3); fig.savefig('paper/figs/fig_train.pdf'); plt.close()

# ---- also keep copies of the figures under results/ and write tables
import shutil
for n in ("fig_real","fig_gate","fig_sim","fig_train"):
    shutil.copy(f"paper/figs/{n}.pdf", f"results/figures/{n}.pdf")
def wr(name, header, rows):
    with open(f"results/tables/{name}.csv","w",newline="") as f:
        w=csv.writer(f); w.writerow(header); w.writerows(rows)
wr("real_arm_per_joint",["joint","travel_deg","rate_deg_s","rise_s","final_err_deg","cross_axis_deg","peak_torque_Nm_model_estimate"],
   [["J1",29,15.0,1.57,0.70,0.09,0.02],["J2",30,14.8,1.63,0.24,1.22,0.25],["J3",30,14.8,1.62,0.32,0.44,0.10],
    ["J4",31,15.7,1.59,0.64,0.52,0.02],["J5",29,13.8,1.70,0.83,0.09,0.01],["J6",39,14.5,2.17,0.73,0.09,0.01],["All six",45,14.3,2.49,0.98,"",0.32]])
delay=[0.39,0.59,0.48,0.45,0.28,0.62,0.22,0.91,0.44,0.33,0.55,0.67,0.53,0.39,0.55,0.44,0.44,0.41,0.33,0.26,0.48,0.45,0.36,0.64,0.34,0.44]
hz=[7.4,8.7,8.1,9.0,8.7,8.1,7.3,9.6,6.7,6.0,7.2,5.4,5.0,8.2,7.4,8.5,8.7,7.4,7.1,5.7,5.3,7.7,4.5,6.8,7.2,9.2]
wr("real_arm_26_moves",["move","final_error_deg","rate_deg_s","delay_s","encoder_hz"],
   [[l,a,b,c,d] for l,a,b,c,d in zip(labs,fin,rate,delay,hz)])
wr("gate_325_real_states",["gains","pass_percent"],list(zip(["Fixed nominal","Fixed stiff","PPO direct","REPPO direct","MLP candidate","Gate output"],pas)))
wr("simulation_72_scenarios",["controller","rms_mm","peak_mm"],list(zip(["Fixed nominal","PPO","REPPO","Full pipeline","Fixed stiff"],rms,pk)))
wr("training_curves_25ep_means",["episode","ppo_return","reppo_return","ppo_kl","reppo_kl"],list(zip(ep,ppo,rep,kp,kr)))
print("figures and tables written")
