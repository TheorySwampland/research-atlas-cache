# 逆质量迹与高频剪切的全轨道接触量

Lacia。采用 [03 迹槽 (1)–(5)][scalar]、[频率振荡 (1)–(2)](oscillation.md)、[全轨道首项 (1)–(3)](balance.md)、[有号位置 (1)](signed.md) 与所列候选上游。$m$ 为[幂和 (2)](weight.md)的回归平衡测度，可有无穷总质量。仍用 $c$ 为应力首项系数，$\zeta$ 为其长度代表，
$$
          h_p=\frac{p^2}{M^2+p^2},\quad
          L_p=-2Z-J_\ell h_p\ \ (\Lambda>0),\quad
          \nu(q)=1-\mu(e^{iqx}) .
$$
本页的 $L_p$ 专指迹波。记
$$
           A=\int (1+d_X(1))\,dm(X),\qquad
           C_X(p,q)=c_X(\nu(q)L_p)=q^2 H_X(p,q),\quad p>0 .
$$
$H_X$ 是 03 的交叉系数。这里 $A$ 是带符号常数，**不是**迹谱的正常数。

## 可积余项

存在共同的 $\epsilon>0$ 使
$$
 \boxed{\qquad
 \begin{aligned}
  \int |C_X(p,q)+2(1+d_X(q))|\,dm
                 &\le C_m (p/|q|)^\epsilon && (|q|\ge p),\\
  \int |C_X(p,q)|\,dm
                 &\le C_m (|q|/p)^2 && (|q|\le p).
 \end{aligned}
 \qquad}                                                          \tag{1}
$$
证明先按换单位令 $p=1$。在 $l<\Lambda\le2l$ 记投影 $A_l$。有
$$
       \|A_l L_1\|_{\theta,m}\le C_m l^{-1/2} e^{-c l}
                          \qquad(l>0).                              \tag{2}
$$
这里 $\theta<1$ 如幂和稿。$l\le1$ 分开 $Z$ 和 $J_\ell h_1$ 用平衡稿 (3) 前的两项估计。$l>1$ 时按 02 [正长度显式尾 (3)][zero] 去正弦列，换 $J_t$ 为 $J_\ell$。因为 $L_1$ 正是逆质量迹的 $1-h_1$，正长度上的常项按同一紧余弦截断读取。相应输入质量核上盖 $C e^{-c l}\min(1,(lM)^{-1})$，故平衡稿的 $\theta$ 幂和控制仍成立。

给每个长度段乘 $\min(2,2q^2 l^2)$，$c$ 再付 $C\sqrt l$。由 (2)，
$$
   \int |C_X(1,q)|^\theta dm
      \le C_m
         \begin{cases}
            |q|^{2\theta},& |q|\le1,\\
            1+\log|q|,& |q|\ge1 .
         \end{cases}                                                \tag{3}
$$
逐切线同一证明用普通范数给小频的二次幂、其余至多对数。故 (3) 也可把指数改为任一 $\theta'\in(\theta,1)$，大端至多付对数固定幂。对大频的差，按[振荡稿 (2)](oscillation.md)先取逐点余幂，再用 (3) 与[平衡稿 (1)](balance.md) 支付 $\theta'$ 次幂，余下 $1-\theta'$ 次收真正幂，缩小指数吸收对数。小端按 (2) 直接对一次幂求和。还原 $p$ 得 (1)。

## 一个有限有号测度

在某个包含零的固定位置紧段也保留两端谱配对，定义
$$
        D_p(dx)=\int \langle\zeta_X,\mu_X(dx)J_{\ell,X} h_p\rangle
                                                          dm(X).
$$
先在有界位置集上按真实长度二幂段定义。它在原点无原子，且在**全实轴**上有
$$
 \boxed{\begin{aligned}
   \int (1+|px|^{2+\epsilon})\, |D_p|(dx)&\le C_m,\\
   \int e^{iqx}D_p(dx)&=2A+\int C_X(p,q)\,dm(X),\\
   \int D_p(dx)&=2A .
 \end{aligned}}                                                     \tag{4}
$$
第一行用总变差，可再减小 $\epsilon>0$。这里先做中心积分，未断言单枚切线的同一测度在大位置具有有界总变差。

确实可取 $p=1$。在小长度 $l\le1$，$\|A_l\zeta_X\|\le C\sqrt l$，而 $\|J_\ell h_1\|_{1,m}\le C_m$。在大长度，用 $J_\ell h_1=-2Z-L_1$，$L_1$ 项按 (2) 可和。$Z$ 项在 $|x|\le B$、$l\ge B$ 时依[有号位置稿 (1)](signed.md)的证明，用质心幂替换环带，得可和的 $(B/l)^{\delta(1-\theta)/2}$。所以原定义在有界位置集绝对收敛，零原子用逐份无原子。这也说明对 Schwartz 测试按原定义绝对收敛，位置半径达 $B$ 时费用至多对数增长。

在 $|x|\ge1$ 可先按每个位置环应用有号位置稿的零平均，故
$$
          D_1(dx)=-\int\langle\zeta_X,\mu_X(dx)L_1\rangle\,dm(X)
                                      \qquad(|x|\ge1).
$$
右侧在相应位置集先局部读取。按[代表矩 (2)](ratio.md)，
$\|\mu(|x|^{2+2\epsilon})^{1/2}A_l\zeta_X\|\le C l^{3/2+\epsilon}$，
$\|\mu(|x|^2)^{1/2}A_l L_1\|\le2l\|A_l L_1\|$。由测度 Cauchy，乘起来控制位置权 $|x|^{2+\epsilon}$ 下的总变差。用 (2) 的一次幂版本求和，得到第一行。

## 恢复原点项

用[有号位置稿](signed.md)的 $a_u=E_u J_t1/\rho_{2,X}((0,u])$ 代替 $\zeta$。每个 $a_u$ 与 $J_\ell h_1$ 正交。于是对 Schwartz 测试 $g$，
$$
 \langle a_u,\mu(g)J_\ell h_1\rangle
     =\int \widehat g(q)\,\langle a_u,
                         2N_q+\nu(q)L_1\rangle\,dq ,
                     \qquad N_q=\nu(q)Z .
$$
因为 $\nu(q)$ 在零长度消失。左侧可按前段的长度与位置估计送 $u\downarrow0$，$\|A_l a_u\|\le C\sqrt l$ 一致。右侧第二项由 (2) 同法处理。第一项在 $|q|\ge u$ 时用[平衡稿 (2)](balance.md)除以 $\sqrt u$，误差在 $L^1_m$ 受 $C_m(u/|q|)^\eta$ 控制，极限为 $2(1+d_X(q))$。在 $|q|<u$ 直接用 $\|N_q\|_{1,m}\le C_m\sqrt{|q|}$。故测试等式在中心积分后成立。两侧关于 $q$ 都连续，$q=0$ 用 (1)，得 (4)。一般 $p$ 用单位协变即得，$D_p$ 为 $D_1$ 在 $x\mapsto x/p$ 下的推前。

因此 $\widehat D_1(q)$ 在无穷远有真幂衰减，二次导数在实轴连续且 Hölder。原点有
$$
        \int x^2 D_1(dx)=-\int c_X(\Lambda^2 L_1)\,dm(X).          \tag{5}
$$
在 (4) 除二阶差后取极限，使用 $\lvert\nu(q)/q^2\rvert\le\Lambda^2/2$ 和 (2) 即可。这里没有已知的正性，尤其不能只凭 (5) 判定 $A$ 的符号。

[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
[scalar]: ../../20261211-ising-c4-03-even-channel/ray/scalar.md
