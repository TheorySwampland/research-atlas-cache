# 一枚放大原子的相位和质量

Lacia，ising-06。取[梯度稿](gradient.md)及[原子方向 (1)](atom.md)的候选输入。另用 07 [精确同点 (3)](../../20261211-ising-c4-07-radial-comparison/commutator/mark.md)（Git blob `02207e8e`）。本页的分位数与[普通质量极限 (4)–(5)](../scalar/mass.md)用法不同。入射波 $Z_n$ 和标记 $z=\eta_n(\{x\})$ 都随 $n$ 变化。要从型的共轭式得到强极限，关键是将一次交换子只送到图有界而底空间范数趋零的测试上。

## 一枚可读原子

取离零有界开区间 $I=(u,v)$，实窗 $0\le\chi\le1$ 光滑紧支于 $I$，复窗 $g\in C_c^\infty(I)$ 的支撑上有 $\chi=1$。选 $h\in C_c^\infty(E)$ 非负，在 $\bar I$ 上为一，且 $|h'|^2\le C h$。记
$$
       a=\eta(\chi),\qquad H=\eta(h),\qquad z_x=\eta(\{x\}).
$$
固定 $0<l<L$，取 $0\le\tau(a,H)\le1$ 光滑，支在 $a>l,\ H<L$ 的有界区域内。令 $\psi$ 实光滑，$0\le\psi\le1$，在 $t\le7/10$ 取零，在 $t\ge4/5$ 取一。对任意有界连续 $b$ 取
$$
     B(\eta)=\tau(a,H)\int g(x)\psi(z_x/a)b(z_x)\,\eta(dx).
                                                                    \tag{1}
$$
在 $a=0$ 处取零。至多一枚位置有贡献，因为在 $g$ 的支撑内它对 $a$ 的贡献是 $z_x>7a/10$。记其位置为 $x_*$，质量为 $z$。只在 $B\ne0$ 处使用这两个记号。下标 $n$ 表代入 $\eta_n$，约定带 $B$ 的项在 $B=0$ 处取零。

令 $p_n$ 为任意满足 $|p_n|\to\infty$ 的实列。对 $f\in C([0,\infty])$ 有
$$
 \boxed{\quad
    \left\|f\left(\frac{M}{r_n|p_n|}\right)e^{ip_n x_{*,n}}B_n Z_n
       -e^{ip_n x_{*,n}} f(z_n^{-1/2}) B_n Z_n\right\|
                             \longrightarrow 0 .\quad}              \tag{2}
$$
只要 (1) 的全部参数预先固定即可。不要求 $|p_n|/r_n$ 有下界或上界。

## 分位数及其梯度

取 $P$ 为实光滑非减函数，在 $t\le2/5$ 取零，在 $t\ge3/5$ 取一。取实光滑紧支 $\xi(a,H)$，在 $\operatorname{supp}\tau$ 的开邻域为一，并要求其支撑内 $a>l/2,\ H<2L$。记
$$
 \begin{aligned}
      F_y&=\eta(\chi\mathbf1_{(-\infty,y]}),\qquad
      T=\xi(a,H)\left(v-\int_I P(F_y/a)dy\right),\\
      F_y^e&=\int\chi(x)\Phi((y-x)/e)\,\eta(dx),\qquad
      T^e=\xi(a,H)\left(v-\int_I P(F_y^e/a)dy\right).
 \end{aligned}
$$
$\Phi$ 为光滑非减阶跃，导数支在 $[-1,1]$，两端分别为零和一。所有除法只在 $\xi$ 支撑的稍大开邻域内使用。在 (1) 有贡献时，$F_y/a$ 从小于 $3/10$ 跳到大于 $7/10$，故 $T=x_*$。

