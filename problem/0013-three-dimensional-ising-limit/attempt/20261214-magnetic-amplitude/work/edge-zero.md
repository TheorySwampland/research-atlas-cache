# 硬钉的平均磁荷与首个 Lee–Yang 零点相遇

沿用[临界选站](digit.md)、[边界消息 (4)–(7)](branch.md)、[磁荷的正实部表示 (2)][pick]。$D_n$ 有 $N_n=m^n$ 个站，$q_n(u)$ 为在全部站施加相同强度 $u$ 时，每个指定站的平均远端磁荷。$Z_n(z)=E\exp(zS_n)$ 取的是零场磁矩母函数，正虚零点依次为 $i\tau_{n,l}$，按重数，$\tau_n=\tau_{n,1}$。记
$$
      H_n=\sum_{j<n} a_j^2,\qquad B_n=2\Gamma_m H_n,\qquad
           a_j=m^j\sqrt{G(L_je_1)}\,,\qquad j\ge0 .
$$

## 反正弦分布

每份 $n$ 有一个概率 $\nu_n$，使
$$
       q_n(z)=\int\frac{z}{1+v z^2}\,d\nu_n(v),\qquad
                 \operatorname{supp}\nu_n
                         \subset\{0\}\cup\{\tau_{n,l}^{-2}:l\ge1\}.
$$
这是[正实部稿][pick]在固定格距、有限支撑的版本。确实 $q_n$ 是实奇亚纯函数，右半平面实部非负，由多变量 Lee–Yang 及远端取极限；分母只可能在虚轴为零。圆盘 Poisson 表示把两枚共轭边界点合并，测度质量由 $q_n'(0)=1$ 确定。允许分母的一些根被分子消去。零处实际没有原子，因为正实轴上 $q_n$ 有界。

若 $H_n\to\infty$，则有
$$
  \boxed{\begin{aligned}
        (v\mapsto v/B_n)_*\nu_n
          &\ \Rightarrow\ \frac{\mathbf1_{0<x<1}}{\pi\sqrt{x(1-x)}}\,dx ,\\
           \tau_n\sqrt{B_n}&\longrightarrow1,\qquad
               q_n(\infty)/\tau_n\longrightarrow1 .
  \end{aligned}}                                                       \tag{1}
$$
第一行是反正弦分布，给**磁荷的权**，不按零点个数均分。由[复盘 (7)](branch.md)可知第一行的测度支撑在 $[0,1+o(1)]$，且其任一固定次矩趋于
$$
         (-1)^k [z^{2k}](1+z^2)^{-1/2}={2k\choose k}4^{-k}.
$$
这些是上式密度的矩，令 $x=\sin^2 v$ 直接积分即可。紧支矩唯一给出弱收敛。极限的支撑抵达一，且每个 $\nu_n$ 的最大支撑点不超过 $\tau_n^{-2}$，故 $\tau_n^{-2}/B_n\to1$。再用[正实场 (5)](branch.md)即得末项。

还有两种读法。对任意固定 $l\ge1$，
$$
     \tau_{n,l}\sqrt{B_n}\to1,\qquad
       \frac{q_n(y\tau_n)}{\tau_n}\longrightarrow\frac{y}{\sqrt{1+y^2}}
                     \qquad(0\le y\le\infty).                      \tag{2}
$$
第一式在一的任一左邻域选 $l$ 个不交区间，各在极限中有正质量，故最终均有零点。第二式对整个闭段一致，由正实场 (5)；例如沿 $y_n$ 变动且 $y_n\to0$ 时用 $q_n(u)\le\tanh u$，趋于无穷时 $\tanh(y_n\tau_n)/\tau_n\to\infty$。也可将虚场限制到 $|\operatorname{Im}(z/\tau_n)|<1$ 的紧子区间，用实部表示得到 (2) 的解析版本。

若 $H_\infty<\infty$，[边界消息稿末节](branch.md)给 $\inf_n\tau_n>0$。此时硬钉平均磁荷也有正常下界，未主张两者之比为一。仅由 $q_n(\infty)$ 和 $\tau_n$ 中任一者能否趋零，就可判定 $H_\infty$ 是否有限。

## 一列稀疏集合读出振幅

另用[扩充振幅极限](limit.md)，记 $A=\lim_{R\to\infty} R^\Delta\sqrt{G(Re_1)}$，以整数 $R$ 读。由于 $a_j\to A$，$H_n/n\to A^2$。故对任意固定正剂量 $u$（含硬钉）和任意固定的正整数 $l$，
$$
   \boxed{\displaystyle
       \sqrt n\,q_n(u),\quad\sqrt n\,\tau_{n,l}
                    \quad\longrightarrow\quad
                       \frac1{\sqrt{2\Gamma_m}\, A}
                            \quad\text{在扩充非负轴上}.}                \tag{3}
$$
特别地，$A=0$ 给正无穷，不要求 $H_n$ 有限。任一稀疏列上，首根为 $1/\sqrt n$ 的正常上下常数倍，等价于全格距、所有正探针的纯幂归一化成立。该试验选站时使用了 $\Delta$。没有证明首根的这两个界。

对固定 $u>0$ 还可只用局部的有场读数。取 $z_n=\lfloor L_n^3\rfloor e_2$，则
$$
      q_n(u)=\frac{E_u\sigma_{z_n}}{N_n G(z_n)}
                                      +O_m(a_n^{-1}L_n^{-c}).
$$
使用[无穷远读数 (2)][charge]，局部非负权的一次范数为一，支撑直径 $\le 2m L_n$，得到该式。$a_n=e^{o(n)}$，故这里乘 $\sqrt n$ 后仍有指数误差。对固定 $n$，$E_u$ 只是在 $D_n$ 改场的无限体积态。

[pick]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
