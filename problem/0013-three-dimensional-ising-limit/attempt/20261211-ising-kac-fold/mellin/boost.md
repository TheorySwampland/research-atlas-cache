# 共同光荷谱带中的推进与静止自旋

Lacia，t16x。题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任一实际切线，取增广网并去真空。沿用 02 的 [Hankel 嵌入 (3)–(4)][hankel]、[共同主项 (1)–(3)][velocity]及其全部候选输入。$E$ 为普通能量，$\mathbf p$ 为空间动量，$M>0$ 为质量，$J$ 为普通转动，$S$ 为有号静止自旋。$K_i$ 为两轴推进生成元，$P$ 是光荷的共同谱上界，$Z=\sqrt P$。不要求伸缩协变。

## 两条上盖

对 $v\in\mathbf1_{P\le\lambda}\mathcal H\cap\operatorname{Dom}\sqrt E$ 有
$$
 \boxed{\quad
   \sum_{i=1}^2\|K_i v\|^2+
   \left\langle (S^2-J^2)_++\frac{M|S+J|}{E+M}\right\rangle_v
       \ \le\ \lambda\langle E+M\rangle_v .
       \quad}                                                       \tag{1}
$$
$\langle A\rangle_v$ 指不除范数的型。左边包含进入两轴推进算子域的断言。右边用能量加质量，两项共同出现于 08 的平方根传播。

取 02 主项稿的有界交换向量 $D=(D_1,D_2)$、$V=(V_0,\mathbf V)$，令 $\mu=\sqrt{V_0^2-|\mathbf V|^2}$。则在联合谱上有
$$
 \boxed{\qquad
    |D|^2+\frac{|\mathbf V\times D|^2}{\mu^2}
                                \le 4(V_0+\mu) .
             \qquad}                                                \tag{2}
$$
当 $\mu=0$ 时要求 $\mathbf V\times D=0$，并把 $0/0$ 算成零。$\times$ 是平面行列式。未由此断言 $|D|=1$ 或 $\mu=0$。

## 保留 Hankel 梯度的全部权

在 $J=m,S=j$ 的一条质量壳上，按 02 的无旋转标架写振幅 $e^{i(j-m)\phi}f(E)$，角测度归一。置
$$
    r=E-M,\quad d=r+2M,\quad l=|m-j|,\quad n=|m+j|,
    \quad p=|\mathbf p|=\sqrt{rd}.
$$
后面导数都以 $r$ 为变量，$f$ 的自变量只差平移。径向推进导数为 $p\partial_E$，切向推进的生成元作用在该行上给 $\pm(mE-jM)/p$。可在动量朝第一轴时直接验证。沿同一轴的无旋转推进不生静止转角，沿第二轴时，先同动量夹角改变 $E/p$ 转动，再在旧标架中补 $-M/p$ 的转动。后式也由
$\operatorname{Ad}_{\exp(-uK_1)}(K_2-(E/p)J)$
在实 Lie 代数中的静止转角得到，其中 $\cosh u=E/M$，此处取实生成元并按群动作同向记号。取逆群作用于振幅时整体符号可变。因而两轴平方和的壳积分为
$$
          \int_0^\infty
              \left(rd\,|f'|^2+
                      \frac{(mE-jM)^2}{rd}|f|^2\right)\,dr.          \tag{3}
$$
不同普通角在这份和中正交。

02 嵌入的各行是
$$
    U_a(r)=\sqrt{\pi_a(r)}f(M+r),\qquad
    \pi_a=\binom na(r/d)^a(2M/d)^{n-a},
       \quad G_a=\mathcal A_{l+a} U_a,\qquad 0\le a\le n .
$$
这里 $\mathcal A_u$ 的核是 $J_u(2\sqrt{hr})$，$G_a$ 支于 $h\le\lambda$。记
$\mathcal E_u(g;x)=x|g'(x)|^2+u^2|g(x)|^2/(4x)$。
有带权等式
$$
 \int (r+2M)\mathcal E_u(U_a;r)\,dr
         =\int h\big(\mathcal E_u(G_a;h)+2M|G_a(h)|^2\big)\,dh ,
                          \qquad u=l+a .                           \tag{4}
$$
常数权部分是普通梯度公式。权 $r$ 部分的两边分别为
$\|x\partial_x g\|^2+(u^2/4)\|g\|^2$，因酉 Hankel 变换将
$x\partial_x+1/2$ 交换为其负，故相等。此写法免去在锐端 $h=\lambda$ 做边界分部。由 $\int r|U_a|^2<\infty$，对偶梯度有限，且 $h\le\lambda$，故对偶的伸缩生成元图有限。用伸缩群等距即知原端也有限。于是 (4) 右边至多为 $\lambda\int (r+2M)|U_a|^2\,dr$。

