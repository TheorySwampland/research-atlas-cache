# 在磁子空间上构造二次位置型

沿用[水平反测](ultraviolet.md)与[高能带 (1)–(5)](band.md)。先在磁子空间上造二次型，再于[环境补全](pencil-full.md)实现整个本征方程。目的在核对本征方程互测所加的约束，不把这里的磁子空间识别为 Ising 上的真实首态。

## 未变形的铅笔

以下略去共同积分正常数 $c_d$。写 $p\in\mathbb R^2$，$k=|p|$，$E=ka$，则磁空间的测度为
$$
        d\Omega=(E^2-k^2)^{(d-3)/2}dE\,d^2p,\qquad E>k.
$$
记 $A_0$ 为乘以 $E$，$h_r=e^{-rE}$。对测试 $\phi=\phi(p,E)$ 定义
$$
 Q_0[\phi]=\int\big\{E(|\partial_E\phi|^2+|\nabla_p\phi|^2)
           +2\Re(\overline{\partial_E\phi}\, p\cdot\nabla_p\phi)\big\}\,d\Omega .
                                                                    \tag{1}
$$
所有 $p$ 导数在固定 $E$ 下计算。先取在 $E$ 正紧段支撑、到锥面光滑的函数。设 $z=p/E$，此时 $d\Omega=E^{d-1}dE\,d\nu(z)$，$d\nu=(1-|z|^2)^{(d-3)/2}d^2z$ 于单位圆盘。则
$$
       Q_0[\phi]=\int\left\{ E|(\partial_E)_z\phi|^2
          +E^{-1}\big(|\nabla_z\phi|^2-|z\cdot\nabla_z\phi|^2\big)
                                      \right\}d\Omega ,
$$
其中第一项指固定 $z$ 时的导数模方乘 $E$。由此可取闭包。下文先共用 $Q_0+A_0$ 型闭包，$h_r$ 在此域内。沿 $E$ 的截断在零端的费用为 $O(\epsilon^{d-1})$，无穷远因指数尾而消失。

令 $\mathcal T_r^0=Q_0+r^2 A_0-drI$。分部得
$$
     \mathcal T_r^0[\phi]
       =\int e^{-2rE}\left\{E|(\partial_E)_z f|^2+
               E^{-1}\big(|\nabla_z f|^2-|z\cdot\nabla_z f|^2\big)
                        \right\}d\Omega,\qquad f=e^{rE}\phi .
$$
于是有
$$
 \mathcal T_r^0 h_r=0,\qquad
      \mathcal T_r^0[\phi]\ge 2r\|\phi\|^2
                              \quad(\phi\perp h_r).                 \tag{2}
$$
为核第二式，把密度 $e^{-2rE}d\Omega$ 归一为乘积概率。先沿 $E$ 用 gamma 权 $E^{d-1}e^{-2rE}$ 的 Poincaré 式，常数为 $1/(2r)$，梯度带 $E$ 权。对 $E$ 平均再用圆盘权的 Poincaré 式，常数为 $1/d$，梯度矩阵为 $I-zz^{\mathsf T}$。对平均的梯度作 Cauchy，付 $E$ 的均值 $d/(2r)$，保留梯度上的 $1/E$。两项即证 (2)。

这两条一维及圆盘估计可直接按正交多项式核对。相应的非负算子在多项式上分别为
$$
       -E\partial_E^2+(2rE-d)\partial_E,\qquad
       -\sum_{ij}(\delta_{ij}-z_i z_j)\partial_{ij}+d z\cdot\nabla_z.
$$
它们保次数，在恰为 $n$ 次的正交层上由最高项及对称性分别是 $2rn$、$n(n+d-1)$。分部时圆盘边的通量含 $(1-|z|^2)^{(d-1)/2}$，趋零。多项式在两个二次空间中稠密，前者由指数矩与 Laplace 唯一性，后者由紧支。对光滑测试的梯度与各次本征多项式的归一梯度作 Bessel 估计，再用函数展开即可。

## 缺陷型的原函数

写 $T(a,b)$ 为[高能带 (3)](band.md)对 $dL/L$ 叠加后的 Lebesgue 核，令
$$
         N(k,E,F)=k^{d-3}T(E/k,F/k).
