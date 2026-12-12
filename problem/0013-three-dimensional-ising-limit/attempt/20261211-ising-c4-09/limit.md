# 非负窗首根与磁荷容量的双向比较

本端 ising-c4-09。[有限图上界](radius.md)是此处新增输入。在所引临界格估计成立时，本稿补 [t13w 对偶稿 (4)](../20261211-scale-rigidity/capacity/dual.md) 的上界并给出全形状推论。上游文稿及本稿均按研究候选使用，尚未形式化。此稿没有证明 C。

## 符号与结论

固定三维最近邻、单位耦合、精确临界、零场无限体积自由态。取任一实际切线 $X$，允许再乘任意正常数。对体窗和固定平面上的窗分别取 $d=3,2$，用 $d$ 维体元。$f$ 为任意非零非负光滑紧支窗。写

$$
 \begin{aligned}
 K_X(r)&=E[X(0)X(r e_1)],\qquad g_X(r)=\sqrt{K_X(r)},\\
 F_X(f)&=\left(\inf\{t>0:E e^{it X(f)}=0\}\right)^{-1},\\
 B_X(f)^2&=\sup_{0\ne h\le f}
 \frac{\iiint K_X(\operatorname{diam}\{x,y,z\}) h(x)h(y)h(z)\,dx\,dy\,dz}
      {\int h}.
 \end{aligned}
$$

$h$ 取非负光滑紧支，用欧氏直径。$Q_X$ 为 [t13s 远端磁荷](../20261211-tangent-uniqueness/transport/charge.md)，一次导数为 $\int f$。令 $P_X(f)=-[t^3]Q_X(tf)$。在下述输入下有

$$
 \boxed{\displaystyle
 F_X(f)\asymp B_X(f)\asymp
       \sup_{0\ne h\le f}\sqrt{P_X(h)/\int h}.}                     \tag{1}
$$

在 $d=3$ 时，按 [t13w 对偶稿 (1)](../20261211-scale-rigidity/capacity/dual.md)，还与 $L_X(f)=\sup_D\int_D f/C_X(D)$ 可比，$D$ 是有限个有理顶点、互有正距的等大立方之并，$C_X(D)$ 为全正硬钉磁荷。这里不对平面硬钉作额外假设。

对 $d=2$ 或 $3$ 的全部窗，有

$$
 \boxed{\displaystyle
   \sup_f \frac{F_X(f)}{F_Y(f)}
            \asymp\sup_{r>0}\frac{g_X(r)}{g_Y(r)}.}                 \tag{2}
$$

常数不依赖切线、窗、场单位和伸缩倍率。两边允许同为无穷。

## 原格上界

取 $q_j=G(2^j e_1)$，$G$ 为零场无限格二点。使用 [t13s 全尺度滑动幂](../20261211-tangent-uniqueness/rigidity/upper.md) 与 [基础估计清单](../20261211-tangent-uniqueness/REFERENCE.md)，任意自由盒在 [有限图稿 (1)](radius.md) 有共同常数，$1/2<a\le b<3/4$。由有限图稿 (2) 及自由耗尽、Hurwitz 定理，任意有限支撑 $h\ge0$ 都有 $F_{\rm lat}(h)\le C D(h)$。这里 $D$ 中二幂取整的核与三点最大范数直径处的原格轴向二点可比，包括重合处。有限支撑下配分整函数通过有限多个自旋图样的概率传递，原点处均为一。

## 传到切线，含质量退化的子窗

沿给出 $X$ 的实格宽分母列 $s\to\infty$，令 $u_s$ 为磁场的格胞密度乘子，$u_s\asymp G(\lfloor s\rfloor e_1)^{-1/2}$，若另乘常数则相应改变 $u_s$。取

$$
        h_i^{(s)}=u_s\int_{\text{胞 }i} f,\qquad
        \nu_s=\sum_i (v_i^{(s)}/u_s)\,\delta_{i/s},\qquad
                      0\le v^{(s)}\le h^{(s)} .
$$

平面取坐标站镜，极限可用欧氏对称转动。采用 [t13w 连续传递](../20261211-scale-rigidity/capacity/continuum.md) 所用的分离二点收敛、[面迹收敛](../20261211-tangent-uniqueness/fk/trace.md)及 Wick 复紧集界。将 $\nu_s$ 取弱聚点，有 $0\le\nu\le f\,dx$。原格三次能量除以 $|v^{(s)}|$ 正是对 $\nu_s^{\otimes3}$ 积分核 $u_s^2 q_{n(i,j,k)}$ 后除以 $|\nu_s|$。

