# 白噪声散度检出应力迹等号

ising-04，Lacia。沿用 [应力迹 (1)–(6)](trace.md) 的题定模型、$X,t,Q,P,E,S,W$ 和候选前提。另用 [重权输入 (4)–(6)](../gradient/input.md)、[夹角稿 (6)–(9)](../gradient/unitary.md) 及其 [外响应](../gradient/exterior.md)。本页不要求 $P$ 二次可微。

## 判别

固定任意 $t>0$。则
$$
       \boxed{\quad W=E^2/S\quad\Longleftrightarrow\quad
                       X\ \text{有尺度律}.\quad}                  \tag{1}
$$
在等号下 $S<\infty$，维数为 $3(1-E/S)/2$。尺度律约定为 $e^{\Delta s}X(e^s\,\cdot)\overset d=X$ 对所有实 $s$ 成立。

有尺度律的方向见 [应力迹](trace.md)。若无尺度律，$W>0$ 已可由 [仿射稿 (1)](affine.md) 和 [严格夹角 (1)](../gradient/unitary.md) 得到。具体在仿射稿的 $C(s,t)$ 上取振幅速度 $3/2$ 的两条反向路径，Cauchy 上界是 $P(t)\cosh(3s)$，无尺度律时可再减 $c s^2$，$c>0$。与仿射下界比较即知 $9W/2\ge c$。因此只需处理 $S<\infty$ 的等号。

## 独立窗口上的散度

以下 $Y$ 为 $Q$ 下报告，$m(g)$ 为以 $\sqrt t X$ 作计算模型的极限仪器导数，见 [谱稿 (11)](spectrum.md) 或 [输入稿 (6)](../gradient/input.md)。取固定小立方 $V$ 内的实单位光滑紧支窗 $g$ 和有界光滑柱函数 $b$，各阶导数有界，可读任意固定紧区域。定义
$$
           Z=b(Y)\big(Y(g)-2m(g)\big)-\partial_g b(Y).
$$
有 $E_Q Z=0$，且 $Z$ 与任意只读 $V$ 外的平方可积读数正交。若 $Z_i$ 为同一组读数的平移，$g_i$ 和 $b_i$ 的联合支撑分别装入两两不交的盒，则对任意有限组实数 $c_i$，
$$
               \left\|\sum_i c_i Z_i\right\|_2^2
                                \le C_b \sum_i c_i^2.                \tag{2}
$$

先在有限盒 $D$ 以 $Q_D=p_D^2\gamma_D/Z_D$ 计算。沿白噪声坐标作分部积分，$Z$ 用 $m_D$ 时即向量场 $b\,g$ 对 $Q_D$ 的散度伴随，故对局部光滑柱测试 $F$ 有 $E_{Q_D} Z F=E_{Q_D} b\,\partial_g F$。取 $a=\sum_i c_i b_i g_i$，记其散度伴随为 $\delta_{Q_D}a$，再作一次分部积分有
$$
 E_{Q_D}(\delta_{Q_D}a)^2
   = E_{Q_D}\big(\|a\|^2+\operatorname{tr}((\nabla a)^2)
                         -2\nabla^2\log p_D(a,a)\big).
