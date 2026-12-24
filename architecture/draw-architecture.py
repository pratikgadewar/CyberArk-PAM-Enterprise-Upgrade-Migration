"""Regenerate the independent conceptual planning diagram (matplotlib)."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = plt.subplots(figsize=(15, 8.1), dpi=150)
fig.patch.set_facecolor("#F5F7FA")
ax.set_xlim(0, 15); ax.set_ylim(0, 8.1); ax.axis("off")
ink="#153746"; teal="#206E72"; muted="#48616B"; line="#9AB4BF"
def card(x,y,w,h,heading,detail,fill="#FFFFFF", edge=line, color=ink):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.04,rounding_size=0.14",
                                linewidth=1.25,facecolor=fill,edgecolor=edge))
    ax.text(x+.20,y+h-.27,heading,fontsize=13,fontweight="bold",color=color,va="top")
    ax.text(x+.20,y+h-.67,detail,fontsize=10.5,color=color,va="top",linespacing=1.35)

def arrow(x1,y1,x2,y2,c="#597A8A"):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle="-|>",mutation_scale=13,
                                 linewidth=1.4,color=c,shrinkA=1,shrinkB=1))

ax.text(.48,7.58,"CyberArk PAM  |  Upgrade & migration planning",fontsize=25,fontweight="bold",color=ink)
ax.text(.50,7.17,"Conceptual dependency map and evidence-based change gates",fontsize=13,color=teal)
ax.text(.50,6.76,"TECHNICAL DEPENDENCIES",fontsize=11,fontweight="bold",color=teal)
card(.50,5.08,3.15,1.37,"Access & applications","Authorized users, identity\nintegration and clients")
card(4.10,5.08,3.35,1.37,"PAM services","PVWA · CPM · PSM\nCP / CCP integrations")
card(7.90,5.08,3.18,1.37,"Digital Vault","Authoritative service\nIntegrity and access controls")
card(11.53,5.08,2.97,1.37,"HA / DR","Replication, recoverability\nand owner review","#E7F0F0")
arrow(3.65,5.76,4.10,5.76);arrow(7.45,5.76,7.90,5.76);arrow(11.08,5.76,11.53,5.76)
ax.text(.52,4.70,"Dependencies only — not physical topology, port mapping or component upgrade order.",fontsize=10.5,color=muted)
ax.text(.50,4.22,"CHANGE CONTROL FLOW",fontsize=11,fontweight="bold",color=teal)
card(.50,2.62,3.02,1.29,"Assess","Inventory and version\nreview; define impact")
card(3.91,2.62,3.02,1.29,"Rehearse","Approved test plan and\nrecovery evidence")
card(7.32,2.62,3.21,1.29,"Human decision","Review mandatory gates;\nauthorize or hold","#E7F0F0")
card(10.92,2.62,3.58,1.29,"Controlled change","Follow approved vendor plan;\nvalidate each checkpoint")
arrow(3.52,3.27,3.91,3.27);arrow(6.93,3.27,7.32,3.27);arrow(10.53,3.27,10.92,3.27)
card(7.32,.64,3.21,1.30,"Hold & escalate","Missing evidence or failed\nchecks: no further change","#FBF0DF","#CFAD78","#73532A")
card(10.92,.64,3.58,1.30,"Validate & hand over","UAT · security controls\nmonitoring · recovery readiness","#DCECE9","#81ABA6",ink)
arrow(8.925,2.62,8.925,1.94,"#B69057");arrow(12.71,2.62,12.71,1.94,teal)
ax.text(.54,1.69,"Decision principle",fontsize=14,fontweight="bold",color=teal)
ax.text(.54,1.28,"REVIEW_READY is not production approval.\nA failed checkpoint requires a reviewed decision.",fontsize=12,color=ink,va="top",linespacing=1.4)
ax.text(.52,.20,"Independent portfolio reference  •  No live system or actual upgrade represented",fontsize=10,color=muted)
fig.subplots_adjust(left=0,right=1,bottom=0,top=1)
fig.savefig(Path(__file__).with_name("upgrade-reference.png"), facecolor=fig.get_facecolor())
