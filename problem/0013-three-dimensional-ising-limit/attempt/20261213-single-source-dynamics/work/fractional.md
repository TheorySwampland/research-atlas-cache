# 零双迹时质心一次幂所需的分数权

沿用[转动稿](trace.md)的 (Z)、[中心窗稿](center.md)及其上游候选。对每条实际切线、充分大而固定的 $j$，写 $v=w_j$，$F=P(1-e^{-x^2})$。对任意固定 Schwartz 窗 $\phi$ 有
$$
 \boxed{\quad
   \mathbb E_v F^{6/5}P(\phi(Lx))
       =c_v^*L^{-1}\int\phi +O_\phi(L^{-1-1/100}),\qquad L\ge1 .
       \quad}                                                       \tag{1}
$$
常数一致于切线。这里 $c_v^*\ge0$。相比中心窗稿，权的指数从二降到 $6/5$。需要 (Z)，不需要回归。故在[单迹波发散稿](centroid.md)的 (Z+) 上，任一固定 $\epsilon>0$ 的 $F\ge\epsilon$ 部分只花 $C\epsilon^{-6/5}$。

## 未加分数权的转动图

取实 Schwartz 窗 $g$，Fourier 支在固定紧环，$g_L(x)=g(Lx)$，$H=P(g_L)$，$\mathcal D_L=(L^2+M^2)^{1/2}$，$J=MS$。先证
$$
             \|\mathcal D_L^{-1}JHv\|\lesssim L^{1/100}.             \tag{2}
$$
在 $1+M^2>L^6$ 用[三分之一负权][ref] (2) 的 $r=0.34$，费用至多
$C L^{3/2-r-3(1-r)}$。在更低质量用转动稿 (9) 及其消矩传递至 $w_j$ 的证明。按该稿取 $A\ge L^2$ 的质量平方带，首带收入 $1+M^2<2L^2$。在 $1+|J|\le (A/L)(2AL)^\delta$ 上，$\mathcal D_L^{-1}|J|$ 至多 $C L^{7\delta}\mathcal D_L/L$，因 $\|\mathcal D_L H v\|\le CL$，取 $\delta=1/1000$ 即够。余带乘 $T/\sqrt A$ 后用 (9)，先固定 $\delta$ 再取阶数充分大与损失充分小，二幂求和为 $O(1)$。消矩近似中的普通范数误差可取任意预定的 $(2ATL)$ 负幂，见转动稿 (9) 后。以上只需固定阶半范数。

## 分数函数上的递推

设 $q=1/5$，$e=L^{-7/10}$。取 $a(t)=t^q$ 于 $t\ge 2e$，在 $t\le e$ 取零，光滑过渡，满足 $|a^{(k)}(t)|\le C_k t^{q-k}$ 于 $t>0$。令 $B=a(F)$，导数取值于 $F$ 时用 $B',B''$。以下 $\mathcal B$ 表示中心窗稿的双交换子，$f(x)=1-e^{-x^2}$。在 $\mathcal D_L$ 的对偶内有
$$
 J B H v
   = B J H v + H B' JFv
          -\tfrac12 H B''\mathcal B(f,f)v
          -B'\mathcal B(f,g_L)v.                                   \tag{3}
$$
取 $a$ 的原函数作左槽，另有
$$
 \mathbb E_v B\mathcal B(f,g_L)
     =2\Re\langle JFv,BHv\rangle
                   -\mathbb E_v B'\mathcal B(f,f) H .              \tag{4}
$$
两式来自中心窗稿 (3)–(4) 所用的乘子递推，先在 $[0,1]$ 上对 $a$ 作到二阶的一致多项式逼近。对每个固定 $L$ 用质量图及其对偶收敛，再用 $J$ 与质量强对易的闭图。型配对同该稿。

由 $P((f')^2)\le C F$，中心窗稿两腿部分的平方和质量图界给出 $B,HB'$ 在 $\mathcal D_L$ 及对偶中的乘子范数分别为
$$
 O(1+L^{-1}e^{q-1/2})=O(1),\qquad
 O(e^{q-1}+L^{-1}e^{q-3/2})=O(L^{0.56}).
$$
第二式同时用 $|g_L'|\le CL$。又由负权稿 (1)
$\|\mathcal D_L^{-1}JFv\|\le C L^{r-1}$。
其余两项用 $|\mathcal B(f,f)|\le CF$ 和
$$
  \mathcal B(f,g_L)=L F P(g'(Lx))+P(f')H+O(L^{-1}),\qquad
        |P(f')|\le C\sqrt F .
$$
故 $|B''\mathcal B(f,f)|\le C e^{q-1}$，$|B'\mathcal B(f,g_L)|\le C L$。由 (2)–(3)，
$$
            \|\mathcal D_L^{-1}J B H v\|\le C L^{1/100}.             \tag{5}
$$

## 达到一次幂

设 $\mathbb E_v F^{1+q}P([-d,d])\le C d^\beta$，$1/5\le\beta\le1$。初值用转动稿 (7) 的无权上盖。因 $2q/(1+q)=1/3$，对 $F^{2q}$ 加权的相同读数可由 Hölder 取指数
$$
                        \gamma=\beta/3+2/15 .
$$
在 $\mathbb E_v P(dx)$ 所对应的共同谱和一次抽样上作此插值即可。二幂分片也适用于快降窗。于是
$$
       \|BHv\|\le C L^{-\gamma/2},\qquad
       \|\mathcal D_L B H v\|\le C L^{1-\gamma/2}.
$$
后式用质量型的梯度平方估计。导数落到 $H$ 时付 $C L^2\mathbb E_v F^{2q}P(|g'(Lx)|^2)$，落到 $B$ 时至多付 $C e^{2q-1}$，零阶项用 $\|M^2v\|\le C$。

取 $\theta=r/2=0.17$，中心窗稿 (2) 给 $\||J|^{1-\theta}Fv\|\le C$。将 (5) 与上面两式按 $\theta,\theta,1-2\theta$ 插值，得
$$
          \||J|^\theta B H v\|
              \le C L^{1.01\theta-(1-\theta)\gamma/2}.
$$
故 (4) 除以 $L$ 得
$$
 \left|\mathbb E_v F^{1+q}P(g'(Lx))\right|
     \le C L^{-b},\qquad
 b=\min\{1.04,\ 1-1.01\theta+(1-\theta)\gamma/2\}.
$$
确实 $|F^{1+q}-FB|\le C e^{1+q}$，乘未加权的 $O(L^{-1/5})$ 给 $O(L^{-1.04})$。余项含 $H$ 的部分用 $|B'\mathcal B(f,f)|+|BP(f')|\le C$ 及 $\mathbb E_v|H|\le C L^{-1/5}$。

按中心窗稿 (6) 后的低频二幂分片和零积分窗迭代，将指数提升至 $\min(1,b)$，等号临界时先略减。$b(1)>1.02$，有限步到真正一次幂，复用零积分窗得 (1)。这里利用了 (2) 在紧频环的改进，故先对环频窗估计再作分片。

若径直取 $q=0$，则控制第二腿普通范数的 $\gamma$ 只剩 $1/5$，即使 (5) 无损，$1-\theta+(1-\theta)\gamma/2$ 仍小于一。且该权在固定真长度上也未排除远样本承担方差。因此未能与单迹波发散矛盾。

[ref]: ../../20261211-ising-c4-02-entropy/pencil/refine.md

