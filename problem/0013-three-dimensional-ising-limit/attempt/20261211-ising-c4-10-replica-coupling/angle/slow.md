# 条件补全中宏观磁化的慢谱

取[原格配平试验](../clock/window.md)在固定时刻 $T$ 的任意方向版本，沿用[补全预解式](../clock/resolvent.md)和[空间能量恒等式](hodge.md)记号，$C_\delta$ 取后一稿的正则化。只要求原方向可预测、两分量异号且平方和为一。下文还用 t13s [错配屏蔽 (1)–(3)](../../20261211-tangent-uniqueness/box/mismatch.md)、[实场比较](../../20261211-tangent-uniqueness/box/posterior.md)和全尺度磁幂。所有结论沿用候选前提。

## 结论

$D_0=[0,1)^3$ 为物理域，$D=\sqrt M$ 仍指预解式中的矩阵。令 $f_{i,e}=\sqrt v$ 为两层单位密度源，$v=S^{-3}$，$S=kR$。取
$$
   1\le T\le c\min(R^3/u_R^2,S^3/u_S^2),\qquad
   1<\kappa<\frac{2}{3-2a},\qquad \delta=T^{-\kappa},
$$
$a>1/2$ 为滑动下指数。$\mathcal Z$ 为原记录，$y$ 为给定 $\mathcal Z$ 后的补充报告，$L$ 为其条件标量生成元，$m_f=E[f\cdot\Xi\mid y,\mathcal Z]$。存在 $\nu>0$，使得
$$
 \boxed{\qquad
     E[f^{\mathsf T}C_\delta f]\ \le\ C_\kappa T^{-\nu}.
 \qquad}                                                           \tag{1}
$$
期望按真实原记录取，常数可依赖 $\kappa$，不依赖 $R,k$。由[空间能量 (2)](hodge.md)，对任一满足 $|g_i|\le C f_i$ 的源，包括给定 $\mathcal Z$ 后选取的源，
$$
 E\left[
   E_\rho\,g^{\mathsf T}\Sigma g+
     \left\langle\bar m_g,\frac L{L+T^{-\kappa}}\bar m_g\right\rangle
                                          \right]\le C'_\kappa T^{-\nu}.
                                                                    \tag{2}
$$
一切这种源共用同一随机上盖 $C^2 f^{\mathsf T}C_\delta f$，由逐项正性。因而这些宏观读数的中心化条件均值，投到 $L\ge T^{-\kappa}$ 的谱上，平均平方范数趋零。对配平时钟和总源 $f$，$E[f^{\mathsf T}C f]=E F^2\asymp1$，故此处的慢谱有真实质量。

## 普通后验的空间尾

给定 $y,\mathcal Z$ 后，完整实场 $B+Dy$ 的**无条件律**就是两层原格的独立普通报告，见[正交补全 (2)、(7)](../clock/completion.md)。每层合并同站后精度为 $T$。不在条件于 $\mathcal Z$ 后声称同一性质。对原格边长 $N=R$ 或 $S$ 的一层，令
$$
            L_{e,r}=u_N g_{1\vee\lfloor Nr\rfloor},\qquad
           T r_e^3 L_{e,r_e}^2\asymp1,\qquad r_e\ge 1/N .
$$
按二幂格胞宽度选择，$T$ 上界的常数事先选小。由 $L_{e,r}\ge c r^{-a}$，
$$
                        r_e\le C T^{-1/(3-2a)}.
$$
取充分小的 $\sigma>0$，$\ell_e=T^\sigma r_e$，$\ell_*=\max_e\ell_e$。以下只对充分大 $T$ 作估计，小 $T$ 用 $C_\delta\le C$ 及先验即可。

$\Sigma$ 在每层的矩阵项写成 $v K^e_{ij}$，$K^e$ 用原物理密度，按原胞取整。若 $i$ 在离 $D_0$ 壁至少 $c_1\ell_e$ 的内部，$j$ 距 $i$ 至少 $\ell_e$，则对任意 $p<\infty$ 有
$$
                      E K^e_{ij}\le C_{p,c_1}
                                L_{e,\ell_e}^2 T^{-p}.             \tag{3}
$$
距离可按细胞中心计算。在实际两层各自的原格上 $\ell_e\ge T^\sigma/N$，取整不改变所需分离。证明时在 $i$ 周围取半径为小固定倍 $\ell_e$ 的两道壁，中间有同阶完整壳且含在 $D_0$ 内。在 $i,j$ 各自周围取两枚离壳正距的同阶小盒，条件于其余站。两处条件均值各只读自身小盒外邻，振幅至多 $C_{c_1} L_{e,\ell_e}$，由任意共同场的外壁差比较和接线臂。第二枚小盒可越出 $D_0$，无报告处实场为零。两盒不邻接，故目标协方差是两份条件均值的协方差。由壳的两端对数交叉比，内外记录的联合密度与边际乘积之差至多该交叉比的常数倍，因它本身有固定上盖。按[错配屏蔽 (3)](../../20261211-tangent-uniqueness/box/mismatch.md)对壳报告平均，尺度比可比于 $T^\sigma$，在当地真实信号下该稿 (2) 成立，壳外场任意，故有 (3)。