在直径 $\le\delta\le1$ 的部分，固定第一个点，两枚其余点在半径 $r$ 球内的质量各至多 $C_f(r+s^{-1})^d$。核上盖 $C_X(r+s^{-1})^{-2b}$ 用在直径与 $r$ 可比的各二幂层，最内层含全部重合项。先积分后两点，故**除以 $|\nu_s|$ 以后**，此部仍至多

$$
                     C_{X,f}(\delta+s^{-1})^{2d-2b}.
$$

若 $|\nu_s|\to0$，直径大于 $\delta$ 的其余部分除以 $|\nu_s|$ 后至多 $C_{X,\delta}|\nu_s|^2$。因此质量退化的子窗对上极限贡献为零。

其余情形先用连续截断去掉小直径。二幂取整与最大范数的核按滑动幂至多为固定常数乘欧氏直径处的格轴二点，后者沿离零紧集一致趋于 $K_X$。传入弱极限，再令 $\delta\downarrow0$，上盖得到 $C B_X(f)^2$。确实 $\nu=f p\,dx$、$0\le p\le1$ 可以用 $f$ 乘 $[0,1]$ 值光滑函数逼近，弱收敛及同一小直径估计给能量收敛。取各 $s$ 的近极值子窗，得

$$
        \limsup_s D(h^{(s)})\le C B_X(f).
$$

$C_{X,f}$ 只出现在趋零项，主项常数统一。整函数局部一致收敛与无零圆盘上的 Hurwitz 定理给 $F_X(f)\le C B_X(f)$。

## 反向与比值

对体窗，下界亦可直接用 [对偶稿 (1)](../20261211-scale-rigidity/capacity/dual.md)。给出同时适用于平面的推导。对非负格源 $v$ 的三次磁荷系数，采用 [t13s 三标远端式 (1)](../20261211-tangent-uniqueness/rigidity/vertex.md) 中的总质量两侧比较，得

$$
      -[t^3]Q_{\rm lat}(t v)
              \asymp\sum_{i,j,k}v_i v_j v_k q_{n(i,j,k)} .
$$

三点中有重合时，$-\kappa_4(\sigma_i,\sigma_i,\sigma_k,\sigma_z)=2G(i-k)G(i-z)$，送 $z$ 至远端即可。三点互异时所引式的总质量正是该四点除以远端二点的极限。对每枚固定窗按 [磁荷传递](../20261211-scale-rigidity/capacity/continuum.md) 取格极限，确切的磁荷单位为 $Q_{\rm lat}(t h^{(s)})/u_s\to Q_X(tf)$，所以三次能量核带 $u_s^2$。三次系数只需三阶磁矩的传递，亦可先在零附近取共同复圆周。能量传递用上节同样的小直径估计及双向二点比较。得到 $P_X(h)$ 与 $h$ 的三次能量可比。

[t13t 正实部表示 (2)](../20261211-conformal-locality/choice/magnetic/odd.md) 给 $P_X(h)/\int h\le F_X(h)^2$。这里只需谱在 $[0,F_X(h)^2]$ 上，面窗可先做厚度磨光，用二阶与局部磁荷的连续性取极限。也可以直接在格上用同一表示后传极限。$F_X(h)\le F_X(f)$ 来自[正窗单调性](../20261211-tangent-uniqueness/field/first-zero.md)。传递这两个上盖时，任一固定非负窗的首根倒数按整函数零点连续性收敛，允许倒数为零，因格上零点全实。这证明 (1)。

(2) 上盖由三次积分逐点比较。取光滑概率窗 $\rho$ 支于单位球，$f(x)=r^{-d}\rho(x/r)$。用 $h=f$ 的能量下界和全体 $h\le f$ 的小直径二幂求和，$B_X(f)\asymp_\rho g_X(r)$，同一窗也适用于 $Y$，即得下盖。

## 适用范围与缺口

* (2) 用于 $Y=X,\ X$ 一侧改为空间放大 $\lambda$ 的场时，最坏比值与 $\sup_r g_X(\lambda r)/g_X(r)$ 可比，特别地对体窗在 $\lambda\ge1$ 有 $C\lambda^{-a}$ 上盖，在 $0<\lambda<1$ 有 $C\lambda^{-b}$ 上盖。故 [短距代换稿 (1)–(3)](../20261211-scale-rigidity/zero/ultraviolet.md) 在体窗上对一条实际切线的任意固定伸缩对自动有有限常数。
* 若比较同一切线的两个倍率，所有形状可用同一 $C$。尚不能把 $C$ 改为一，或把最坏首根比换成逐个局部的精确比值。尤其 [乘积稿 (2)](../20261211-scale-rigidity/capacity/product.md) 和全律选择仍待证。
* 对有号实窗，用绝对值给出的无零域常有严重损失。这里没有排除 [t13w 稀疏阵列](../20261211-scale-rigidity/zero/gap.md) 的幂次分离。
