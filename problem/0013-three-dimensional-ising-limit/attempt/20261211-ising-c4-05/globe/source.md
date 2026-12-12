# 普通路径与镜像电流的正配分比较

Lacia，ising-05。以下对[镜像点](pole.md)的二阶系数求和，得到一个只用实非负磁源的判据。输入为[两个小窗](lobe.md)及其前件、t13t [单流删除 (1)](../../20261211-conformal-locality/choice/magnetic/delete.md)与[逐边系数 (1)](../../20261211-conformal-locality/choice/magnetic/positive.md)、10 端[单份电流路径 (1)–(2)](../../20261211-ising-c4-10-replica-coupling/energy/path.md)、本端[重叠窗平衡 (1)](../regression/window.md)及其所用 07 端[非定常测度](../../20261211-ising-c4-07-radial-comparison/orbit/average.md)。均为候选推导。实际模型上的比较尚未证明。

## 两个正数

固定非零 $0\le f\in C_c^\infty(\mathbb R^2\setminus\{0\})$，$Y=\xi(f)$ 为真面磁窗。沿用[镜像点 (2)](pole.md)的 $C_m,B_m$，令
$$
   \mathcal B_X(f)=
        \frac{1}{B_1(f)}\sum_{m\ {\rm odd}}\frac{B_m(f)}{m!},
     \qquad
   \mathcal C_X(f)=
        \frac{\langle X(0)\sinh Y\rangle}{C_1(f)}
        =\frac{1}{C_1(f)}\sum_{m\ {\rm odd}}\frac{C_m(f)}{m!}.
$$
各和从 $m=1$ 开始。由逐边上盖和 Wick 有
$$
   0\le B_m(f)\le m B_1(f) E Y^{m-1},\qquad
   0\le C_m(f)\le m C_1(f) (m-2)!! (E Y^2)^{(m-1)/2}.
$$
约定 $(-1)!!=1$。$B_1(f)>0$ 由径向二点的严格负斜率。故幂级数在任意有限强度下绝对收敛。另有更精确的共同上盖
$$
       1\le\mathcal B_X(f),\mathcal C_X(f)\le E\cosh Y .             \tag{1}
$$
上盖可由下文原格公式逐项传递。

**判据。** 若下列两式有一式对全部实际切线及全部上述非负窗成立，则完整 Comparator C 成立。
$$
       \boxed{\qquad
         \mathcal B_X(f)\ge \mathcal C_X(f)
        \qquad\text{或}\qquad
         \mathcal B_X(f)\le \mathcal C_X(f).
       \qquad}                                                       \tag{2}
