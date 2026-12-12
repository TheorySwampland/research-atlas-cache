# 三次接触的高频二阶型

本端 ising-01，Lacia。候选。沿用[热核 (1)–(9)](thermal.md)、[热幂 (4)](jump.md)与[极值轮廓](profile.md)。另用 t13t [热谱密度 (1)、(5)](../../20261211-conformal-locality/choice/magnetic/direction.md)及其输入。这里只要求同窗三次序。后续见[平移和转动](rotation.md)。

## 记号与结论

取[同一磁切线固定倍率的共同短距族](../covariance/shape.md)中一对 $(U,V)$，$V=bU(\ell\,\cdot)$，全排名最优比条件仍为 $m(X,Y)=1<m(Y,X)$。$K_Z$ 为磁二点，$A_Z,B_Z$ 分别为[热核稿](thermal.md)中近、远两端的核，取 $A_Z(1)=1$。写
$$
   N_Z(\xi)=-\widehat{A_Z}(\xi)\quad(\xi\ne0),\qquad
   w_Z(r)=r^{-3} A_Z(1/r),\qquad W_Z^h=B_Z*h.
$$
取 Fourier 约定 $\widehat f(\xi)=\int e^{-i x\cdot\xi} f(x)\,dx$，下文 $N_Z$ 也以径向参数读取。对所有 $r>0$，
$$
    0\le N_Z(r)\le C w_Z(r),\qquad
    |N_Z^{(j)}(r)|\le C_j r^{-j}w_Z(r),\qquad
    N_V(r)=\frac{\ell^{-3}}{A_U(\ell)}N_U(r/\ell).                  \tag{1}
$$

设 $h$ 为非负非零有界紧支密度且 $P_U(h)=P_V(h)$。则 $h$ 的每个支撑点 $y$ 都满足
$$
     \liminf_{r\to\infty}
       \frac{W_V^h(y)N_V(r)-W_U^h(y)N_U(r)}{w_U(r)}\ge0.            \tag{2}
$$
同样，若[轮廓](profile.md) $\nu$ 在一枚开球中有有界密度且在球内有正质量，则 (2) 在球内的支撑上成立，$W_Z^h$ 改成 $B_Z*\nu$。没有要求密度在整个开球内有正下界。

存在只依赖模型的 $\ell_0>0$，若 $0<|\log\ell|<\ell_0$，上述两种接触的任一种都必有
$$
        \boxed{\qquad
          \liminf_{r\to\infty} N_Z(r)/w_Z(r)>0
                                        \quad(Z=U,V).
        \qquad}                                                     \tag{3}
$$
其下盖允许依赖该对。故此时
$$
             \lambda=\limsup_{r\to\infty}N_U(r)/N_V(r)
                 \ \le\ \inf_y W_V^h(y)/W_U^h(y),                  \tag{4}
$$
下确界取上述相应支撑。这里的 $\lambda$ 是频率比上极限，尚未由此断言空间近端热核比有极限。

## 频率核的正性

