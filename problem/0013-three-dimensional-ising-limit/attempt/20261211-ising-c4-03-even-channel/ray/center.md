# 单条迹消失与内部约化投影

ising-max-03，Lacia。采用 02 [全偶首项 (1) 后的点源唯一性][even]、[点源定义][volume]、[正长度边界 (1)][zero]、[迹谱换算][mixed]和各自上游候选，Git blob 依次为 `03f8b99bb647`、`8872359bb190`、`404f95dcc420`、`1332e3499cdf`。固定题定模型的任一实际磁切线。这一页加强[余弦稿](neumann.md)与[单点等号稿](impedance.md)的结论范围。

## 单条等价

$X$ 为固定点是指题定磁场律在标准归一下对全部倍率固定。取 $b(X)=\langle\Theta(0)\Theta(e_1)\rangle_X$。有
$$
 \boxed{\quad
  X\text{ 为固定点}\quad\Longleftrightarrow\quad b(X)=0
  \quad\Longleftrightarrow\quad J_\ell=0
  \quad\Longleftrightarrow\quad Z_X=0\ \text{于 }\Lambda>0 .
 \quad}                                                            \tag{1}
$$
第一个等价用 02 [截锥稿][cone] 所用的固定点与迹归约，第二个由 $4\pi b(X)=\int M^4e^{-M}d\rho_{\ell,X}$ 及内部正质量。第三个由左至右直接用 $Z_X=-J_\ell1/2$ 的正长度稳定值。

为证反向，若 $Z_X=0$，则对任意偶 Schwartz 函数 $\chi$、$\operatorname{supp}\widehat\chi\subset[-r,r]$，
$$
        \mathbf1_{\Lambda>r}J_\ell\chi(M)
                      =-2\chi(0)\mathbf1_{\Lambda>r}Z_X=0 .
$$
$\chi(0)\ne0$ 时直接按正长度边界式略放宽 $r$ 后取极限，零值情形减两份平台。故 $J_\ell1$ 在 $M$ 的负阶中是 $\mathcal I_{1/2}$ 点源，因为 $\rho_{\ell,X}([0,u])\le Cu$。由 02 的唯一性只能是 $U=(J_t+J_\ell/2)1$ 的倍数。$J_\ell$ 全在静止角零，而 $U$ 有非零角二部分，故该倍数是零。于是 $\rho_{\ell,X}=0$。此处要用**点源**的一维性。单独取全偶低质量误差而忽略累积指数和余弦支撑，不能直接丢弃一个低质量次阶项。

由 (1) 与本端[奇剪切单点等号 (2)](impedance.md)，对每一正参数 $p$，$\Delta_X(p)=0$ 亦等价于固定。对于[余弦差 (1)](neumann.md) 也有同样的双向等价。只补固定时的反向。此时 $U=J_t1,\ Y_p=\mathscr R(p)N_p=0$。02 全换轴 (3) 取反射正部，$T_p=-J_t h_p$，得
$$
          \Lambda^2 C_p=\partial_p^2 C_p,\qquad
                C_p=J_t\frac{p}{M^2+p^2}.
$$
在任一正紧长度段由大参数普通范数上盖排增长解，小端由余弦稿 (3) 和固定倍率的 $a_c(p)$ 为常数，得 $C_p=a_c(p)e^{-p\Lambda}\zeta$。零长度由同稿 (3) 处理。故余弦差为零。

## 质量与长度的共同约化

令 $P$ 为翻号偶内部空间上的正交投影，约化 $M,\Lambda$，此处不要求约化静止自旋。由相同的点源条件，$P U\in\mathcal I_{1/2}$。因此
$$
                     PU=0\quad\text{或}\quad PU=U.                  \tag{2}
$$
确实 $P$ 在每个质量带上作用，以 $\|E_u U\|\lesssim\sqrt u$ 取负阶延拓；再用 $P^2=P$。这说明由 $M,\Lambda$ 的谱投影从所有 $J_c f$ 生成的闭子空间上，这两个自伴算子没有非平凡共同约化子空间。将该子空间上的约化投影以零延拓，(2) 后用质量窗稠密性即可。

再把静止自旋 $S$ 的谱投影也加入生成族。此时 $U$ 所生成的同一不可约空间包含 $\operatorname{ran}J_t,\operatorname{ran}J_w,\operatorname{ran}J_\ell$，由两个角二行和角零投影分离。若 $b(X)>0$，在该空间中任何非零的 $J_\ell$ 波都能经这三组投影生成整个空间。也可再加入 $\mu(g)$、$g$ 有界连续的所有谱投影，仍成立。若已有一份约化全部相关算子的投影且包住 $\operatorname{ran}J_\ell$，其补投影不可能含 $U$，因与静止角零分量正交。这把 07 [迹多项式投影][subspace] 的正剪切份额结论，在具备同一纤维约化时增强为整个应力份额。这里不将跨物理中心、未假定逐纤维的投影直接拆回。

[even]: ../../20261211-ising-c4-02-entropy/tile/even.md
[volume]: ../../20261211-ising-c4-02-entropy/track/volume.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
[mixed]: ../../20261211-ising-c4-02-entropy/balance/mixed.md
[cone]: ../../20261211-ising-c4-02-entropy/balance/cone.md
[subspace]: ../../20261211-ising-c4-07-radial-comparison/orbit/subspace.md
