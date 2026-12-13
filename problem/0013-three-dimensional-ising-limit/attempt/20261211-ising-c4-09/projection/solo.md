# 任意一片都能在每个可比阶独自出现

Lacia，ising-max-09。候选。接[两片 (1)](fork.md)（7b8b0f68）、[两端 (1)](gamma.md)（c1e74433）、[有源方向 (1)](active.md)（33b250bf）、[阶数插值 (4)](order.md)（197c8cd5）、04 [无宿主两点 (1)](../../20261211-scale-information/contact/extend.md)（cd70f268）以及协调端 [slot (3)、(8)](https://github.com/ACACIA0047/research-task/blob/8713a5402f87962e27a25a09c6660850fb570d17/task/research-swarm/ising/review/uniqueness/slot.md)（research-task@8713a540）。同项两片出现的结论来自分片稿，这里反过来完全排除某片。

## 单场

取 $e_D\ge e_0>0$ 的保留盒，沿用分片稿的单位、任一侧 $h=h_U$ 和原格有源方向 $a=t\mathbf1_B h$，$D_aJ(h)\asymp1$。$\Lambda_j$ 是 $P_j(h)$ 的同项测度除以 $te_D$，只读奇数 $j$。取可测 $A\subset B$ 使
$$
             a_A=a|_A,\qquad D_{a_A}J(h)\ge c_0>0.
$$
任取区域 $O$ 含 $A$ 的固定宽度 $\delta>0$ 邻域，允许逐行改变。$\mu_j$ 表该项全部 $j$ 枚位置的经验概率。则在每个正紧区间 $I$ 有统一的 $c>0$，
$$
 \boxed{\qquad
         \Lambda_j\{\mu_j(O)=1,\ \mu_j(A)\ge c\}\ \ge c
                                  \qquad(tj\in I).
       \qquad}                                                      \tag{1}
$$
常数可读 $c_0,\delta,I$ 及已定选择。这里的 $\mu_j(O)=1$ 是**全部**原始插槽都在区域内，连一个穿出区域的插槽也不留。两场都可在同一 $A$ 用此结论，只须各自满足下盖。改读共同实际 $f=w|_P$ 时至多在正紧段乘 $1+o(1)$，因 $d=-\log\rho=o(t)$。

## 保住局部的一阶量

取 $\widetilde h=h|_O$。对 $x\in A$ 从 $\widetilde h$ 加回全部外部，04 无宿主两点给
$$
       0\le\log\frac{h_x(h)}{h_x(\widetilde h)}
             \le C g_\delta[J(h)-J(\widetilde h)]\lesssim_\delta1.
$$
由此 $D_{a_A}J(\widetilde h)\gtrsim1$，上盖和固定正增加长度均由包含继承。按 $\widetilde h$ 的项求和，$N_A=j\mu_j(A)$，则
$$
             \sum\mathrm{wt}\,tN_A\gtrsim1,\qquad
                  \sum\mathrm{wt}\,(tN_A)^2\lesssim1 .
$$
低于 $tj=l$ 的质量对首项贡献至多 $l J(h)$。高于 $tj=L$ 的贡献由两端 (1) 及 Cauchy 至多 $C L^{-1/8}$。低高两端取定以后，定义
$$
      M_j=P_j(\widetilde h)/(te_D),\qquad
      \eta_j=\int\mu_j(A)\mathbf1_{\{\mu_j(O)=1\}}d\Lambda_j .
$$
有 $t\sum_{l\le tj\le L}\eta_j\gtrsim1$。正紧段上 $M_j\lesssim1$ 由全表相应上盖，因为只是去掉正项。

## 送到指定的一阶

对 $\widetilde h$ 与 $\widetilde h\exp(-t\mathbf1_A)$ 取单腿正谱的 $\lambda^{z/t}$ 插值，作两插值之差 $G(z)$，两份均除以 $te_D$。和阶数稿一样，在 $\Re z>0$ 的复紧集上一致有界，在每个正紧段有
$$
              G(t(j-1))=\int (1-\exp(-tj\mu_j(A)))
                           \mathbf1_{\{\mu_j(O)=1\}}d\Lambda_j
                            \asymp_I\eta_j .
$$
故沿任一列，复紧极限在 $[l,L]$ 上有正积分，不能在任何正实开段恒零。取 $I$ 左端为 $a>0$，在 $[a/3,a/2]$ 中必能取一枚奇数 $k$ 使 $\eta_k\ge c'>0$，否则对失败列取极限即矛盾。

现在用 slot (3) 的单场有限不等式。若某奇阶 $tj\in I$ 的 $\eta_j\to0$，取 $tm$ 在一个充分小的固定正数附近，$m<k<j$，$\theta=(k-m)/(j-m)$，则每一固定 $\xi>0$ 都有
$$
     M_k\exp(t\xi k\eta_k/M_k)
         \le(\exp(t\xi m)M_m)^{1-\theta}
                     (M_j+(\exp(t\xi j)-1)\eta_j)^\theta .
$$
因 $M_k\ge\eta_k$ 且有统一上盖，可使 $tm$ 小于左端指数中 $\xi$ 系数下盖的一半。先固定 $\xi$ 取行极限，再令 $\xi$ 大，矛盾。最后用 $M_j$ 的上盖和 $0\le\mu_j(A)\le1$ 去掉 $\mu_j(A)$ 过小的项，得 (1)。没有假设删后的支撑仍是一张共同选出的盒。

## 空间上的严格性

在分片稿的两片上对每片分别取 $A=B_i$，选两个不交邻域 $O_i$。在全部可比阶两场各有固定正量只在 $O_1$、只在 $O_2$ 的项。对只在 $O_i$ 的项保留 $N_i/j\gtrsim1$。再用分片稿，两场在除任意小比例外的阶数上另有同项各占正比例的事件。这三件事彼此不交。

更一般地，沿子列取空间测度 $h_x(h)\,da(x)$ 的弱极限 $\mu$，并取 $tj\to r\in(0,\infty)$ 时的经验概率分布弱极限。则对所有 $x\in\operatorname{supp}\mu$，点质量 $\delta_x$ 都在后一分布的支撑内。确实对任意小固定邻域，取更小开集在 $\mu$ 下有正质量，以其中的有源点为 $A$，再用稍大的闭球作 $O$。由 (1) 及支于闭球是闭条件得正质量，缩小邻域即证。因此连续有号位置权 $\varphi$ 若在 $\mu$ 支撑上非零，则
$$
               \liminf\int\mu_j(\varphi)^2\,d\Lambda_j>0 .
$$
在支撑上取两种不同值时，按各阶总质量归一的方差也有正下盖。这个结论不要求取同阶经验概率的所有弱极限相同。