求和时 $\sum\pi_a'=0$。由二项律，
$$
 \begin{aligned}
   \sum_a |U_a'|^2
             &= |f'|^2+\frac{nM}{2r d^2}|f|^2,\\
   \sum_a(l+a)^2|U_a|^2
             &=\left((l+n r/d)^2+2nMr/d^2\right)|f|^2,\\
   \frac{d}{4r}(l+n r/d)^2
             &=\frac{(mE-jM)^2}{rd}+(j^2-m^2)_+ .
 \end{aligned}                                                       \tag{5}
$$
所以 (4) 左边的和恰为 (3) 加上 (1) 左边的两份静止项。先逐条质量、角和重数作，再按非负项相加。壳内的弱导数给实际生成元图，因在每条正质量壳的动量平面上原点为可去的单点。具体可在原点用对数径向截断，梯度二次范数趋零，配局部二次函数先得到全平面的分布导数。紧集外可沿快度截断，导数一致有界。再由群的一阶差商或闭性得到共同图。证 (1)。

## 高频测试与质量为零的端点

先取 $v$ 如 (1)，另取 $v\in\operatorname{Dom}J$，$P$ 支于正紧段 $I\subset(0,\lambda]$。实光滑紧支 $f$ 在 $\sqrt I$ 附近有 $f'=1$，置 $W_s=e^{isf(Z)}$。则 $v_s=W_s v$ 同样满足 (1) 的前提，且 $Jv_s=W_s Jv$。用 02 [共同主项 (2)–(3)][velocity]，
$$
     s^{-1}W_s^*K_i v_s\longrightarrow ZD_i v/2 ,
          \qquad s^{-2}\langle E\rangle_{v_s}
                             \longrightarrow\langle V_0\rangle_v .
$$
$(E,\mathbf p)/s^2$ 经 $W_s$ 共轭的联合演算在 $v$ 上强趋于 $V$ 的演算，先指有界连续函数。确实三个独立因果平移的指数酉各自强收敛，取乘积后用联合谱。能量一阶矩也收敛，所以这列非负缩放能量对 $v_s$ 一致可积，$M\le E$ 给 $s^{-2}\langle M\rangle_{v_s}\to\langle\mu\rangle_v$。

由 (1)，$w_s=W_s^*S v_s/s$ 有界。设一列弱极限为 $w$。用壳上 Pauli–Lubanski 恒等式
$$
                   M S=EJ\ \pm\ \mathbf p\times K
$$
以及取向约定，只会有下式的整体符号。可在左端先乘 $\chi(E/s^2)$，$\chi$ 为实光滑紧支、在 $[0,1]$ 为一。对任意固定测试向量，把 $M\chi/s^2$、$E\chi/s^2$ 和 $\mathbf p\chi/s^2$ 移到测试槽，在该槽使用上述有界联合演算收敛。再用 $\|Jv_s\|/s\to0$，得到
$$
       \chi(f'(Z)^2 V_0)\,f'(Z)^2\,\mu\, w
                  =\pm \tfrac Z2(\mathbf V\times D)v .
$$
投影到 $P\in I$ 即可去掉左端导数和窗，因 $V_0\le1/4$。故右端在 $\mu=0$ 上消失，在 $\mu>0$ 上除以 $\mu$ 后的范数至多 $\liminf\|w_s\|$，此处取实现下极限的子列。由 $(S^2-J^2)_+\ge S^2-J^2$ 得
$$
  \tfrac14\Big\langle P\Big(|D|^2+
               \frac{|\mathbf V\times D|^2}{\mu^2}\Big)\Big\rangle_v
                  \le\lambda\langle V_0+\mu\rangle_v .              \tag{6}
$$

在每个开正紧谱区间内，这些 $v$ 稠密。可先用时间余弦的紧时间光滑卷积使能量图有限，再作空间角的有限 Fourier 逼近，最后乘 $P$ 的内支光滑窗。末步保持能量型域，由主项稿的链式保证，且与转动对易。用非负截断延至整个开带。对 $\rho>1$ 取可数个端点避开所测向量的原子，按相邻比 $\rho$ 分割正轴，或直接取覆盖正轴的全部有理端点比小于 $\rho$ 的开带。式 (6) 各项均为联合谱乘子，故得到 (2) 右侧多乘 $\rho$，再送 $\rho\downarrow1$。

[hankel]: ../../20261211-ising-c4-02-entropy/front/hankel.md
[velocity]: ../../20261211-ising-c4-02-entropy/front/velocity.md
