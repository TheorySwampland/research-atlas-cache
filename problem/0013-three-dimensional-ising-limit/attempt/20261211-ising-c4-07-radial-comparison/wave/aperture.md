# 双磁波的换轴角速度

沿用[磁波配对](endpoint.md)的 $L=k^2+M^2$、$Y=i\partial_k$、$S=J/M$ 和 $\zeta=\zeta_\eta$。这里只用 [t16w 的负阶波](../../20261211-conformal-locality/shellflux/pair.md)、[横窗内插值](../../20261211-conformal-locality/shellflux/profile.md)和[换轴不变](../../20261211-conformal-locality/shellflux/shift.md)，不需两次对易子。取正质量部分。设 $[a,b]$ 包住两个横窗，$\ell=b-a$，则 $\zeta$ 的 $Y$ 支撑在 $[a,b]$。这是把 $Y=(1-W)y+Wz,\ 0\le W\le1$ 代入光滑乘子，见 [t16w 半圆 (2)](../../20261211-conformal-locality/midpoint/arc.md)。

关于单侧 Blaschke 因子与圆周平均的同类论证，见 [t16w 端点角动量 (4)–(6)](../../20261211-conformal-locality/midpoint/spin.md#从零动量开段到振荡区间)和 [02 端点边界](../../20261211-ising-c4-02-entropy/glide/edge.md)。本页保留全部 $k$、$M$ 联合带与双磁波的 $Y$ 支撑。

## 角速度带外

按联合谱令
$$
          A=\frac{2J}{L},\qquad A_0=\frac{2S}{M},\qquad
          \|v\|_t=\|(1+L)^{t/2}v\|.
$$
则任意 $\delta>0$ 有 $c>0$ 使
$$
       \boxed{\quad
         \big\|\mathbf1_{|A|>\ell+\delta}
                    e^{c|A|\sqrt L}\zeta\big\|_0
                         \le C\|\zeta\|_{-s} .
          \quad}                                                    \tag{1}
$$
每个 $s$ 取为上游允许的正数。特别是 $\sqrt L\ge1$ 上，$A$ 的任意固定幂作用于波仍保留原有负阶。低质量和低横动量同时出现时 (1) 没有直接给 $A^n\zeta$ 的界。

对有限质量上截止 $M\le 2D$，$\zeta(k)$ 有整个复平面的解析代表。事实上对 $w=k'+ih$，以 $\chi(Y)e^{-iwY}$ 读出分布，其中 $\chi=1$ 于 $[a,b]$ 邻域，支在 $(a-\delta/8,b+\delta/8)$。用 $\mathcal H^s$ 的对偶估计得
$$
 \|\mathbf1_{M\le2D}\zeta(w)\|
    \le C(1+D+|w|)^n\|\zeta\|_{-s}
   \begin{cases}
       e^{(b+\delta/8)h},&h\ge0,\\
       e^{(a-\delta/8)h},&h\le0 .
   \end{cases}                                                      \tag{2}
$$
例如 $0<s<1$ 时用一阶范数即可。另由[角表示](../global/angle.md#内部表示)，若 $\mathfrak r$ 是静止反射，则正自旋 $j$ 行在上半平面还可用
$$
                 \zeta_j(w)=
            \left(\frac{w-iM}{w+iM}\right)^j(\mathfrak r\zeta)_j(w).
$$
这先在正紧质量带逐个 $j$ 解析延拓，再由上半平面的乘子范数不超过一去掉下截断和自旋上截断。

固定实 $k$，取 $P$ 为 $D\le\sqrt{L(k)}<2D$ 且 $A(k)\ge d\ge\ell+\delta$ 的内部谱投影。对圆 $w=k+\rho D e^{i\theta}$，上半圆有
$$
 \left|\frac{w-iM}{w+iM}\right|^j
      \le\exp\left(-\frac{2jM h}{|w+iM|^2}\right)
      \le\exp\left(-\frac{d h}{(1+\rho)^2}\right)
                        \quad \text{于 }P .
$$
在下半圆直接用 (2)。对 $P\zeta(w)$ 与任一固定单位向量的分量取对数平均。由次调和性得
$$
 \|P\zeta(k)\|
   \le C(1+D)^n\|\zeta\|_{-s}
      \exp\left\{-\frac{\rho D}{\pi}
                \left(\frac{d}{(1+\rho)^2}-\ell-\delta/4\right)\right\}.
$$
取充分小的固定 $\rho>0$，括号内至少为 $c_1 d$。负自旋在下半圆使用相同论证，改取 $-A(k)\ge d$。现在按 $D=2^m,\ m\in\mathbb Z$ 分带。当 $D\ge1$ 时，按 $d=2^n(\ell+\delta),\ n\ge0$ 再分带，各带用上式在 $|k|\le2D$ 积分相加。当 $D<1$ 时先把 $|A|\le(\ell+\delta)/D$ 的部分按原低频二次范数吸收，其余按 $d=2^n(\ell+\delta)/D$ 分带。后者的总上盖有因子 $D$，来自 $k$ 的积分长度。两处均可取足够小的 $c$，得 (1)。

## 高质量下的第二个横坐标

若 $\eta$ 光滑紧支，则对任意光滑有界函数 $h$，各阶导数有界且在 $[a,b]$ 邻域为零，成立
$$
           \boxed{\quad
                  h(Y+A_0)\zeta\in\bigcap_{n\ge0}\mathcal H^n .
              \quad}                                                \tag{3}
$$
这里 $Y$ 与 $A_0$ 强对易。这是关于换轴前后两个横向坐标的结论，没有断言 $A_0$ 与内部位置测度对易。

首先，整体横向平移两磁窗对应于 $e^{-it k}$，对平移后的 $\eta$ 任意次求导，用负阶波上盖得
$$
                 k^n\zeta\in\mathcal H^{-s}\quad(n\ge0).
$$
因此 $M\le1$ 上波已在所有正阶中，$h(Y+A_0)$ 保持这些空间，因 $Y$ 方向各阶导数一致有界。$M\ge1$ 且 $|A_0|\ge\ell+1$ 时，$|k|\le c_0 M$ 上有 $|A|=|A_0|/(1+k^2/M^2)\ge\ell+1/2$，其中 $c_0>0$ 充分小，故 (1) 给任意正阶。$|k|>c_0 M$ 直接用横向平移导数。合并后先去掉 $k$ 的限制，再作 $h(Y+A_0)$，因为余下两枚谱带只涉及 $M,S$。

令 $P=\mathbf1_{M\ge1,\ |A_0|\le\ell+1}$，$F=(-1)^S\mathfrak r$。对 $N\ge1$，取多项式 $p_m(A_0,k)$ 为
$$
 \exp\left(i A_0 \sum_{j\ge1}
                 \frac{(-1)^j k^{2j+1}}{2j+1}x^j\right)
             =\sum_{m\ge0}p_m(A_0,k)x^m
$$
的形式展开系数。则
$$
          P\zeta=e^{ik A_0}\sum_{m=0}^{N-1}
                       M^{-2m}p_m(A_0,k)F P\zeta
                     +r_N,\qquad r_N\in\mathcal H^{2N-s}.           \tag{4}
$$
确实 $P$ 与换轴对易，且精确相位为 $e^{2iS\arctan(k/M)}$。在 $|k|\le M/2$ 用实变量 $0\le x\le 1/M^2$ 上的 Taylor 余项，$N$ 阶导数按 $C_N(1+|k|)^{3N}$ 控制，因为相位模一，每次导数只需相位的有限阶导数。余项因此被 $C_N(1+|k|)^{3N}M^{-2N}$ 控制。其余区域所有目标图阶都由 $k$ 的幂支付。得到 (4)。最后
$$
                h(Y+A_0)e^{ik A_0}=e^{ik A_0}h(Y).
$$
(4) 每枚有限项在 $e^{ik A_0}$ 之前仍支在 $a\le Y\le b$，因为 $k$ 的任意多项式在 $Y$ 中是常系数微分算子。因此 (3) 成立。
