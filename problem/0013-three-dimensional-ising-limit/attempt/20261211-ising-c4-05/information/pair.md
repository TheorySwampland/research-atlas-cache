# 双法向位移对条件互信息密度的精确配对

**ising-05，条件证明。** 采用[平方根实现 (1)–(4)](root.md)、本端[链式 (1)](../energy/chain.md)、[能量测度 (1)、(4)–(5)](../energy/measure.md)、[通量与小窗 (1)–(2)](../energy/profile.md)和 03 端[双通量 (1)–(2)](../../20261211-ising-c4-03-even-channel/plane/pair.md)、[外支撑 (2)、(6)](../../20261211-ising-c4-03-even-channel/plane/vacuum.md)、[两端单位 (4)–(5)](../../20261211-ising-c4-03-even-channel/plane/energy.md)的候选输入。固定任一实际磁切线 $X$。

## 陈述

沿用[平方根稿](root.md)中的 $U,V,W,B,a,b,o,\Pi,r$。$\log r$ 是给定余部 $o$ 后 $a,b$ 的条件互信息密度，$E\log r=I(a:b\mid o)$。取实光滑紧支面权 $f,g$，分别支在 $U$ 和 $B$ 内部。以 $C(f,g)=C_{33}(f,g)$ 记双法向位移，以 $j_X^\circ$ 记 03 端的无参考窗平方核。则
$$
 \boxed{\quad
     E[C(f,g)\log r]
          =2\iint f(x)g(y)\,j_X^\circ(|x-y|)\,d^2x\,d^2y .
 \quad}                                                            \tag{1}
$$
右端与三枚外框无关，且 $j_X^\circ(d)\asymp d^{-6}$。特别 $f,g$ 都非负非零时严格为正。这里用到了条件密度，和[刚体互信息 (3)](../entropy.md)的无条件密度不同。左端还可把 $\log r$ 换成 $\log r_{U,V}$，因为[平方根稿 (4)](root.md)中的分母不读 $B$，而 $E[C(f,g)\mid a,o]=0$。故仅给出 $U$ 和 $V$ 就已足够。

## 离开支撑的对数导数

记 $A_h^x,d(h)$ 如[平方稿 (1)](../energy/square.md)，$T(g,t)$ 是正高度 $t$ 的法向应力积分，$U(g,t)=u_{T(g,t)}$，$L_f=-\mathcal R_3(f)$。取 $l_0$ 使 $f$ 支撑严格在相应小方片内。若 $J$ 如平方根稿，$H$ 是任一固定正高度紧支有界读数，则
$$
 E[(\log u_J)L_f u_H]
   =\lim_{h\downarrow0}d(h)\int f(x)\,
        E\!\left[\Gamma_\xi(A_h^x,H)
              \left(\frac{u_{J A_h^x}}{u_J}-u_{A_h^x}\right)\right] d^2x .
                                                                    \tag{2}
$$
$\Gamma_\xi$ 表给定真面后的上半空间协方差。若 $J$ 本身紧支在严格正高度，则 (2) 是链式法则与能量测度极化，因为 $\Gamma_\xi(A_h^x,J)/u_J$ 即括号，$\log$ 只在固定正紧区间使用。

一般情形，取同样上下盖的 $J_n$ 只读小半立方外部、严格正高度的紧集，使 $J_n\to J$ 于二阶空间。说明对 $h$ 的一致性。对 $x\in\operatorname{supp}f$，取固定正参考磁窗 $H_*$，与该片和所有小窗有正间隔，写 $w_h(x)=\Gamma_\xi(A_h^x,H_*)$。若 $G$ 是有界的上侧外部读数，与该片有固定正间隔，则
$$
        |\Gamma_\xi(A_h^x,G)|\le C w_h(x) E[|G|\mid\xi].
                                                                    \tag{3}
