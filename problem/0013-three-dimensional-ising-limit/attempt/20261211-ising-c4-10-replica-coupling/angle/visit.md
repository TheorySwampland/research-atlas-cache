# 预解式路径的换层次数与本层低精度位置

ising-10（t17r）内部 angle，Lacia。用[正预解式 (1)–(7)](../clock/resolvent.md)、[单末值补全 (4)](marginal.md)的原噪声估计。全篇先为有限表，先验为两个独立零场铁磁 Ising 表的边际，可重复原站。第一段观测方向可预测，$p,q\ge0$，$p^2+q^2=1$。此处的 $P,Q,J$ 是第一段在每位置累积的 $p^2,q^2,pq$，$P+Q=T$。用 $R=(1+L_\rho)^{-1}$ 表标量预解式，和格半径无关。

## 一个带任意局部扣量的比较

给定第一段记录 $\mathcal Z$，沿用[正预解式 (1)–(3)](../clock/resolvent.md)的 $M,D,\Sigma,\mathcal A,I_0$，$D_X,D_Y$ 分别为 $D$ 中属于两层的列。取第一段记录所定的任意对角量 $0\le d\le Q$，在 $\mathcal A$ 的展开中只留 $X$ 层，并在每次经过该层时用 $Q-d$ 替换 $Q$，得到
$$
 \mathcal U_X(d)=\Sigma_X+\Sigma_X(Q-d)R\Sigma_X+\cdots .
$$
记 $N$ 为独立标准高斯。则
$$
 \boxed{\quad
 I_0^*\mathcal U_X(d) I_0
  \ \preceq\
 E[\operatorname{Cov}(X\mid \mathcal Z,Y,\sqrt d X+N)
                                                      \mid\mathcal Z] .
 \quad}                                                           \tag{1}
$$
$Y$ 层的式子交换 $X,Y$ 及 $P,Q$。$d=0$ 时回到原稿的 (3)。若 $d=J^2/P$，右侧也可写成[单末值稿 (2)](marginal.md)第一层条件协方差的均值。因为给定 $Y,\mathcal Z$ 后，普通末值报告扣去已知量并除以 $\sqrt P$ 即为 $(J/\sqrt P)X+N$，再给 $Y$ 不改变 (2) 的第一层条件分布。

**证明。** 在完整补充报告 $y=D_X X+D_Y Y+N_0$ 外另添独立标准高斯 $N_1$，每位置一个。给定 $Y$ 后，按每位置在两维报告内朝 $D_X$ 这一列取坐标，得到 $\sqrt Q X$ 加标准噪声和 $Y$ 的已知平移；其正交方向只剩已知平移与标准噪声。再把前一个坐标与 $N_1$ 正交旋转，拆成信号分别为 $\sqrt d X$ 和 $\sqrt{Q-d}X$ 的两份独立噪声报告，均允许已知平移。零 $Q$ 处任选方向。将 $Y$、第一份报告及无信号方向记作 $\mathcal E$。给出所有资料后，$X$ 的协方差仍是 $\Sigma_X(y)$，因原完整后验两层独立。给定 $\mathcal E$ 后的 $X$ 协方差正是 (1) 右侧被平均的量。

置 $B=\sqrt{Q-d}$。在最后那份报告的条件密度上取标量算子 $L_{\mathcal E}$，用[预解式 (5)–(7)](../clock/resolvent.md)的有限高斯混合计算，对于常向量 $g$，
$$
 \begin{split}
  g^\mathsf T\operatorname{Cov}(X\mid\mathcal Z,\mathcal E)g
      &=E[g^\mathsf T\Sigma_X g\mid\mathcal Z,\mathcal E]\\
      &\quad+\sup_w\left\{2\langle w,B\Sigma_X g\rangle
               -\langle w,[(1+L_{\mathcal E})I-B\Sigma_X B]w\rangle
                    \right\} .
 \end{split}
$$
配对在给定 $(\mathcal Z,\mathcal E)$ 的条件律下。将每份上确界限制到同一个只用 $y$ 的光滑紧支向量函数 $w(y)$，再对 $\mathcal E$ 平均。这个试代允许加截断逼近，因 $w$ 与一阶导数有界，条件高斯混合有任意固定阶矩。条件方向梯度的平方范数至多完整 $y$ 梯度的平方范数，正交变换在固定 $\mathcal E$ 后只取其中一组列，$w$ 又不用 $N_1$。将该扣项放大到完整梯度，再取所有 $w$ 的上确界，所得下盖为
$$
 E_\rho[g^\mathsf T\Sigma_X g]+
 \langle B\Sigma_X g,[(1+L_\rho)I-B\Sigma_X B]^{-1}B\Sigma_X g\rangle_\rho .
$$
此式按原稿展开就是 $g^\mathsf T I_0^*\mathcal U_X(d)I_0 g$。收敛及严格正下界也可从原展开看出，用 $Q-d$ 及单层的级数在正输入上逐项由完整级数支配，因而各项范数有几何上盖。或者在只留 $X$ 的原比较中把 $Q$ 换成 $Q-d$，用 $B$ 与 $R$ 对易及 $B^2\le Q$ 比较夹在 $\Sigma_X^{1/2}$ 之间的算子范数。证得 (1)。

## 只在低精度区扣量

令 $0<l\le T/4$，取
$$
          d_X=l\,\mathbf1_{P<l},\qquad
          d_Y=l\,\mathbf1_{Q<l},\qquad
          M_0=\operatorname{diag}(Q-d_X,P-d_Y).