取 $\Sigma^{\rm far}$ 为只保留各自距离至少 $\ell_e$ 且至少一端离壁 $\ell_*$ 以上的项。由撤场上盖 $K^e_{ij}\le C L_{e,\ell_e}^2$ 和 (3)，
$$
        E\|\Sigma^{\rm far}\|_{\rm HS}^2
            = E\sum_{ij}|\Sigma^{\rm far}_{ij}|^2\le C_p T^{-p}
                       \qquad\text{对每个固定 }p .                 \tag{4}
$$
使用 $r_e\ge c T^{-1/(3-2b)}$ 和 $L_{e,\ell_e}\le C\ell_e^{-b}$ 吸收固定幂，$b<3/4$ 为滑动上指数。每一对细胞计 $v^2$，重复粗站不增加代价。以上舍弃靠壁的远对仅是预备在空间乘数下使用。

## 空间差的上盖

令 $\chi$ 在单位盒上 Lipschitz，两层均在细胞中心取值，$|\chi|\le1$，距壁小于 $\ell_*$ 时为零。则
$$
   E\mathscr D_\delta(\chi)
   \le C\,{\rm Lip}(\chi)^2\,
          T^{-2/(3-2a)+\kappa+(5-2a)\sigma}+C_p T^{-p}.             \tag{5}
$$
长距离项用[空间能量 (3)、(6)](hodge.md)及 (4) 的 Cauchy 上盖，因 $h=f+D w$ 的四阶范数仅损失 $T$ 的固定幂。短距离项逐行确定地估计，
$$
    \sup_{i}\sum_{j:\, |x_i-x_j|\le\ell_e}
             v |x_i-x_j|^2 K^e_{ij}
      \le C\ell_e^5 L_{e,\ell_e}^2
      \le C T^{-1} r_e^2 T^{(5-2a)\sigma}.
$$
首式由原二点行和与粗格重复坐标的总体积，次式用滑动下幂及 $r_e$ 的选择。对称性与 $2|h_i h_j|\le h_i^2+h_j^2$ 把此上盖乘 $E|h|_2^2\le C T/\delta$，得到 (5)。没有把真实报告的长距离小概率直接当作乘了未知权后的概率。

## 由空间差推出总质量

先取 $\sigma$ 使 (5) 的时间幂严格为负，记其绝对值为 $\omega>0$。令 $d=T^{-\eta}$，$\eta>0$ 充分小，使 $d\gg\ell_*$ 且 $4\eta<\omega$。由 $0\le C_\delta(i,j)\le C(i,j)$，两端均在 $2d$ 以上的内部以外，所舍的总费用至多 $C d$。确实 $E[C f]_i=E[(f\cdot\Xi)\Xi_i]\le C\sqrt v$ 在配平情形成立。若只要求方向可预测而未配平，改用非负二次型比较 $E C\preceq\operatorname{Cov}(\Xi)$ 及 Cauchy，边条费用至多 $C\sqrt d$，仍足够。

对距小于 $d$ 的近对，不要求内部条件。把域分成宽度 $d$ 的立方，凡近对必落在某个三倍扩张内。对每个扩张的两层总量，用 $E C\preceq\operatorname{Cov}(\Xi)$，先验方差至多 $C d^6 d^{-2b}$，由 $d\gg1/R$ 及本层原格二点。对 $O(d^{-3})$ 个立方求和，所付至多 $C d^{3-2b}$。这里用了 $C_\delta$ 与 $C$ 都逐项非负。

在其余内部点对上，取三个 $\chi$ 分别为三枚位置坐标乘同一边条截断，距壁 $2d$ 以上截断为一，Lipschitz 常数至多 $C/d$。这三个空间差平方之和至少 $c d^2$，故由 (5) 该部分总量至多 $C d^{-4} T^{-\omega}+C_p d^{-2}T^{-p}$。合并得到 (1)。

## 正预解式所需的步数

对 $\delta=0$ 的展开另赋予每个 $R$ 一段持续时间 $s$，用
$$
                  R_0=\int_0^\infty e^{-s} e^{-sL}ds .
$$
取总源 $f$ 后，这是总质量 $f^{\mathsf T}C f$ 的非负测度，按所有出现次数和所有持续时间积分。若把总持续时间记为 $\mathscr T$，则 $f^{\mathsf T}C_\delta f$ 是这份测度的 $e^{-\delta\mathscr T}$ 积分。因而在 (1) 的范围内，平均而言 $\mathscr T\le T^\kappa$ 的总质量至多 $e C_\kappa T^{-\nu}$。

另看总时长超过 $T^\kappa$ 而只出现 $n$ 次 $R_0$ 的路径。由 $\|\Sigma\|\le C$，$\|M\|\le T$ 及 $\|e^{-sL}\|\le1$，先从指数因子提出 $e^{-T^\kappa/2}$，其余 $e^{-s/2}$ 逐次积分。这部分总量至多 $C(2CT)^n e^{-T^\kappa/2}$。因此对任意 $\kappa'<\kappa$，只出现至多 $T^{\kappa'}$ 次 $R_0$ 的路径总量的期望也有严格负幂上盖。不要求在给定路径后各段为独立的均值一指数时间。

以上关乎补全之后的快慢谱。尚未把慢谱的存在转成[层标记累计漂移](endpoint.md)的正向或反向界。
