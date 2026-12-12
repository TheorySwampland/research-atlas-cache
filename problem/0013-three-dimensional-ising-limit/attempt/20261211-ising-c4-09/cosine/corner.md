# 分离倍率下零点积分的角点极限

采用[四角实压稿](area.md)、[接线比较](wire.md)与下文链接的磁投影、盒钉正和条带表示。以下是这些工作稿成立时的候选推导。区分未定标的实角点 $s,t\to\infty$ 与虚角点 $a,b\uparrow1$。

## 最小双线性上盖

先对[四角实压稿](area.md)任意 $F(x)=F(y)=1$ 且 $\Omega<\infty$ 的窗定义
$$
            E_* = \lim_{a,b\uparrow1}E(a,b),\qquad
            L_* =2\Omega-E_*,\qquad d_*=\tanh(E_*/8).
$$
因 $E$ 分别凸且两轴为零，$E(a,b)/(ab)$ 对两坐标均非减，故 $E\le ab E_*$，且 $E_*\le2\Omega$。在[接线比较 (2)](wire.md) 中用 $E_*/2$ 代替 $\Omega$ 作双站模型的实压，边界比较仍成立，内部 Hessian 下界不变。因此
$$
             F(ax+by)\ge1\quad\Longrightarrow\quad
                      \cot(\pi a/2)\cot(\pi b/2)\le d_*
                                 \quad (0<a,b<1).                    \tag{1}
$$
当 $E_*=0$ 时同样由零区结论处理。若实际切线窗满足[严格比较 (1)](strict.md)，则在实参数零点附近、虚高度接近 $(1,1)$ 时模比对数有共同正下界，故 $L_*>0$，有 $d_*<d$。这里改进的是硬接线常数，并未声称 $d_*$ 为最优首根常数。

## 斜向零点积分

对 $0<A\le1$ 有
$$
 \boxed{\quad E(A,A)=2\pi\int_{\mathbb R}
           \sum_{\substack{Z(z,z+q)=0\\0<\Im z<A}}(A-\Im z)\,dq.\quad}   \tag{2}
$$
$A=1$ 时左边指 $E_*$。具体地，只沿对角线取 [联合凸性证明](area.md) 的两份对数模。记 $u=a=b$，$P_\pm=\log|Z(s+\mathrm i u,t\pm\mathrm i u)|$，$H=P_--P_+$。则
$$
 \partial_u^2 H=-(\partial_s+\partial_t)^2H+4\partial_{st}P_-
                            -[(\partial_s+\partial_t)^2+\partial_u^2]P_+ .
$$
最后一项括号内作用于 $P_+$ 时，固定 $q=t-s$，即取 $\log|Z(z,z+q)|$ 在 $z=s+\mathrm i u$ 的 Laplace，得到各零点的 $2\pi$ 倍计数测度。这里每条线函数在实轴为正，不恒零。先直接在三个实变量 $s,t,u$ 上用分布等式，无须限制四变量测度到零测度平面。局部可积性由 $0\le\iint H\le2u^2\Omega$ 和无零分子给出。用[四角实压稿 (5)](area.md) 同一扩大截断，取 $s,t$ 积分，第一项消失，第二项给 $4\Omega$，最后一项测度按单调收敛留下。故 $E(u,u)$ 的二阶导数为相应计数测度对虚部的投影。$E$ 在原点邻域为零，积分两次得 (2)，再单调到一。

## 内外窗与首阶公式

固定单位轴距二点归一的实际切线 $X$，记
$$
 g(r)^2=E[X(0)X(r e_1)],\quad U_r=X(r\,\cdot)/g(r),\quad
                       \epsilon_r=1/g(r).
$$
取内窗 $f$ 为 $B_{1/8}$ 内一枚固定正体积、各边与坐标轴平行的闭长方体的指示，外窗 $y$ 为 $2<|z|<3$ 内非零非负光滑紧支窗，$F_X(y)=1$。用内窗时取 $f_r=f/F_{U_r}(f)$，联合读数为
$$
                 U_r(f_r),\quad X(y).
$$
窗指示可由同一有界盒的光滑有界振幅近似。二点行和及 Wick 上盖给二次范数和各固定阶收敛；特征函数及导数在复紧集上一致收敛。严格 Rayleigh 及远端版本的下盖对同一有界正包络成立，见 [严格 Rayleigh 证明 (2)][ray] 与 [远端稿 (1)][remote]。因此零点单纯以及下文磁响应不抵消的结论仍成立。首根存在亦由方差正、实零性、[严格次二次增长 (5)][ray] 和 Hadamard 分解得到。上述模比较、面积式以及最优宽度所用极限在指示窗下同样有效。

令 $r\downarrow0$ 取到 $U_r\Rightarrow U$ 的子列，$f_0=f/F_U(f)$。写
$$
 A(z)=E e^{zU(f_0)},\quad B(w)=E e^{wX(y)},\quad
 q_1(z)=\frac{\mathcal L_U(e^{zU(f_0)})}{A(z)},\qquad
 q_2(w)=\frac{E[X(0)e^{wX(y)}]}{B(w)} .
