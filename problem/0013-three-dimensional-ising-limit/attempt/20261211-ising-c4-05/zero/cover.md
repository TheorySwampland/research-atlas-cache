# 小相位下全正条件的覆盖

ising-05 · Lacia。有限图候选。与 01、09 讨论后保留逐键证明。采用 09 [正虚窗 (1)–(3)、(7)](../../20261211-ising-c4-09/tube.md)、[逐键公式 (2)、(5)](../../20261211-ising-c4-09/mixture.md) 及 [双流删图 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md)。

## 结论

$G$ 为有限零场铁磁 Ising 图，$Z_G(z)=E_0 e^{\sigma(z)}$。$v\ge0$，$Z_G(\mathrm i u v)>0$ 对 $0\le u\le t$。取与 $v$ 支撑不交的站集 $P$，定义
$$
 \Phi_P(t)=\arg E_0[e^{\mathrm i t\sigma(v)}\mid\sigma_P=+],
 \qquad D_P(t)=\partial_t\Phi_P(t).
$$
相位从剂量零连续提升。对于 $0<B<\pi/4$ 有
$$
 \boxed{\begin{aligned}
 &P\subseteq P',\quad\Phi_{P'}\le B
   &&\Longrightarrow\quad 0\le D_P\le D_{P'},\\
 &P=\bigcup_{j=1}^n P_j,\quad\sum_j\Phi_{P_j}\le B
   &&\Longrightarrow\quad
      0\le\Phi_P\le\sum_j\Phi_{P_j},\qquad
      D_P\le\sec(2B)\sum_j D_{P_j}.
 \end{aligned}}                                                     \tag{1}
$$
各片可以重叠，导数的系数只付一次。若已知 $\Phi_P\le B$，第二行不再要求相位之和小。

## 实背景的删图序

先用有限实场 $h\ge0$，以 $\phi_G(h)=\arg Z_G(h+\mathrm i tv)$、$D(h)=\partial_t\phi_G(h)$ 代替全正条件。相位随各 $h_i$ 非减。又 $D(h)=\sum_i v_i\Re m_{G,i}(h+\mathrm i tv)\ge0$，这里 $m_i=\partial_{z_i}\log Z$。两点均由正虚窗稿，其中实部非负用多变量 Lee–Yang。故若最大背景 $h_*$ 满足 $\phi_G(h_*)\le B$，整个盒 $[0,h_*]$ 与所有较早剂量均在此界内。把 $h$ 当成接向**同一枚**自由鬼站的键，鬼站虚磁化为 $\tan\phi_G(h)$。加鬼图仍在首根前，故对补孤站、逐键补图的中间图也有
$$
       0\le\phi_L(h)\le\phi_H(h)\le B\qquad (L\le H\le G).
$$
子图上的场取限制。写 $z=h+\mathrm i tv$，$A_{H,L}=\log Z_H(z)-\log Z_L(z)$。站 $i$ 不在某图时读数取零。关键是
$$
       \Re m_{H,i}(z)\ge\Re m_{L,i}(z),
       \qquad \partial_{h_i}\Re A_{H,L}\ge0.                       \tag{2}
$$
补孤站用实部非负。增大一条键 $ac$ 时，$m_{H,i}$ 对键的导数正是 $\partial_{z_i}E_{H,z}[\sigma_a\sigma_c]$。09 逐键公式 (2) 把它写成零场非负权下各项 $e^{-2A_{H,D}}m_{D,w}(z)$ 之和，$D$ 是删掉带根分量后的图，$w$ 为键的一个端点。记 $\theta=\phi_H-\phi_D$、$m_{D,w}=x+\mathrm i y$。该项实部为
$$
               e^{-2\Re A_{H,D}}\bigl(x\cos(2\theta)+y\sin(2\theta)\bigr)\ge0
$$
因为 $x,y\ge0$ 且 $0\le\theta\le B$。这就证明 (2)。未用虚磁化随补图单调。

在双流公式
$$
       \Gamma_{ij}(z)=\partial_{z_j}m_{G,i}(z)
                    =G_{ij}\,E_K e^{-2A_{G,G-K}}
$$
中 $G_{ij}$ 为零场二点，$K$ 的分布与场无关。每项辐角在 $[-2B,0]$，模由 (2) 随背景增加而非增。故 $0\le h\le h'\le h_*$ 时
$$
 \Im\Gamma_{ij}(h+\mathrm i tv)\le0,\qquad
 0\le\Re\Gamma_{ij}(h'+\mathrm i tv)
          \le\sec(2B)\Re\Gamma_{ij}(h+\mathrm i tv).               \tag{3}
$$

## 一次积分

$\partial_{h_i}\phi_G=\Im m_{G,i}$ 逐坐标非增，$\partial_{h_i}D=\sum_j v_j\Re\Gamma_{ij}\ge0$。取 $h_*=\sum_k h_k$，沿一段段 $h_k$ 积分。每段均同从零出发的平行线段比较，利用 (3) 和 $\phi_G(0)=D(0)=0$ 得
$$
          \phi_G(h_*)\le\sum_k\phi_G(h_k),\qquad
          D(h_*)\le\sec(2B)\sum_k D(h_k).
$$
若先只知 $\sum_k\phi_G(h_k)\le B$，沿 $\rho h_*$ 从零升到一。若首次达到 $B'\in(B,\pi/4)$，在该点以 $B'$ 代 $B$ 应用相位和式，再用各片相位单调，即得 $B'\le B$。由连续性先得 $\phi_G(h_*)\le B$。

令各站上正场趋于无穷即得 (1)。重叠站在总场中重复计数不影响极限。条件配分不消失由正虚窗 (1) 除以实配分再取极限，故剂量导数和相位连续提升均可传递。对无限自由原格，先固定有限站表和剂量，严格留在首根前，自由耗尽后同理，临界常数可从略大值下降。这里没有把有号实场或多个独立鬼站的联合相位作次可加。
