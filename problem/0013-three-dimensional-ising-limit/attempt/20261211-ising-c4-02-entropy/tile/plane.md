# 两个不同时刻的真面外条件投影

Lacia，ising-max-02。固定题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线。采用 t16w [整列稿 (1) 及证明][grid]、07 [分隔 (3)][wall]与[方片谱隙 (7)][gap]、t16x [局部重抽][factor]及其候选输入，Git blob 分别为 b4cfeecb6813、d11752ac169b、dc144e5e2e0a、2b4fa72457f8。用 $H$ 表普通物理能量，真面外条件投影
$$
      P_{r,t,x}=e^{itH}P_{r,0,x}e^{-itH},\qquad
       P_{r,0,x}=\mathbb E[\cdot\mid
            \text{中心 }x\text{ 半宽 }r\text{ 开方片外的真面记录}].
$$
$t$ 为实时间，开方片使用最大范数，边界可撤。$D_{r,t,x}=1-P_{r,t,x}$。注意 $P$ 本身是全局投影，局部化要用有缓冲的重抽。

## 结论

取严格壁臂允许的 $p>1$。若 $|t-t'|+|x-x'|\le C_0 r,\ R\ge r$，则
$$
 \boxed{\qquad
       \|D_{r,t,x}P_{R,t',x'}\|_{\rm op}
         \le C_{p,C_0}(r/R)^p (1+\log(R/r)).
 \qquad}                                                            \tag{1}
$$
因此略降 $p$ 后仍可取严格大于一的无对数上盖。普通算子范数，不用任何能量窗。要点是许多不同大小的局域元共用一份远记录，先把各自的近端向量相加，再取范数。

## 共同外记录

取 $P_R=P_{R,0,0}$。设 $A_j$ 为任意有限组有界元，分别定位在中心为零、半径 $l_j\le cR$ 的普通菱形内，$c$ 固定充分小。则
$$
      \boxed{\quad
        \left\|\left(\sum_j A_j\right)P_R\right\|
        \le C\left\|\sum_j A_j\Omega\right\|
           +C\sum_j (l_j/R)^p\|A_j\| .
      \quad}                                                        \tag{2}
$$
第一项是和向量的范数。逐一套整列稿 (1) 再相加未必给出该式。

具体在零时面，对每个 $j$ 用该稿 (1) 证明中的内片 $u$、缓冲 $m$、余部 $v$，内片与缓冲外侧半宽分别为 $2l_j,4l_j$，$v_0$ 为 $v$ 至半宽 $R/2$ 以内部分。参考律是
$\pi(dm)\nu_m(du)\rho_m(dv)$，真实密度平方根为 $\theta$，以给定 $(m,v_0)$ 换掉给定 $(m,v)$ 所得平方根为 $\theta_0$。两者和倒数有统一上盖，且
$\|\theta-\theta_0\|_\infty\le C(l_j/R)^p$，由填满中间面的条件比较。乘 $\theta$ 的坐标中 $A_j$ 仅按 $m$ 选取内片上的矩阵 $A_{j,m}$。于是回**真实** $L^2(\pi)$，可取共同半宽 $R/2$ 内读数
$$
            W_j=\theta_0^{-1} A_{j,m}\theta_0 .
$$
对每份 $R$ 外二次读数 $G$，有
$$
       \|G(A_j\Omega-W_j)\|_2
                           \le C(l_j/R)^p\|A_j\|\|G\|_2 .           \tag{3}
$$
事实上 $A_j\Omega=\theta^{-1}A_{j,m}\theta$。逐 $(m,v)$ 在 $\nu_m$ 上比较，分别换输入与分母，均付右端的密度差。再积 $m,v$，因 $G$ 不读 $u$，得 (3)。这一步保留分母，使不同 $j$ 的 $W_j$ 落在同一个真实二次空间里。

取有界 $G$ 后 $A_j G=G A_j\Omega$，由纤维式或类空性。按固定倍率密度比，
$\|G\sum W_j\|_2\le C\|G\|_2\|\sum W_j\|_2$。再用 (3) 取 $G=1$ 和原来给定的 $G$。二次稠密即得 (2)。

## 局部重抽的望远镜

平移成 $t'=0,\ x'=0$。在 $t$ 面取小片 $U$ 和同心半宽 $s\ge C_1 r$ 的方片 $V_s$，$Q_s$ 表用 $V_s\setminus U$ 上记录选参考律的局部重抽投影，按真实密度平方根换坐标，同 07 分隔稿。由该稿 (3) 后及 t16x 局部重抽，
$$
       \|P_{r,t,x}-Q_s\|\le C(r/s)^p,\qquad
          Q_s\in\mathcal M(D_{C_2 s}).
$$
这里已把时间差与中心差包进半径，$C_2$ 可依赖 $C_0$。取 $s_k=2^k C_1r$，$k=0,\ldots,J$，最后一项 $s_J\asymp R$ 且 $C_2s_J\le c R$，不够时 (1) 平凡。将 $1-Q_{s_J}$ 写成 $1-Q_{s_0}$ 与 $Q_{s_{k-1}}-Q_{s_k}$ 之和。第 $k$ 层范数至多 $C(r/s_k)^p$，而和向量的真空腿至多 $C(r/s_J)^p$，因 $D_{r,t,x}\Omega=0$。用 (2)，每一层代价至多 $C(r/R)^p$。最后换回 $D_{r,t,x}$，得 (1)。

[grid]: ../../20261211-conformal-locality/light/grid.md
[wall]: ../../20261211-ising-c4-07-radial-comparison/pole/gap.md
[gap]: ../../20261211-ising-c4-07-radial-comparison/exterior/gap.md
[factor]: ../../20261211-ising-kac-fold/modular/factor.md