$$
第一项用[远端磁泛函 (3)][charge]；第二项是原点磁化的极限读数，下面解释。两函数均奇，首根 $\mathrm i$ 处的留数记 $p_1,p_2$，实轴正端极限记 $C_1,C_2$。则
$$
        0<\kappa_i=\frac{\pi p_i}{2C_i}<1 .
$$
对联合两窗按前文记 $\Omega_r,E_{*,r},L_{*,r},d_{*,r}$。有
$$
 \boxed{\begin{aligned}
 \Omega_r/\epsilon_r&\longrightarrow 4C_1C_2,\\
 E_{*,r}/(2\Omega_r)&\longrightarrow
                     \kappa_1+\kappa_2-\kappa_1\kappa_2,\\
 L_{*,r}/(2\Omega_r)&\longrightarrow
                              (1-\kappa_1)(1-\kappa_2).
 \end{aligned}}                                                      \tag{3}
$$
特别是 $d_{*,r}/\tanh(\Omega_r/4)$ 也趋于第二行常数，严格小于一。

## 磁首项与饱和

用 $A_r,q_{1,r}$ 表示将 $U,f_0$ 换为 $U_r,f_r$ 的同一读数。记 $Z_r$ 为两窗联合实或复配分。由[有号磁投影 (2)][odd] 与[远端磁泛函 (3)][charge]，某个 $\eta>0$ 给
$$
 Z_r(z,w)=A_r(z) B(w)
       +\epsilon_r (A_r q_{1,r})(z)(B q_2)(w)
       +O\left(\epsilon_r r^\eta A_r(\Re z)B(\Re w)\right) .          \tag{4}
$$
括号乘积按整函数取值。说明单位。若外格宽为 $R$，$g_R$ 为原格轴距 $R$ 二点平方根，则内外读数在原格上的乘子分别为 $1/g_{rR}$、$1/g_R$。将 [磁投影 (2)][odd] 的内系数乘 $g_{rR}$，外系数除以 $g_R$，前者收敛到 $\mathcal L_{U_r}$，提到外面的比是 $g_R/g_{rR}\to\epsilon_r$。后者可用原点附近半径 $l$ 的光滑概率窗读数代替，误差 $O(l^\eta)$ 乘外读数一次绝对矩。确实在原格对该概率窗作内端磁投影，因其质量一且单站的远端系数为一，主系数恰好；其一次绝对矩上盖 $C g_{lR}/g_R$，正好消去投影误差的二点平方根比。先传固定 $l$ 再送 $l\downarrow0$，即定义式中的原点读数。原格给定外记录后原点磁化由全正边界单臂上盖，故 $Bq_2$ 是支撑在外窗区的有界线性泛函对指数的作用。两端指数的模恰为实部指数，(4) 在实轴上的相对误差不随实参数增大而丢失。

$q_{1,r},q_2$ 沿实轴非减、有界且奇，见 [磁荷传递][charge]、原点读数的界和 FKG。$q_{1,r}(+\infty)\to C_1$ 使用了盒指示的选择。由 [固定盒钉正 (1)][fixed]，对一个距该盒固定正距的外探针，其实正强度趋于无穷的磁化与钉正结果一致，且对归一切线统一逼近。这里固定平滑外探针虽非有界，按[两区密度比较](../../20261211-tangent-uniqueness/box/posterior.md)，钉正及强场下其一次绝对矩均至多为零场一次绝对矩的固定倍数，故对数密度比的一致逼近可乘该探针后积分。将磁化换成归一远端磁荷时，先固定足够远但有限的探针，再用[远端逼近 (2)][charge]，其中归一指数的一次范数为一，误差与强度无关。故可用一枚固定大强度统一逼近极限。固定强度下的连续性由同一有限远端逼近取得。这里 $F_{U_r}(f)$ 由紧性、简单根及连续性落在正紧集内。将 (4) 用于实轴四角并取对数，奇性给
$$
  \Omega_r=4\epsilon_r q_{1,r}(+\infty) C_2
                      +O(\epsilon_r r^\eta+\epsilon_r^2),
$$
即 (3) 的第一行。特别 $C_i>0$，因为实轴零点的一次导数分别是正窗质量与原点到外窗的二点。

## 条带边界

每个 $q_i$ 在 $0<\Im z<1$ 虚部非负。有限图先用[正虚窗稿 (2)](../tube.md)，再作远端或原点读数传递。由 [01 端条带混合 (1)–(2)][strip] 的证明，
$$
 q_i(z)=\int\tanh\big(\tfrac\pi2(z-u)\big)\,d\mu_i(u),
               \quad \mu_i(\mathbb R)=C_i,\quad
                       \mu_i(\{0\})=\tfrac\pi2 p_i .