固定 $e>0$，$T^e$ 可由可用柱函数在读数和梯度上一致逼近。确实将 $y$ 积分换成有限和即可，因在所需的 $H\le2L$ 上有一致的连续模。对 $T^e$ 取[样本梯度 (2)](gradient.md#记号)。除去对 $\xi$ 和分母 $a$ 求导的两项，剩下的部分为
$$
   -\frac{\xi}{a}\chi'(x)\int_I P'(F_y^e/a)\Phi((y-x)/e)dy
       +\frac{\xi}{a}\chi(x)\int\Phi'(s)P'(F_{x+es}^e/a)ds .
$$
在第二项用 $e$ 小于 $\operatorname{supp}\chi$ 到端点的距离。两项的极限为
$$
   -\frac{\xi}{a}\chi'(x)\int_x^v P'(F_y/a)dy
       +\frac{\xi}{a}\chi(x)\int_0^1 P'((F_{x-}+t\chi(x)z_x)/a)dt .
                                                                    \tag{3}
$$
只在 $x\in I$ 读 (3)，其余位置该部分取零。对 $\xi$ 和分母的两项分别是
$$
    (\xi_a\chi'(x)+\xi_H h'(x))\left(v-\int_I P(F_y/a)dy\right),
        \qquad
    \frac{\xi\chi'(x)}{a^2}\int_I F_y P'(F_y/a)dy .
$$
记四项和为 $\partial T$。在 $B\ne0$ 的样本上，$P'(F_y/a)=0$ 几乎处处，$\xi$ 恒一且导数为零。于是
$$
     \boxed{\qquad
          \partial T(\eta,x)=\mathbf1_{x=x_*}/z,qquad
          \Gamma_n(T,T)=1/z_n-r_n^{-2}\quad(B_n\ne0).
            \qquad}                                               \tag{4}
$$

以下说明当 $n$ 变化时的梯度逼近。因 $a$ 离零且 $H$ 有上界，$T^e,T$ 有界，$\eta(|\partial T^e|^2),\eta(|\partial T|^2)$ 也一致有界，$h'$ 项用 $|h'|^2\le C h$。$\int_I|F_y^e-F_y|dy\le 2ea$，故 $|T^e-T|\le C e$。在 (3) 第一项及另两项中，梯度误差受 $C e(|\chi'|+|h'|)$ 控制。对第二项使用
$$
   |F_{x+es}^e-F_{x-}-\Phi(s)\chi(x)z_x|
       \le \eta\{y\in I:0<|x-y|\le2e\}\qquad(|s|\le1).
$$
在左侧误差去掉后以 $t=\Phi(s)$ 换元得 (3)。右端在所用样本上至多 $2L$，故平方可用常数乘其自身上盖。按 07 的[严格近点 (3)](../../20261211-ising-c4-07-radial-comparison/commutator/mark.md#同点与近点)及 (1) 的同一大窗控制，
$$
   \lim_{e\downarrow0}\limsup_n
        \int\eta_n(|\partial T^e-\partial T|^2)d\Pi_n=0,qquad
                     \|\partial T^e-\partial T\|_{L^2(\omega)}\to0 . \tag{5}
$$
零样本上导数为零。极限测度一边也可直接用有界收敛。固定 $n$ 先送 $e\to0$ 时，有同一梯度收敛。

## 用型演算读分位数

对固定 $n$，上述逼近使 $T_n$、$e^{isT_n}$ 保持 $V_n$，并有
$$
   A_n e^{isT_n}w=e^{isT_n}
          \big(A_n w+i s[A_n,T_n]w+s^2\Gamma_n(T,T)w\big)
                           \quad(w\in V_n)                          \tag{6}
$$
在 $V_n^*$ 中成立。说明极限的域。对逼近乘子之差 $U$ 和 $w\in\operatorname{Dom}A_n$，有
$$
     \|Uw\|_{V_n}^2=\Re\langle A_n w,U^2 w\rangle+
                              \langle w,\Gamma_n(U,U)w\rangle .
$$
$U$ 实，$\Gamma_n(U,U)$ 按梯度方差读取并依样本有界趋零。指数可分成正弦、余弦同理。故各算子在 $V_n$ 上强收敛，先用固定 $s$ 的一致乘子图界，再以稠密性延拓。共轭式按型配对取极限即可。由 $\Gamma_n(T,T)$ 的统一上盖和 (6) 的非负性得到
$$
              \|e^{isT_n}w\|_{V_n}\le\|w\|_{V_n}+C |s|\|w\| .
                                                                    \tag{7}
$$
同时 $T_n Z_n$ 在 $V_n$ 中存在，因[梯度稿 (2)](gradient.md#记号)的实能量等式对梯度差适用，逼近序列在图中 Cauchy，普通极限亦由 $a\ge l/2$ 上的有限控制测度给出。由 (5) 可读出其在[高质量测试 (3)](gradient.md#高质量测试)上的投影为 $\mathcal D(\partial T)$。

对任一实可用柱函数 $F$，$F(0)=0$，有
$$
    [A_n,T_n]F_n Z_n=F_n A_n T_n Z_n-2\Gamma_n(T,F)Z_n .             \tag{8}
$$
确实对逼近乘子使用[乘法法则 (5) 前](gradient.md#导数的乘法法则)的对偶等式，再按图强收敛及 (5) 的固定 $n$ 版本取极限。最末项的普通范数一致有界，因为 $\Gamma_n(T,T)$ 有上盖，且 $\int\Gamma_n(F,F)d\Pi_n$ 一致有界。故 (8) 在高质量测试上的实配对由 $\mathcal D(F\partial T)$ 给出。

## 预解

记 $p=p_n$，$R_n=(1+A_n/p^2)^{-1}$。对实 $F$ 如上，由 (6) 及 (8) 得
$$
  \lim_{\mathcal U}
     \|R_n e^{ipT_n}(1+\Gamma_n(T,T)) F_n Z_n
                        -e^{ipT_n}F_n Z_n\|
           \le C\|\mathcal D(F\partial T)\| .                       \tag{9}
$$
具体地，与任意单位向量 $u_n$ 配对取实部。由 (6) 余下两项，一项的模至多
$$
       |p|^{-2}\|e^{-ipT_n}R_n u_n\|_{V_n}\|F_n Z_n\|_{V_n}=O_F(|p|^{-1}),
$$
其中 $\|R_nu_n\|_{V_n}\le |p|/2$ 且可用 (7)。另一项即 (8) 在 $\pm i p^{-1} e^{-ipT_n}R_n u_n$ 上的实配对。该测试的图范数一致有界、普通范数趋零。取使实部等于范数的单位向量即可。对复 $F$ 分成两份实测试使用 (9)。

为将 (9) 中的 $F_n$ 换成 (1) 的 $B_n$，需有同一表的可用光滑柱函数 $F$ 满足
$$
   \limsup_n\int |F(\eta_n)-B(\eta_n)|^2 d\Pi_n
             +\int |F(\eta)-B(\eta)|^2 d\Pi
                  \quad\text{任意小}.                              \tag{10}
$$
取 $0\le\chi_0\le1$ 光滑紧支于 $[-1,1]$，在零为一。把 $z_x$ 换成 $\eta(\chi_0((\cdot-x)/e))$，只在 $x\in\operatorname{supp}g$ 及 $e$ 足够小时用。误差至多附近严格异点的质量。在 (1) 中 $H\le L$，故由一致连续性、严格近点上盖及 $\Pi_n(a>l)\le C/l$，代价满足 (10)。例如先在质量误差小于固定 $\delta$ 处用模连续性，其余先用 Markov 和两次取样。固定 $e$ 后，先将 $b$ 在 $[0,L]$ 上一致逼近为光滑函数，再将积分中依赖 $x$ 的系数及其卷积窗以固定网格和光滑分割作有限和逼近。每个系数只需在 $\operatorname{supp}g$ 上一致逼近，求和中保留 $\eta$ 对固定光滑窗的积分。因 $H\le L$，误差一致趋零。所有近似保留 $\tau$ 截断，故均可用且零样本处消失。

现在 $B\partial T$ 只在原子方向有值，由 (4) 和[原子消去 (1)](atom.md)可知 $\mathcal D(B\partial T)=0$。$\eta(|\partial T|^2)$ 的统一上盖及 (10) 使 (9) 右端任意小。左端用 $\|R_n\|\le1$ 和 $\Gamma_n(T,T)$ 一致有界传递。再在 (1) 中把 $b(z)$ 换为 $b(z)z/(1+z)$，用 (4) 得
$$
      \|R_n e^{ip_n x_{*,n}} B_n Z_n
           -e^{ip_n x_{*,n}}(z_n/(1+z_n))B_n Z_n\|\to0 .
$$
此处因任一自由超滤皆可取，收敛为沿原共同子列的通常收敛。反复应用时 $b$ 只需再乘相同的连续因子，故同式传递至 $R_n$ 的任一多项式。最后 $R_n$ 与 $(1+M^2/(r_n p_n)^2)^{-1}$ 的算子范数差至多 $p_n^{-2}$，以 $s\mapsto(1+s^2)^{-1}$ 的多项式逼近 $C([0,\infty])$ 即证 (2)。

**边界。** 此处只读在固定窗占有大部分局部质量的一枚原子。最终[拼回全部位置](mass.md)还需排除不同小窗之间的交叉影响。