按[热核稿](thermal.md)的传递，$A_Z$ 是原格 $L(\sigma_0\sigma_i)$ 的一条热核切线，乘常数使单位半径取一。具体地，该稿 $A_n$ 使用 $u_n^2P(1,n)$ 乘原格热系数，和 t13t [热谱稿](../../20261211-conformal-locality/choice/magnetic/direction.md#格上热系数的任意切线)中的 $1/A_*(n)$ 之比在正紧区间，按其连续性取极限并按单位半径校准即可。于是 $N_Z$ 在穿孔空间光滑、非负、径向、实解析且不恒为零。由[热核稿 (2)](thermal.md)也可直接得 (1) 的导数界。在 $|\xi|=r$ 附近按位置半径 $s$ 作光滑二幂分解，$j$ 次频率导数先乘 $j$ 次坐标，分部积分给每环上盖
$$
                 C_{j,k}s^{3+j}A_Z(s)(1+rs)^{-k}.
$$
取 $k>4+j$，两端用热幂相加即可。倍率式用热核稿 (3)。

对任意 $R\to\infty$，可取子列使
$$
                 N_U(Rs)/w_U(R)\longrightarrow N_*(s)             \tag{5}
$$
在各正紧环上光滑收敛。确实左边是 $A_U(\cdot/R)/A_U(1/R)$ 的负 Fourier 变换，空间上就是共同缩放后的热核。取归一磁切线极限，热因子由[热核稿 (1) 的唯一性](thermal.md)传递，或从原格对角选取。频率上局部光滑紧性由上述导数界给出，空间热幂的统一多项式上盖使 Fourier 分布极限确定。这样 $N_*$ 仍是归一热切线的穿孔核。所有可能的 $N_*$ 在 $[1,2]$ 的不同零点数有统一上盖 $J_*$。否则取光滑收敛子列，用极限非零实解析性，在每个点附近有某个有限阶导数离零，有限覆盖及 Rolle 定理即得矛盾。

## 在密度点放大二阶型

记 $\Delta=P_V-P_U$ 及其对称极化。先在有界体窗情形，有
$$
                \big(6\Delta(h,\delta_x,\delta_y)\big)_{x,y}
                        \succeq0\qquad(x,y\in\operatorname{supp}h)
$$
由[跳跃稿中二阶必要条件](jump.md#热幂与二阶必要条件)，该步骤不要求存在跳跃。轮廓情形同理用[轮廓 (13)](profile.md)的局部推论。两种情况下，两点测试均允许由支撑上的限制质量磨光。对 $Z=U,V$ 有
$$
 \begin{aligned}
  6 P_Z(h,\delta_x,\delta_y)
   &= (K_Z*h)(x)+(K_Z*h)(y)-A_Z(|x-y|)\{W_Z^h(y)+o(1)\}
 \end{aligned}                                                      \tag{6}
$$
当两点在上述球内紧集上相互趋近。$x=y$ 时热项为零。式 (6) 见[跳跃稿 (7)](jump.md)，在轮廓情形外部单积分用[增长 (2)](profile.md)，$K_Z$ 和 $B_Z$ 各自有可和尾。

固定 $y$ 为正密度区的 Lebesgue 密度点。取任意 $R\to\infty$，令
$$
       A_Z(s/R)/A_U(1/R)\to a_Z(s)
$$
沿共同子列在紧集上一致成立，包括零点。两条核有这样的子列由 (1) 的空间倍率式和热幂。固定任意有限点组 $z_i$ 和实系数 $c_i$ 满足 $\sum c_i=0$。将测试点取在 $y+(z_i+o(1))/R$ 的支撑上，密度点保证可以同时选取。用 (6)，二点单项消去，得
$$
        \sum_{i,j} c_i c_j
          [W_V^h(y)a_V(z_i-z_j)-W_U^h(y)a_U(z_i-z_j)]\le0 .
$$
故方括号为条件负定核。以积分零的 Schwartz 测试代入，用有限点逼近和次线性增长即可，得到负 Fourier 变换在穿孔空间非负。按 (5) 在单位频率取值，任意子列均如此，即得 (2)。由 $W$ 的连续性及 $N_U/w_U,N_V/w_U$ 有界，延到相应全部支撑点。

## 一点谱零沿固定倍率传递

若 (3) 对 $V$ 失效，取 $R\to\infty$ 使 $N_V(R)/w_U(R)\to0$ 并令 (5) 成立。固定一枚上述 $y$，$W_U^h(y)>0$。由 (1)、(2) 同时在各 $Rs$ 取极限，有
$$
          N_*(1/\ell)=0,\qquad
          N_*(s)\le
          \frac{W_V^h(y)}{\ell^3 A_U(\ell) W_U^h(y)}
                               N_*(s/\ell)\qquad(s>0).
$$
因此 $N_*(\ell^j)=0$ 对 $j\ge-1$ 成立。若 $\ell>1$ 且 $|\log\ell|<(\log2)/(J_*+1)$，在 $[1,2]$ 中已经得到过多不同零点。若 $\ell<1$，完全相同地在 $[1/2,1]$ 使用统一零数上盖，两环取同一 $J_*$ 即可。故 $V$ 必满足 (3)，再按 (1) 得到 $U$ 的版本。由 (2) 立即得到 (4)。

这项正下盖只在所述接触条件下使用。没有对于任一单独磁切线无条件断言热谱在每个非零频率严格为正。