$$
实轴上有界、非减和奇性对原点读数同样成立。每个分母的所有零点都在虚轴，且均不与分子抵消，内窗由[远端严格性][remote]，外窗由 [严格 Rayleigh 法向的局部正下界][ray] 先磨光再取原点。因此 $p_i>0$。还有
$$
               \int_{\mathbb R\setminus\{0\}}
                       \Im q_i(t+\mathrm i)\,dt=2 C_i-\pi p_i .    \tag{5}
$$
确实 $\Im\tanh(\tfrac\pi2(t+\mathrm i v))$ 对 $0<v<1$ 是 $\sin(\pi v)/(\cosh(\pi t)+\cos(\pi v))$，积分为 $2v$，$v\uparrow1$ 时为质量二的近似恒等核。离原点的闭紧区间上 $q_i$ 解析延拓到边界，故测度在开集 $\mathbb R\setminus\{0\}$ 的两倍就是该边界密度。若 $\kappa_i=1$，则 $q_i=C_i\tanh(\pi z/2)$，故相应分母的零点恰为全部奇数倍 $\mathrm i$，且单纯。由严格次二次增长和偶性，Hadamard 分解迫使分母为 $\cosh(\pi z/2)$。这与[同窗平方正方差][variance]矛盾。外窗和内盒指示均可用该方差界，后者先光滑逼近。

## 角点的两份相反方向估计

先将 $a,b$ 从下送到一。对实参数 $s,t$ 都非零处，$A(s+\mathrm i),B(t+\mathrm i)$ 都不为零。以角点极限的对数模比作被积函数，在任何离两轴的实紧集上由 (4)，
$$
    H_{1,1;r}(s,t)/\epsilon_r
          \longrightarrow 2\Im q_1(s+\mathrm i)\Im q_2(t+\mathrm i).
$$
因为 $\Re(q_1\bar q_2-q_1 q_2)=2\Im q_1\Im q_2$。对角点极限用 Fatou，再对 $r\downarrow0$ 用 Fatou，均只用非负性，故
$$
           \liminf L_{*,r}/\epsilon_r\ge
                      2(2C_1-\pi p_1)(2C_2-\pi p_2).              \tag{6}
$$
也可先限到离两轴紧集再穷尽，避免在其余点指定边界值。

反向使用 (2)，按 $q$ 分三种根。对任意固定 $q\ne0$，$Z_r(z,z+q)$ 在 $z=\mathrm i$ 及 $z=\mathrm i-q$ 各有一枚邻近根。因为 $A_r(\mathrm i)=B(\mathrm i)=0$ 对每个 $r$ 都精确成立，(4) 和局部解析性给两根分别为
$$
   \mathrm i-\epsilon_r p_1 q_2(q+\mathrm i)+o(\epsilon_r),\qquad
   \mathrm i-q-\epsilon_r p_2 q_1(-q+\mathrm i)+o(\epsilon_r) .
$$
只需在各根邻域除以另一份无零的固定尺度分母，并按 $\epsilon_r$ 换元。由 (5) 及 Fatou，这些根对 $E_{*,r}/\epsilon_r$ 的下极限贡献至少
$$
     2\pi\big[p_1(2C_2-\pi p_2)+p_2(2C_1-\pi p_1)\big].
$$

还需保留 $q=\sqrt{\epsilon_r}\,u$。置 $z=\mathrm i+\sqrt{\epsilon_r}\,v$，将 (4) 除以 $\epsilon_r A_r'(\mathrm i)B'(\mathrm i)$，在复紧集上一致趋于
$$
                         v(v+u)+p_1p_2.
$$
当 $|u|<2\sqrt{p_1p_2}$，负虚部根给 $1-\Im z$ 的首项 $\sqrt{\epsilon_r}\sqrt{p_1p_2-u^2/4}$。代回 (2)，额外下极限至少
$$
       2\pi\int_{-2\sqrt{p_1p_2}}^{2\sqrt{p_1p_2}}
                        \sqrt{p_1p_2-u^2/4}\,du=2\pi^2 p_1p_2 .
$$
严格区分两项时，固定 $q$ 的部分先只在 $|q|\ge\delta>0$ 积分；最后一项先只在有界 $u$ 区间内，充分晚二者不交。随后 $\delta\downarrow0$。

相加得到
$$
          \liminf E_{*,r}/\epsilon_r\ge
                   4\pi(p_1 C_2+p_2 C_1)-2\pi^2 p_1p_2 .           \tag{7}
$$
(6) 与 (7) 的右端之和正好是 $8C_1C_2$，等于 $2\Omega_r/\epsilon_r$ 的极限。因此没有剩余损失，(3) 成立。

[odd]: ../../20261211-tangent-uniqueness/higher/signed.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[ray]: ../../20261211-tangent-uniqueness/field/rayleigh.md
[remote]: ../../20261211-scale-rigidity/zero/remote.md
[fixed]: ../../20261211-tangent-uniqueness/box/fixed.md
[strip]: ../../20261211-c4-01-dilation-order/gauge/strip.md
[variance]: ../../20261211-tangent-uniqueness/rigidity/pair.md