$$
[压缩](ultraviolet.md#模型)后的时间型为 $A_0+\epsilon A_1$，其中
$$
       A_1(\phi,\psi)=
          \int N(k,E,F)\overline{\phi(p,E)}\psi(p,F)
                                                    \,dE\,dF\,d^2p .
$$
该实对称核只在 $E/F\in[1/2,2]$、$k\le\min(E,F)/L_0$ 时可能非零。对任意固定的 $i,j$，
$$
       |\partial_E^i\partial_F^j N|\le C_{ij} E^{d-3-i-j},\qquad
       \int N(k,E,F)\,dF=0,\qquad \int_0^\infty k N(k,E,F)\,dk=0 . \tag{3}
$$
第一式由 $T(a,b)=\int_{L_0}^\infty L^{d-3}H(a/L,b/L)\,dL/L$ 给出，第二式是零行。最后一式在每个 $L$ 上换元 $t=1/(kL)$ 后，要算 $\int t^{-d} H(tE,tF)\,dt$。按高能带稿 (3) 将 $t\partial_t$ 分部即零。分段换序的绝对值仍只付 $\int_{L_0}^\infty L^{-2}dL/L$ 的常数倍。

令 $Z=-\partial_F^2N$，$Z_\pm=(Z\pm Z^{\mathsf T})/2$，转置交换 $E,F$。取
$$
              B(k,E,F)=-\frac1k\int_0^k l Z_-(l,E,F)\,dl .
$$
$B$ 是反对称核，$Z_\pm$ 及 $B$ 的行列积分均零。由 (3) 还保留相同的支撑限制，且 $|Z_\pm|\le C E^{d-5},\ |B|\le C E^{d-4}$。记 $\phi_E=\phi(p,E)$，$\partial_k$ 在固定 $E$、方向上求导，定义
$$
 \begin{aligned}
 Q_1(\phi,\psi)=\int\big[
 &N\overline{\nabla_p\phi_E}\cdot\nabla_p\psi_F
    +B\overline{\partial_k\phi_E}\,\psi_F
    +B^{\mathsf T}\overline{\phi_E}\,\partial_k\psi_F
    +Z_+\overline{\phi_E}\psi_F\big]\,dE\,dF\,d^2p .
 \end{aligned}                                                       \tag{4}
$$
它对称，且对每个 $r>0$，
$$
                    Q_1(\phi,h_r)=-r^2 A_1(\phi,h_r).               \tag{5}
$$
确实 $\nabla_p h_r=0$。将 $\partial_k$ 从测试上移开，$-k^{-1}\partial_k(kB)=Z_-$。两项合成 $Z$ 后，对 $F$ 分部两次即得 (5)。$k=0$ 的边界项由 $kB\to0$ 消失。

## 相对型界

有 $|Q_1[\phi]|\le C Q_0[\phi]$。固定 $p$ 后，令 $I=[l,2l]$ 为 $E$ 的二幂段，$F$ 只需取在固定倍加宽的 $I^*$ 上，且 $E,F\ge L_0 k$。当 $L_0$ 足够大时，这些加宽段均可留在 $E\ge2k$。首项由核上盖和 Cauchy 直接付
$$
                 C l^{d-2}\int_{I^*}|\nabla_p\phi_E|^2 dE .
$$
在第二项用零行将 $\psi_F$ 换成 $\psi_F-\psi_E$，第三项用零列。末项用对称性和零行换成 $-\tfrac12 Z_+|\phi_E-\phi_F|^2$ 的积分。用
$$
         |\phi_E-\phi_F|^2\le C l\int_{I^*}|\partial_u\phi_u|^2du
$$
及核上盖，这三项合计按相同权支付 $\nabla_p,\partial_E$ 的平方和。在 $E\ge2k$，(1) 控制此量。有限重叠即可求和。这个版本只用导数，不需低频处再加零阶项。

由 (2)、(5) 和相对型界，对充分小的 $\epsilon$，全 $r>0$ 有
$$
   \boxed{\quad
        (Q_0+\epsilon Q_1)+r^2(A_0+\epsilon A_1)-drI
                      \ \ge\ \tfrac12\mathcal T_r^0\ \ge0 .
      \quad}                                                       \tag{6}
$$
先在 $h_r$ 正交补上用 $Q_0+r^2 A_0\le(1+d/2)\mathcal T_r^0$，再用 (5) 去掉对正交补的限制。等号向量恰为 $h_r$ 的倍数。特别是，二次位置铅笔在整张压缩空间内的本征和变分约束仍与水平能量差相容。