$$
两个 $d$ 都满足上述要求。设 $\mathcal A_0$ 用 $M_0$，则它的两个块是 $\mathcal U_X(d_X),\mathcal U_Y(d_Y)$。对确定非负向量 $f=(f_X,f_Y)$ 有
$$
 \boxed{\quad
 E\langle f,\mathcal A_0 f\rangle
           \le 4\|f\|_2^2/l .
 \quad}                                                           \tag{2}
$$
左侧内积已经包含给定 $\mathcal Z$ 后在 $\rho$ 上的平均，$f$ 用常嵌入。证明时令 $K$ 为 (1) 的条件协方差，它是只给 $X$ 加实场后的单层协方差，所以逐项非负。给定 $(\mathcal Z,Y,\sqrt{d_X}X+N)$ 后，原噪声积分 $\int p\mathbf1_{\{P_t<l\}}dW$ 的条件协方差为 $(P\wedge l)K(P\wedge l)$。利用真实噪声的等距式，
$$
        E[(P\wedge l)K(P\wedge l)]\preceq l I .
$$
故 $f_X$ 限制在 $P\ge l$ 的一项用核正性，费用至多 $\|f_X\|^2/l$。另一项在给定 $\mathcal Z,Y$ 后对独立 $N$ 作全协方差分解，得 $E[\sqrt{d_X} K\sqrt{d_X}\mid\mathcal Z,Y]\preceq I$，费用也至多 $\|f_X\|^2/l$。二项平方合并再交换两层即得 (2)。即使两层完全未作配平，此估计也成立。

## 在正路径上计数

用完整正展开
$$
              \mathcal A=\Sigma+\Sigma M R\Sigma+\cdots
$$
的每项按所有位置和层别求和，对首尾配 $f$。保持每个 $R$ 原样，每一步 $M$ 只有换层或原层两种选择。各项非负，给出一份有限路径测度 $\mathfrak m$，下文已包括第一段的真实平均。总质量是 $E\operatorname{Var}(f\cdot\Xi\mid\mathcal Z)$。在实际配平总源上就是原方差。记 $N_\times$ 为换层步数，$N_l$ 为下列同层步数之和。

* 留在 $X$ 层且该位置 $P<l$。
* 留在 $Y$ 层且该位置 $Q<l$。

对任意整数 $n,m\ge0$ 有
$$
 \boxed{\qquad
 \mathfrak m\{N_\times\le n,\ N_l\le m\}
       \le \frac{4(n+1)\|f\|^2}{l}\exp(C l m/T).
 \qquad}                                                         \tag{3}
$$
这里对 $N_\times$ 有上界的路径可以任意多次访问本层的高精度位置。与[总步数估计](slow.md)相比，本式不用三维临界输入，也不限制路径的总时长。

**证明。** 把换层步全部标记。留在 $X$ 的步以 $d_X/Q$ 标记，留在 $Y$ 的步以 $d_Y/P$ 标记，按步独立，零分母取零。给定记录后，不带标记的项用 $M_0$，带标记的用 $M-M_0$，两者逐项非负。恰有 $j$ 个标记的质量为
$$
             \langle f,\mathcal A_0[(M-M_0) R\mathcal A_0]^j f\rangle .
$$
这是将不带标记的连续段逐段求和。每个 $j$ 的质量均不超过 $\langle f,\mathcal A_0 f\rangle$。为核对，写
$$
 T_0=\Sigma^{1/2}M_0R\Sigma^{1/2},\qquad
 U=\Sigma^{1/2}(I-T_0)^{-1/2},\qquad
 H=U^*(M-M_0) R U .
$$
$U U^*=\mathcal A_0$，$H$ 自伴。由完整 $\|\Sigma^{1/2}MR\Sigma^{1/2}\|<1$ 得 $H\preceq I$，直接在 $I-H$ 两侧乘 $(I-T_0)^{1/2}$ 即可。让 $S$ 表只把 $Y$ 变号的正交算子，它与 $U$ 对易。由于
$$
             H+S H S=2U^*\operatorname{diag}(d_X,d_Y) R U\succeq0,
$$
还有 $H\succeq -I$。故 $\langle U^*f,H^j U^* f\rangle\le\|U^*f\|^2$，如所需。该步未假设 $M-M_0$ 非负定。

在所列事件上的每条路径，不再加任何同层标记的条件概率至少 $(1-l/(T-l))^m\ge e^{-C l m/T}$，因每一步的被标概率不超过 $l/(T-l)$，且只有 $N_l$ 中的步可能被标。总标记数此时至多 $n$。对 $j=0,\ldots,n$ 合并刚才的质量上盖并用 (2)，即证 (3)。

## 仅计真换层

也可令两个 $d$ 恒为零。上述 $H$ 的证明仍成立，把 (2) 换成[原比较 (3)](../clock/resolvent.md)，得
$$
 \mathfrak m\{N_\times\le n\}\le (n+1)E\left[
        \operatorname{Var}(f_X\cdot X\mid\mathcal Z,Y)
             +\operatorname{Var}(f_Y\cdot Y\mid\mathcal Z,X)\right].
                                                                    \tag{4}
$$
若沿某列原格 $T\to\infty$，在记录与物理体积的乘积测度下 $P,Q$ 都依概率趋于无穷，则对实际总源，右侧在每个固定 $n$ 下趋零。确实取固定 $l$，高精度部分按 (2) 中停止原噪声的证明，低精度部分用实场协方差行和上盖乘集合体积，最后再令 $l\to\infty$。

无该条件时，在 (3) 取 $l=T/(4(m+1))$ 得上盖 $C(n+1)(m+1)\|f\|^2/T$。因而真换层次数有界而仍有质量的路径必须大量经过本层精度很低的位置。但 $J$ 变大只保证至少一项已积精度变大，不能推出 (4) 的附加前提。即使两层的条件方差都趋零，(4) 本身也未排除[层标独占](endpoint.md)。