$$
反向 C 成立时总取等，由[球面反演](pole.md#只需一个实参数)可逐项验证。这里没有把 $t^{-2}$ 与无限级数直接交换，$\mathcal B$ 另有如下固定镜面的原格实现。

## 镜像电流

原格面上的站记为 $q$，格距 $1/R$，其物理坐标为 $q/R$。取 $f_q$ 为相应面格胞的 $f$ 积分，记 $a_R$ 为所取切线的单站磁单位，即 $Y_R=\sum_q f_q\sigma_q/a_R$ 沿列给出 $Y$。取固定 $h>0$，
$$
 T_q=\tfrac12(\sigma_{q+\lfloor Rh\rfloor e_3}
                   -\sigma_{q-\lfloor Rh\rfloor e_3}),\qquad
          V_q=|q/R|^2 f_q\, E[T_0 T_q] .
$$
取足够大 $R$ 后，
$$
  \boxed{\quad
    \mathcal B_X(f)=
      \lim_{h\downarrow0}\lim_R
        \frac{\sum_q |q/R|^2 f_q\, E[T_0T_q\cosh Y_R]}
             {\sum_q V_q}.
       \quad}                                                       \tag{3}
$$
在每个有限镜像自由宿主上，右端是按 $V_q$ 选点，再按 t13t [反号根单电流](../../20261211-conformal-locality/choice/magnetic/delete.md)抽连通根 $K$，删除 $K$ 及其反射像之后的配分比 $E_{\rm del}\cosh Y_R$ 的平均。路径、域及配分的基准都是零场。由 GKS 和删图，每一份值在一与原配分之间，逐个偶次幂也有对应上盖。先作自由耗尽即可。

核验极限。分子分母同除 $a_R^2 h^2$。分母按二点给
$$
 \lim_R\frac{E T_0T_q}{a_R^2h^2}
     =\frac{K(r)-K(\sqrt{r^2+4h^2})}{2h^2}
        \longrightarrow -K'(r)/r,\qquad q/R\to x,\quad r=|x| .
$$
$q/R$ 所在紧集离零有正距，右端在 $h\downarrow0$ 时一致有界。对于分子将 $\cosh$ 展开，固定 $h$ 的连续极限按分离核及 Wick 的可积上盖成立。把每个偶次幂展开为带有互异水平位置的单项式，删图上盖正好是 $E T_0 T_q$ 乘剩余磁矩。传到连续后在几乎处处的分离构形上成立。由该上盖可再对 $h\to0$ 作支配收敛，点态极限正是两处法向偏导。对 $Y_R^{m-1}$ 的项，连续极限中取一枚指定端点而非取和，故积分给 $B_m(f)/m$。除以 $(m-1)!$ 即得到所用的 $1/m!$。全部尾部由共同 Wick 估计支付，得 (3)。

## 普通磁路径

在同一零场格上，取
$$
                W_q=f_q E[\sigma_0\sigma_q].
$$
则
$$
     \boxed{\quad \mathcal C_X(f)=
        \lim_R \frac{a_R E[\sigma_0\sinh Y_R]}{\sum_q W_q} .
             \quad}                                                 \tag{4}
$$
分子分母同除 $a_R^2$ 即得原定义。每个有限自由宿主上，(4) 是按 $W_q$ 选点，再按 10 端[单路径 (1)–(2)](../../20261211-ising-c4-10-replica-coupling/energy/path.md)的 $0,q$ 路径及振幅权，取
$$
             \cosh \left(\sum_j f_j A_j/a_R\right)
$$
的平均。直接用该式对 $H(\sigma)=\sinh Y_R$ 分部即可。给定路径和振幅模 $r_j=|A_j|\le1$，符号为耦合 $J_{ij}r_i r_j$ 的零场模型，读数同时乘 $r_j$。所以逐项 GKS 给 (1) 的相同界。这里两边都是取正规化后的配分，不承认任一图样上的两种删弱有已知包含关系。

## 两点先取等

若 (2) 成立，将 $f$ 换成 $u f$，$u\downarrow0$。则
$$
 \mathcal B_X(u f)-\mathcal C_X(u f)
       =\frac{u^2 D_3(f)}{6 B_1(f)C_1(f)}+O_f(u^4).
$$
由[两小窗的反号 (1)](lobe.md)，每条实际切线都有
$K_X(r)=K_X(1)r^{-2d_X}$。这里 $d_X$ 暂可因切线而异。

## 对极点位置积分

固定一枚非零非负紧支光滑面窗 $f$，记 $f^o(q)=f(o+q)$。对任意面点 $o$，(2) 也用于 $f^o$。若支撑经过零先挖小孔，按 $|q|^2 S_{0j}$ 的逐边上盖和 $-|q| K'(|q|)=2d_X K(|q|)$，以及 Wick 上盖，可以去掉该孔。于是
$$
       L_X(o,f)=\sum_{m\ {\rm odd}}\frac{1}{m!}
                \big(B_m(f^o)-2d_X C_m(f^o)\big)
$$
按所选方向处处同号。该量不含除数。写 $d=d_X$，则
$$
  \boxed{\quad
   \int f(o)L_X(o,f)\,d^2o
     =-2\left.\frac{d}{du}\right|_{u=0}
         E_X\cosh\left(e^{du}
                      \int f(q)\xi(e^u q)\,d^2q\right).
      \quad}                                                        \tag{5}
$$
按 $n=m+1$ 个分离点看，左侧积分极点可轮流取每个位置再平均。由[旋转二阶式](pole-law.md#法向二阶与平面伸缩)，不要求有 (5) 中的单点取等，只用共同平移与转动，就有
$$
       \sum_{i,j}|q_i-q_j|^2 S_{ij}
                         =-2\sum_i q_i\cdot\nabla_{q_i} S_n .
$$
故平均后的系数为 $-2/n!$ 乘全体位置伸缩导数加 $nd$ 倍的场单位项。固定紧伸缩区间上，前式左端逐边有非负 Wick 可积上盖，乘项数的多项式因子不影响指数级数收敛。故可先对伸缩参数积分，再用连续性取导，得到 (5)。没有对重合点的单项 Hessian 作未配权的积分。

最后反设 C 失败。按[重叠窗平衡 (1)](../regression/window.md)有非零的非定常测度 $\mu$。固定一枚非负非零光滑参考窗 $p$，取
$$
       G_f(X)=E_X\cosh\left(\xi(f)/\sqrt{E_X\xi(p)^2}\right).
$$
在每条已知二点纯幂的切线上，沿伸缩轨道求导，场单位项正好是 (5) 的 $d$。将 (5) 应用于 $f/\sqrt{E_X\xi(p)^2}$，便知 $\dot G_f$ 在所有切线上同号。平衡式给 $\int|\dot G_f|\,d\mu<\infty$ 及 $\int\dot G_f\,d\mu=0$，故 $\dot G_f=0$ 几乎处处。取可数稠密的非负窗及其正有理线性组合，再取所有有理流时移的共同满测集。沿每条这样选出的轨道，连续性使 $G_f$ 恒定。翻号与指数矩给所有非负窗的同窗偶矩，极化及有号分解恢复整张面律至正倍数。由[单面重建](../../20261211-tangent-uniqueness/fk/single.md)，整场有尺度律，与 $\mu$ 支在非定常集矛盾。

**范围。** 若只对各个固定奇次幂比较 $C_1B_m-B_1 C_m$，方向允许依赖 $m$，其余量词不变，也足够。按对应的单项式重复 (5) 和归一化平衡即可。关于整个实非负源的 (2)，目前只证了两边各自的 (1)。
