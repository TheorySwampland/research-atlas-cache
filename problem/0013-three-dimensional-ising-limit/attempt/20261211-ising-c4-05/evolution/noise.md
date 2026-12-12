# 两条窄带的条件高斯极限

**ising-c4-05 子研究，Lacia 的条件证明。** 接[二次变差 (1)](variation.md)、[增量 (6)](innovation.md)、[线权 (3)–(5)](line.md)和[两条带积分式 (5)–(6)](integral.md)，各前提均按候选手稿使用。本页固定一条实际磁切线，没有伸缩假设。

## 结论

沿用[积分式](integral.md)的符号，两段 $I,J$ 固定且互隔，条件记录为 $o$，$C_d=C(X_{[d]})$。令
$$
   W_d^I(\varphi)=\frac{1}{d\sqrt{C_d}}\sum_i\varphi(y_i)z_i,\qquad
   W_d^J(\psi)=\frac{1}{d\sqrt{C_d}}\sum_j\psi(z_j^{\rm loc})z'_j.
$$
$z_j^{\rm loc}$ 表第二段的胞中心，$z_i,z'_j$ 是两侧分别从左至右揭示时对正磁参考 $H$ 作预测的增量。取任意有限组连续权、任意有限组积分稿容许的有界正高度读数及指标 $0$。在给定 $o$ 后，
$$
 \boxed{\displaystyle
 \left(W_d^I,W_d^J,\left(\frac{U_F}{d^2 C_d}\right)_F\right)
       \ \Longrightarrow\
 \left(W^I,W^J,\left(\iint c_F(y,z)W^I(dy)W^J(dz)\right)_F\right).}
                                                                    \tag{1}
$$
这里 $U_0=r_o-1,c_0=2k$，其余 $U_F$ 是 $u_F$ 在两份条件边际乘积下的双侧中心化。右边先固定真实底面 $\xi$，再取相互独立的中心高斯随机测度 $W^I,W^J$，控制测度分别为 $\mathcal M_H^I,\mathcal M_H^J$。双积分为给定底面后对乘积控制测度作二次延拓。式 (1) 的意思是，任何固定有界 Lipschitz 函数在左侧给定 $o$ 后的期望，与其在右侧给定 $\xi$ 后的期望之差在 $L^1(\pi)$ 趋零。左侧可用条件边际乘积或真实联合表。

例如在条件边际乘积上再独立抽两份替换值，作两向差 $\Delta$（各向均为换入减原值）。则有
$$
   \frac{\Delta u_F}{d^2 C_d}
           \ \Longrightarrow\
       \iint c_F(y,z)(W^{I,\mathrm{new}}-W^I)(dy)
                       (W^{J,\mathrm{new}}-W^J)(dz),                \tag{2}
$$
两枚新的高斯测度独立复制。左边若改取 $\Delta\log r_o$，则用 $2k$ 代 $c_F$。这里不主张对随 $d$ 加速的外部读数有相同的收敛。

## 条件特征函数

给定 $o$，先只看一条带。由增量稿 (6)、线权稿 (3) 及 $C_d\asymp1$，任一实线性组合的各步 $D_i=\varphi(y_i) z_i/(d\sqrt{C_d})$ 满足
$$
    \max_i |D_i|\le C_\varphi d^{p-1}=:\epsilon_d,\qquad p>1 .
$$
确实逐胞振幅至多 $C d^p$，卷积核可和，所得原格上界可通过有限片预测传递。由二次变差 (1)，
$$
   V=\sum_i D_i^2,\qquad V_o=E[V\mid o],\qquad
   V,V_o\ \longrightarrow\ V_\xi=\int_I\varphi^2\,d\mathcal M_H^I
                                             \quad\text{于 }L^1(\pi).
$$

固定 $B>1$，在累计平方和首次超过 $2B$ 之后截断步长为零，记截后量为 $\widetilde D_i$、$\widetilde V$。$\prod_i(1+\mathrm i\widetilde D_i)$ 的条件期望为一，模至多 $e^{(2B+\epsilon_d^2)/2}$。对数的泰勒式给
$$
  \prod_i(1+\mathrm i\widetilde D_i)
     =\exp\left(\mathrm i\sum_i\widetilde D_i+\widetilde V/2
                       +O(\epsilon_d(2B+\epsilon_d^2))\right).
$$
在 $V_o\le B$ 上，条件截断概率的积分至多 $E|V-V_o|/B$，且 $|\widetilde V-V_o|\le |V-V_o|$。故
$$
 E\!\left[{\bf1}_{V_o\le B}
   \left|E[e^{\mathrm i\sum D_i}\mid o]-e^{-V_o/2}\right|\right]
                     \le C_B(\epsilon_d+E|V-V_o|).
$$
在余集用上界二，先令 $d\downarrow0$ 再令 $B\to\infty$。从而条件特征函数在一次空间趋于 $e^{-V_\xi/2}$。两条带在条件边际乘积下独立，故联合式同样成立。有限维的有界 Lipschitz 测试可先把变量截到大立方体，再由有限三角和一致逼近。可在双倍立方体内连续延拓，边缘为零，并用周期 Fejér 平均使上盖一致，立方体外的费用按二阶矩控制。

## 二重积分

对各 $U_F$ 先用[积分稿 (6)](integral.md)及 $E S_U S_V\le C d^4$，得到除以 $d^2 C_d$ 后的二次误差 $O_F(d^\eta)$。在确定网格上以有限个连续分割函数的乘积代替系数，网格直径 $\delta$，系数取网点处的 $E[c_F\mid o]$。确定 Hölder 模和混合增量正交给额外二次误差 $O_F(\delta^\eta)$。给定 $o$，有限个系数有确定上界。对它们先作有界区间的有限量化，应用上一节的有限维结果，误差由两个增量和的二阶上盖及 Cauchy 控制。网点的条件系数与 $c_F$ 本身相差趋零，由[积分稿 (5) 的证明](integral.md#整条带内的核替换)，也可用带外投影在固定读数上强趋恒等。故每个固定网格的极限正是按相同网格逼近的右侧。高斯双积分的等距及 $E\mathcal M_H^I(I)\mathcal M_H^J(J)<\infty$ 允许送 $\delta\downarrow0$。得到 (1)。真实联合表和条件边际乘积的总变差一致趋零，由[窄带界 (2)](seam.md)。

对 (2) 的四项取同一组网格及同一组系数，使用两侧各两列独立增量。差分恰消掉全部单边函数。$\log r_o$ 与 $r_o-1$ 在同一归一化下的二次误差趋零，见积分稿。故同一论证给出 (2)。

**界限。** 极限是给定底面后的高斯乘积积分，通常并非一个高斯变量。此处没有将高频光向波当作固定正高度读数。
