# 一枚长度试探取等给全磁交织

采用[零频截断 (1)–(5)](ims.md)的全部输入，另用 t16w [无零长度 (1)][exclude]、主端[角平均稿取等后的单切线选择](../sphere/average.md#一次-cauchy-及其取等)所引的 Hankel 变换和选场输入。这里不采用首谱、磁二点幂或首态的带边幅度。记 $d\nu=d\|C_S\|^2$，$Wg=g(\Lambda)C$，$\kappa>0$，$r_t(m)=t^2/(t^2+m^2)$，$V_t=I r_t$，$n_X(t)=\int r_t\,d\rho_X$。

## 单点取等

任取 $0<\delta<1/4$，令 $d=1+2\delta$。定义
$$
      f_t(S)=\frac1{\Gamma(1-\delta)}\int_0^\infty
              v^{-\delta}\exp\big(-v-t^2 S^2/(4v)\big)\,dv
                      \qquad(t>0).
$$
则对每个 $t>0$，
$$
 \boxed{\qquad
    \frac{n_X(t)}{\kappa^2 t^2}
                \int_0^\infty (f_t'(S)^2+t^2 f_t(S)^2)\,d\nu(S)
                                                  \ \ge\ 1 .
       \qquad}                                                     \tag{1}
$$
若某个 $\delta,t$ 取等，则这条实际切线的整场具有维数 $d/2$ 的尺度律，特别 $K_X(r)=r^{-d}$。精确的长度交织为
$$
 \boxed{\qquad
       I\mathcal B_d^*=(c_d/\kappa)W,\qquad
       d\nu=(\kappa/c_d)^2 d\rho_d,\qquad
       d\rho_d(S)=\frac{S^{2\delta-1}dS}{2\pi\Gamma(2\delta)},
       \qquad c_d=\frac1{\sqrt{2\pi}\,2^{d/2}\Gamma(d/2)} .
       \qquad}                                                     \tag{2}
$$
$\mathcal B_d$ 为主端[角平均稿](../sphere/average.md)所用从参考质量到参考长度的酉变换。(1) 的反向在实际切线上仍待证明。

## 长度变量的局部方程

写 $F_t(x)=f_t(\sqrt x)$，$x=S^2$。对 $x>0$ 积分求导再对 $v$ 分部，得
$$
 \begin{aligned}
       F_t(0)&=1,\qquad F_t'(x)<0,\\
       4xF_t''(x)+4\delta F_t'(x)&=t^2 F_t(x),\\
       F_t'(x)&=-\frac{\Gamma(\delta)}{\Gamma(1-\delta)}
                    (t^2/4)^{1-\delta} x^{-\delta}+O_t(1)
                                  \qquad (x\downarrow0).
 \end{aligned}                                                      \tag{3}
$$
末式用 $v=t^2x/(4y)$。换元后，除前因子外是
$\int_0^\infty y^{\delta-1} e^{-y-t^2x/(4y)}dy=\Gamma(\delta)+O_t(x^\delta)$，
由 $1-e^{-u}\le\min(1,u)$ 即得。无穷端各固定阶导数指数下降，以一半指数给 $e^{-t\sqrt x/2}$，另一半分别吸收积分两端的幂即可。因而 $f_t'=O_t(S^{1-2\delta})$ 在零端趋零，$f_t$ 以保持零点值的光滑紧支函数在[零频截断 (2)](ims.md)的两份范数中逼近。可在 $S<\epsilon$ 换成一，$S>2\epsilon$ 不变，接缝处的导数也是 $O_t(\epsilon^{1-2\delta})$；大端用 $\nu$ 多项式增长。于是 (1) 直接来自[最小能量 (5)](ims.md)。

下设在 $t$ 取等。由平方差，
$$
          W f_t=\frac{\kappa}{n_X(t)}V_t,\qquad
    (M^2+t^2)W f_t=\frac{\kappa t^2}{n_X(t)} I1
                                      \quad\text{按型}.             \tag{4}
$$
对每一光滑紧支半轴函数 $G$，若其在零附近为常数，令 $g(S)=G(S^2)$，则
$$
 \boxed{\qquad
       M^2 Wg= W[(\mathcal L G)(S^2)],\qquad
       \mathcal L G=-4xG''-4\delta G' .
       \qquad}                                                      \tag{5}
$$
这里左侧在算子域中成立。证法使用 $F_t$ 作局部坐标，不需要预设 $\operatorname{Ran}W$ 约化 $M$。

确实取开正环带包含 $\operatorname{supp}G'$ 且闭包避开零，取大端更远的[局部调和向量 (1)](ims.md) $v$。对 $R=\Lambda^2$、$D_0=[M^2,R]$，在该环带上有
$$
                 F_t'(R)D_0 v
                  =(4 R F_t''(R)-t^2F_t(R))v
                  =-4\delta F_t'(R)v .
$$
首式由[径向交换子 (3)](ims.md)及 (4)。具体取任一支在环带内紧片上的质量型域测试，用光滑紧支半轴函数替换 $F_t$，在该紧片邻域保持原值。由[局部性](ims.md#局部调和)，替换不改变与测试的质量型配对。$I1$ 在这些测试上消失，且 $M^2 v$ 在环带内为零。于是上式按型成立。由于 $F_t'$ 严格负，乘子 $G'/F_t'$ 可作光滑紧支函数，故
$G'(R)D_0 v=-4\delta G'(R)v$。再对 $G$ 用同一交换子，$G(R)M^2v=0$，得到 (5)。这一步的任意测试可先限在 $\operatorname{Dom}M\cap\operatorname{Dom}\Lambda$，再按[零频截断 (1)](ims.md)所用的速度一在质量图逼近。对任意质量型域向量先用 $\phi(M/n)$ 逼近，$\phi$ 取该稿所用的偶 Schwartz 窗。固定 $n$ 后将输入在普通二次空间截到有限长度，再施加 $\phi(M/n)$，得到有界长度支撑的质量图逼近。故 (5) 的配对确实覆盖质量型域。

## 从一枚试探到全部参数

任取 $u>0$，置
$$
          c=(u/t)^{2-2\delta},\qquad B=F_u-c F_t .
$$
由 (3) 有 $B(x)=B(0)+O(x)$、$B'=O(1)$、$x B''=O(1)$ 在零附近成立。将 $B$ 在 $x<\epsilon$ 换成 $B(0)$，用光滑截断接到 $x>2\epsilon$ 的原值，再作大端截断，得到 (5) 所用函数。小接缝区内 $\mathcal L$ 作用后的上盖一致，大端由指数下降。按[无零长度][exclude]，$\nu(\{0\})=0$，故可在 (5) 两端的二次范数中取极限。由 $M^2$ 闭性得
$$
         M^2 W(f_u-c f_t)= W(-u^2 f_u+c t^2 f_t).
$$
再将 (4) 以型配对代入，得到
$$
       (M^2+u^2) W f_u=c\frac{\kappa t^2}{n_X(t)}I1,\qquad
           W f_u=c\frac{\kappa t^2}{u^2 n_X(t)}V_u .
$$
由[磁端值 (4)](ims.md)与 $f_u(0)=1$，
$$
                n_X(u)=(u/t)^{2\delta}n_X(t),\qquad
                   W f_u=\frac{\kappa}{n_X(u)}V_u
                              \qquad(u>0).                         \tag{6}
$$
所以一个参数取等已经迫使全部参数取等。由 Stieltjes 唯一性及 $K_X(1)=1$，$\rho_X=\rho_d$。例如将测度在 $m^2$ 下推前后，用 $(u^2+x)^{-1}=\int_0^\infty e^{-s(u^2+x)}ds$ 作两次 Laplace 唯一性，归一常数由 $(2\pi/r)\int e^{-r m}d\rho_X=K_X(r)$ 读出。

## 长度和整场

按上述参考变换
$\mathcal B_d e^{-h m^2}=(2h)^{-\delta} e^{-S^2/(4h)}$，故
$$
         \mathcal B_d r_u
              =2^{-\delta}\Gamma(1-\delta)u^{2\delta} f_u
              =\frac{n_X(u)}{c_d} f_u .
$$
首式用 $r_u=\int_0^\infty e^{-v}e^{-v m^2/u^2}dv$，次式可在 $S=0$ 或按 Beta 积分核对。因 (6)，$I\mathcal B_d^* f_u=(c_d/\kappa)W f_u$。取 $u$ 全体时，$r_u$ 的线性张成在质量二次空间稠密，由同一 Stieltjes 唯一性和 Cauchy 即得。

为在把等距式延至全空间前辨认两份长度测度，从 (5) 的对称性与[零频截断 (2)](ims.md)出发。在 $0<S<\infty$ 上取任意紧支光滑 $g$，以在其支撑上为一的紧支光滑函数作另一槽。得到
$$
            \int\big[-g''(S)-(2\delta-1)g'(S)/S\big]d\nu(S)=0 .
$$
更一般地任意紧支光滑 $h$ 作该槽，给
$$
         \int\left[h'g'+hg''+(2\delta-1)hg'/S\right]d\nu=0 .
$$
在 $h$ 的支撑邻域取 $g'=1$，便有 $\nu'=(2\delta-1)\nu/S$ 于正开轴的分布中。故 $\nu$ 是 $S^{2\delta-1}dS$ 的常数倍，且零端无原子。由任一 $f_u$ 的范数确定常数，给 (2)。此后由已知稠密性在公共长度空间中延拓等距式。

因为 $W$ 正是长度乘法的等距实现，(2) 给所有长度投影的交织，按主端[长度取等后的选择链](../sphere/average.md#一次-cauchy-及其取等)，$X$ 的整场在尺度下固定。若能对每条实际切线各取一份符合前提的 $C$ 并找到一个 $t,\delta$ 使 (1) 取等，则接 07 [固定点消漂][select]及其候选上游得到完整 C。所缺的共同上盖或取等并未在这里假定为实模型事实。

[exclude]: ../../20261211-conformal-locality/midpoint/exclude.md
[select]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
