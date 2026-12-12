# 热压缺口给出的 Gibbs 位置大偏差

令 $\mathscr H_N$ 为原相对 singlet 空间，$H=H_{N,m}$，$m>0,\ \beta>0$ 固定。用 $Z$ 及 $\rho$ 表示普通热迹及其 Gibbs 密度。对位置开集 $\Omega$ 取相同物理域的 Dirichlet 热迹 $Z_\Omega$。设 $\Omega$ 色不变。这里用一次局部化的算符凸性和逐层迭代，不要求完整的压力极限。

## 单支估计

对实色不变 Lipschitz 乘子 $0\le\chi\le1$，要求其乘法把物理形式域送进 $\Omega$ 的 Dirichlet 域。记 $p=\operatorname{Tr}\rho\chi^2$。则
$$
 p\big(\log Z-\log Z_\Omega+\log p\big)
       \le \frac{\beta}{2N}\operatorname{Tr}\rho|\nabla\chi|^2 .
\tag{1}
$$
$p=0$ 时按极限解释。令 $\sigma=\chi\rho\chi$。在 $\sigma$ 的本征基上用 $u\log u$ 凸性。对单位本征向量 $v$，以 $\chi v$ 对 $\rho$ 的谱测度作 Jensen，不足一的质量放在零，得
$$
 S(\sigma)\ge-\operatorname{Tr}\chi^2\rho\log\rho.
$$
各项可按非负的熵级数求和，因 $\|\rho\|\le1$。在 $H$ 的本征基上用乘法法则，
$$
 \operatorname{Tr}\sigma H_\Omega=
     \operatorname{Tr}\rho H\chi^2
       +(2N)^{-1}\operatorname{Tr}\rho|\nabla\chi|^2 .
$$
对 $\sigma/p$ 用局部 Gibbs 原理即可得 (1)。此式右边不含固定的二元熵项。

设 $\log Z-\log Z_\Omega\ge\delta N^2$，$\delta>0$。若有 $0\le f\le1$ 的不变实 Lipschitz 函数，$f=1$ 于 $E$、支撑严格留在 $\Omega$ 内、$|\nabla f|\le K_N$，则
$$
 \operatorname{Tr}\rho\mathbf1_E
 \ \le\ \max\big(e^{-\delta N^2/2},\
                2^{-\lfloor c_{\beta,\delta}N^{3/2}/K_N\rfloor}\big).
\tag{2}
$$
取 $M=\lfloor c_{\beta,\delta}N^{3/2}/K_N\rfloor$，小于一时平凡。作 $M$ 个斜率 $M$ 的折线截断 $\chi_j$，第一个在 $f=1$ 为一、到 $f=1-1/M$ 为零，下一支在上一支非零处为一，最后一支在 $f=0$ 为零。记质量 $p_j$，添 $p_{M+1}=1$。若 $p_j>e^{-\delta N^2/2}$，则 (1) 给 $p_j\le \beta M^2 K_N^2 p_{j+1}/(\delta N^3)\le p_{j+1}/2$。否则直接用该阈值。由此得 (2)。在无界区域只需截断函数正支撑的闭包局部在 $\Omega$ 内，另以递增的全局径向乘子逼近。

## 大特征值的总平方

对任意 $\varepsilon>0$、固定 $m$ 和正紧逆温区间 $I$，存在常数 $R,c>0$，使所有足够大的秩、所有 $\beta\in I$ 有
$$
 \Pr_{\rho}\!\left\{N^{-1}\sum_i
       \operatorname{Tr}X_i^2\mathbf1_{\{|X_i|>2R\}}\ge\varepsilon\right\}
                 \le e^{-c N^2}.
\tag{3}
$$
定义
$$
 T_R(X)=N^{-1/2}\left(\sum_i
        \operatorname{Tr}(|X_i|-R)_+^2\right)^{1/2}.