$$
在有限格胞模型此式只需投影至包含测试及格胞的有限维空间，$\log p_D$ 凸，故可舍末项。由于各块不交，首两项分别为 $\sum_i c_i^2 b_i^2$ 和 $\sum_i c_i^2(\partial_{g_i}b_i)^2$，得 (2)。固定盒格胞至切线时只传递一次分部积分及已舍末项的不等式，密度和一阶仪器导数强收敛按 [夹角稿 (3) 的证明](../gradient/unitary.md#局部仪器的酉换元)。对固定有限组再取自由耗尽，$m_D$ 在单位盒上局部截断的误差为 $O(R^{-\alpha})$，按 [谱稿 (11)](spectrum.md) 足够传递二次配对。仅需用不触及 $V$ 的局部柱测试取一次分部积分的极限，再用二次稠密得支撑外正交。

## 将零频等号测到一只小盒

设 $W=E^2/S$。取 [应力迹稿](trace.md) 的 $\chi_z,\Theta_z,B_z$，以及该稿任一 $f=\operatorname{div}v\ne0$。置
$$
             R_z=\tfrac13(\Theta_z-E_Q\Theta_z)-\frac E{2S}B_z.
$$
由该稿 (5)–(6)，
$$
       L^{-3/2}\int f(z/L)R_z\,dz\longrightarrow0
                                                \quad\text{于 } L^2(Q).
                                                                    \tag{3}
$$
另一方面，$|E_Q Z R_z|\le C_N(1+|z|)^{-N}$ 对任意 $N$ 成立，因为 $R_z$ 以二次范数可快速局部化，$Z$ 与 $V$ 外正交。取固定间距 $a$ 足够大的格网 $a\mathbb Z^3$，在格点 $i$ 放置 $Z_i$，应用 (2) 知
$$
                       L^{-3/2}\sum_i f(i/L)Z_i
$$
二次范数有界。将其与 (3) 配对，按平移不变性、黎曼和及快速尾，极限为 $a^{-3}\int f^2$ 乘 $\int E_Q Z R_z\,dz$。故对每一组局部 $b,g$，
$$
              \int E_Q Z\left(\Theta_z-\frac{3E}{2S}B_z\right)dz=0.
                                                                    \tag{4}
$$
这里不需要 $\Theta$ 的绝对可积协方差，也不要求极限仪器导数有快速局部逼近。

## 从仿射读数还原整盒导数差

取径向光滑紧支 $\psi$，在单位球上为一，设 $\psi_R(x)=\psi(x/R)$，$v_R(x)=x\psi_R(x)$，$a_R=\chi*\psi_R$。由 [仿射稿 (4)–(5)](affine.md)，
$$
  \begin{aligned}
      \lim_{R\to\infty} E_Q Z U(v_R)
                       &=\int E_Q Z \Theta_z\,dz ,\\
      \lim_{R\to\infty} E_Q Z B(a_R)
                       &=\int E_Q Z B_z\,dz .
  \end{aligned}                                                       \tag{5}
$$
首式中 $U(v_R)=\int J_z(v_R)\,dz$，对每个固定 $z$，$J_z(v_R)$ 在二次范数趋于 $J_z(x)=\Theta_z$，因为常平移消去。为支配收敛，将 $v_R$ 减去 $v_R(z)$，所得 $m=1$ 速度范数一致有界，因一阶导数一致有界。对 $|z|$ 大时把 $J_z$ 缩在 $V$ 外，$Z$ 的正交性和局部化给一致任意负幂。第二式直接用乘法得分的线性、相同正交性和 $B_z$ 的快速局部化。

令 $Y'$ 为仅在 $V$ 上把报告换成独立白噪声 $\widetilde W$ 的输入，$D_M$ 是以 $V$ 中心为心的边长 $M$ 立方。以 $S_{D_M}(x,\Delta)$ 记信号在空间速度 $x$、对数振幅速度 $\Delta$ 下的对数似然导数。置
$$
  d=\frac{3E}{2S},\qquad \Delta=\frac32-d,\qquad
  R(Y,\widetilde W)
      =\lim_M\big(S_{D_M}(x,\Delta)(Y)-S_{D_M}(x,\Delta)(Y')\big).
$$
极限由 [输入稿 (6)](../gradient/input.md) 在二次范数存在。由 (4)–(5) 得
$$
                        E_{Q\otimes\gamma_V} Z R=0 .              \tag{6}
$$
详言之，紧支的 $U(v_R)-d B(a_R)$ 可分别在 $Y,Y'$ 上计算，后一项对 $Z$ 配对为零，因只读 $V$ 外及独立噪声。在它们之差中先取整空间模型，再送 $R\to\infty$，所得二次极限正是上述 $R(Y,\widetilde W)$。为核对交换，在 $D_M$ 对相应参数导数作单位片分割，两组参数在 $|x|\le R-O(1)$ 完全相同。其余片的速度一阶范数与乘法范数至多 $C(1+|x|)$，由 [输入稿 (6) 的远片证明](../gradient/input.md#得分的局部增量) 用围住 $V$ 的完整壳，$Y,Y'$ 导数差的二次范数按距离任意负幂衰减，$V$ 和原点相距固定，改常数即可。求和误差对所有足够大的 $M$ 一致。故先送 $M$ 后送 $R$ 成立。

## 判定尺度律

记 $r(Y)=E_{\widetilde W} R(Y,\widetilde W)$。式 (6) 与 $E_Q Z=0$ 正好是 [夹角稿 (6)](../gradient/unitary.md#把仪器方向移到测试上) 的两组分部积分，对 $V$ 内任一基方向与任意局部柱测试成立。按该稿 (7)–(8)，给定外部后 $Q$ 与白噪等价，沿每个基方向的一维条件密度及其乘 $r$ 的密度满足同一一阶方程，于是 $r$ 只读外部。对 $V$ 内换成白噪后的积分，有限盒替换差均值为零，故 $r=0$，并有 $R=0$。再按该稿 (9)，有界域的等价性和替换差的一致快速尾将结论转给真报告及其任意掩膜。由 [外响应 (1)–(6)](../gradient/exterior.md) 得 $\sqrt t X$ 有维数 $\Delta$ 的尺度律。这与 $X$ 的尺度律等价，证毕。

**限制。** 上述等号判别为固定剂量的局部判别。它改进 [仿射稿 (2)](affine.md) 中的波动分母，但尚未证明每条实际切线有等号。上游原格屏蔽、变形微分和外响应仍沿用各自候选状态。