$$
先在原格，用[逐表相对影响 (1)](../oscillation.md)把 $G$ 投到 $x$ 旁半宽为 $h$ 的固定倍的侧顶壁，振幅由 $C b_x(h,S) E[|G|\mid\xi]$ 控制，$S$ 为充分小的固定正数。$A_h^x$ 可先换成其支撑外小清洁壳上的有界预测，仍在上述侧顶壁以内。由[平方稿 (6) 前](../energy/square.md)的比较及固定步 Harnack 链，$b_x(h,S)\lesssim w_h(x)$。用真面强收敛对固定 $h$ 传递条件协方差、条件绝对矩，再按共同上盖二次逼近得 (3)。$H$ 也满足相同结论，常数可依赖其固定高度。只需对几乎处处 $x$ 成立。

于是 (2) 右端换 $J_n$ 的误差至多
$$
       C E\!\left[E[|J_n-J|\mid\xi]\,
                 d(h)\int_{\operatorname{supp} f}w_h(x)^2d^2x\right]
                    \le C'\|J_n-J\|_2 .
$$
最后一步用能量测度稿 (1) 或 (5)。左端由 $L_fu_H\in L^2$ 和正下盖传递，证 (2)。这一步尤其没有直接把逐点分母乘到随机奇异测度后取极限。

## 去掉远处的条件均值

取 $H=T(g,t)$，固定充分小的 $t>0$，使用分离壳代表。令
$$
      B_h(x)=u_{A_h^x}-\Pi(r^{-1/2}u_{A_h^x})/\Pi(r^{-1/2}) .
$$
这是 $u_{A_h^x}$ 减去一份不读 $B$ 的函数。由 (3)、平方根稿 (2) 及 $E w_h(x)^2\lesssim h^3$，有
$$
             B_h(x)=-\Gamma_\xi(A_h^x,J)/u_J,\qquad
                      \|B_h(x)\|_2\lesssim h^{3/2}.                 \tag{4}
$$
因为 $L_f U(g,t)\to-C(f,g)$ 于二次空间，且 $E[C(f,g)\mid a,o]=0$，由平方根稿 (2) 和本页 (2) 得
$$
 \begin{aligned}
 E[C(f,g)\log r]
   &= 2\lim_{t\downarrow0} E[(\log u_J)L_f U(g,t)]\\
   &=-2\lim_{t\downarrow0}\lim_{h\downarrow0} d(h)\int f(x)
               E[\Gamma_\xi(A_h^x,T(g,t)) B_h(x)]\,d^2x .
 \end{aligned}                                                      \tag{5}
$$
$t$ 固定时无需任何随 $t$ 一致的壳代表上盖。通量与小窗稿 (2) 用于 $\nabla g$，由守恒自零积至 $t$ 给
$$
   \|\Gamma_\xi(A_h^x,T(g,t))+L_g u_{A_h^x}\|_2
                             \le C h^{3/2}t^\kappa .
$$
结合 (4) 和 $d(h)\lesssim h^{-3}$，在 (5) 中换成 $-L_g u_{A_h^x}$ 只付 $O(t^\kappa)$。又由外支撑稿 (6) 及对称性，$E[L_g u_{A_h^x}\mid a,o]=0$，所以
$$
       E[(L_g u_{A_h^x})B_h(x)]
            =\langle L_g u_{A_h^x},u_{A_h^x}\rangle
            =\int g(y)e_y(A_h^x,A_h^x)\,d^2y .
$$
最后按两端单位稿 (1)、(4)，$d(h)e_y(A_h^x,A_h^x)\longrightarrow j_X^\circ(|y-x|)$，在这里的分离紧集上一致且有界。代入即得 (1)。

## 适用范围

公式中 $r$ 用同一切线的真实面边际，换成两张不同切线一般无法在同一空间逐样本相除。由 (1) 可在能量意义把真面作用与两次法向位移配对，不要求真面律相对无相互作用的参考有密度。式 (1) 没有把[全高度负核](../average.md)的真空项写成 $\log r$，因此还没有推出尺度律。