$$
它是到算符范数球乘积的 HS 距离除以 $\sqrt N$，故 Lipschitz 常数 $N^{-1/2}$。事件内 $T_R\ge\sqrt\varepsilon/2$。置 $\Omega=\{T_R>\sqrt\varepsilon/4\}$。对某个充分大的固定 $R$，必有固定 $\delta>0$ 的压力缺口。否则可取 $R_j\to\infty,\ N_j\to\infty,\ \beta_j\in I$ 及在相应 $\Omega$ 中的近优态，其热压密度误差趋零（对每个 $R_j$ 用上极限选择）。但每个这种态对相应阈值以上的大特征值总平方除以 $N_j$ 的期望至少为 $\varepsilon/16$，与[近优态均方尾](../linear/radius.md#变分与位置尾)矛盾。在两个阈值之间取线性过渡并留正余量，(2) 给 (3)。这里没有声称单个特征值越过 $R$ 的概率也按 $e^{-cN^2}$ 衰减。

## 任意方向的微小簇

给定 $\beta,L$，$L\ge1$。取[移动中心管](moving.md#区域)中 $\max f_a\le\alpha$ 的所有分拆，内集要求 $b(Y)\le L$ 且所有 $|r_a-r_b|\ge2R$。存在足够小的固定 $\alpha$、足够大的固定 $R$，使对每个充分小的固定 $m$，
$$
  \Pr_\rho\{\text{位置在该内集}\}\le e^{-c N^{3/2}}
\tag{4}
$$
对所有充分大秩成立。事实上在放宽的 $\Omega_{\le\alpha}(2L,R)$，由[移动上界 (3)](moving.md#任意微小块分拆)及[正物理下界](../thermal-block.md)可先选 $\mu$，再选 $R,\alpha$，使归一化热迹有固定正缺口。单支函数在每个分拆管内按 $b(Y)$ 和最小间距取乘积截断，要求在 $3L/2$ 或 $3R/2$ 处已为零。不同分拆管不交。法向平直方向 $b$ 为 Lipschitz，底方向沿平行移动时 $|\dot Y|\le\|S_Y\||\dot D|$，中心最小间距在加权度量下 Lipschitz 常数至多二。由管度量的形算符界，转到实际平直空间的梯度范数至多 $C_{L,R}$，与 $N,k$ 均无关。在局部闭包中，内支距离边界有余量，利用酉群紧性和中心的局部有界性可延零。故 (2) 给 (4)。

对任意热压密度近优态，在同样条件下该内集的概率趋零。可按两支 IMS 与分支熵做变分，分支代价至多 $\log 2+O_{\beta,L,R}(1/N)$，乘缺口的质量遂为 $o(N^2)$。也可由 (4) 之外另行用相对熵，但直接用 $o(N^2)$ 与 $e^{-cN^{3/2}}$ 做相对熵比较不足以推出此结论。

## 低温假设的几何后果

若 $a_+=P^+(\infty)>0$，则每个固定 $\alpha<1$，在足够低温由[移动上界 (4)](moving.md#固定比例以下的分拆)有与全上包络的严格缺口。若 $P^+(\beta)\sim C\beta^{-\nu}$、$0<\nu<3$，也有同样结论。后者先固定大 $B$，对 $\beta f_a^{1/3}\le B$ 的项合计用 $O_B(\beta^{-3})$，其他项由
$$
 \sum_a f_a^{2-\nu/3}\le\alpha^{1-\nu/3}.
$$
故所用管压力与全上包络的比值上极限至多 $\alpha^{1-\nu/3}<1$，对 $\nu=9/5$ 是 $\alpha^{2/5}$。两种情况下均只能在逼近全上包络的秩与质量上保证缺口。具体地，对固定 $L,\alpha$ 和这样的固定 $\beta$，先选 $R$ 大和 $m$ 小，沿 $p_N(\beta,m^2)$ 逼近相应固定质量秩上极限的子列使用 (2)，得同型的 $e^{-cN^{3/2}}$ 界。这里没有用假设去确定实际低温幂。
