# 一张真面上，正磁窗张成全部非负能量方向

## 1　结果与此前输入

固定题定模型的任一实际归一磁切线。$\xi$ 为零时面，$\pi$ 为其律，$\Gamma_\xi$ 为给定这张面后的上半空间协方差。用 [05 平方标定][square] 的非负归一磁窗 $A_h^x$，中心 $(x,h/2)$，半宽 $h/16$，单位质量后再除以磁单位 $g(h)$。取 $H=A_1^0$。沿用 [05 随机测度 (1)–(5)][measure]、[相对梯度 (1)–(3)][rank]、[链式法则 (1)–(3)][chain]、[03 振幅分解 (5)–(6)][mark] 及各自的候选前提。下文也是纸面候选，不预设固定、回归或热正交商上界。

用 $A$ 表物理面转移的非负生成元。对离面正距的有界紧支读数 $G$ 及可由壳替代的磁窗，令 $u_G=E[G\mid\xi]$。此前的结论给出
$$
 \begin{gathered}
   \lambda=\lambda_\xi=M^H,\qquad
   k_G(y)=\lim_{l\downarrow0}
       \frac{\Gamma_\xi(A_l^y,G)}{\Gamma_\xi(A_l^y,H)},\\
   M^{G,J}(dy)=k_G(y)k_J(y)\lambda(dy),\qquad
   E\int k_G k_J\,d\lambda=\langle A^{1/2}u_G,A^{1/2}u_J\rangle .
 \end{gathered}                                                     \tag{1}
$$
$\lambda$ 几乎处处有限、满支撑、无原子、与面积奇异。$k_H=1$，$k_G$ 在紧片上连续。此前的秩一分解说明，给定空间位置，所有方向可用同一个实系数空间记账。它没有直接给出跨位置的稠密性。

**正锥完备。** 取 $h=2^{-j}$，$j\in\mathbb N$，水平网 $x\in h\mathbb Z^2$。写 $k_{h,x}=k_{A_h^x}$。对于 $\pi$ 几乎每张面，同时对每个开集 $U\subset\mathbb R^2$、每个 $h_0>0$ 有
$$
 \boxed{\quad
  L^2_+(U,\lambda)\ \subset\
    \overline{\operatorname{cone}}^{\,L^2(\mathbb R^2,\lambda)}
      \{ k_{h,x}: 0<h<h_0,\ x\in h\mathbb Z^2\cap U\}.
 \quad}                                                            \tag{2}
$$
左边向全平面延零。右边可只留支撑正投影完全在 $U$ 的窗。$U$ 是全平面时两边相等，因为 $k_{h,x}\ge0$。逼近误差在**全平面**取范数，故也压低了在开集外的泄漏。系数允许依赖当前面图样。不能直接去掉这种依赖。

以下先给逐样本反演，再证明 (2)。证明利用真实半空间的两份臂、比二更小的测度维数、比一次更快的贴壁衰减。单用正定性或平移不变性均没有给出这个结论。

## 2　一个正核的近区和远区

固定紧方片 $D$。令
$$
           B_h(x)=\Gamma_\xi(A_h^x,H),\qquad x\in D,\quad h\ll1.
$$
只在可数个网点和二幂高度上同时选版本。下面的 $p>1$ 是可取小于 $3/2$ 的自由壁臂指数。存在充分小的二幂 $r_0>0$，下列比较对 $0<h\le r_0$ 成立，常数可依赖 $D$。同阶高度、相距至多其固定倍的两个中心的 $B$ 双向可比，且 $0<B_h(x)\le C h^p$。设 $x_j(y)$ 为离 $y$ 最近的 $2^{-j}$ 网点，平局按固定规则。记 $r=2^{-m}\le r_0$。有
$$
 \begin{aligned}
 k_{h,x}(z)&\asymp B_h(x)^{-1}
                           &&(|z-x|_\infty\le C_1 h),\\
 k_{h,x}(z)&\le C\, B_h(x)/B_r(x)^2
                           &&(h\ll r,\ |z-x|_\infty\asymp r).
 \end{aligned}                                                     \tag{3}
$$
第二行中 $B_r(x)$ 也可用离 $x$ 距离 $O(r)$ 的任一 $r$ 网点代替。第一行可取任意固定 $C_1$。上述断言在稍大紧片同时使用。还有 $\lambda$ 二次可积的随机上盖
$$
    \sup_{h,x\in D}^{*}
            \frac{k_{h,x}(z)}{B_h(x)}\le L_D(z)
                \quad (|z|_\infty\ge R_D),\qquad
              E\int L_D^2\,d\lambda<\infty .                       \tag{4}
$$
星号仅指 $x\in h\mathbb Z^2\cap D$、$h\le r_0$。$R_D$ 取充分大。对 $|z|_\infty\le R_D$ 而 $|z-x|_\infty\ge c r_0$，左侧各相应比值有确定常数上盖。

**证明 (3)。** 以下可先在原格按共同宏观尺度取各个高度和位置。记 $b_x(l,r)$ 为从 $x$ 上方 $l$ 至 $r$ 的两枚清洁磁点间归一协方差，点可换为相同高度的上述正磁窗。对高度比充分大，按 [03 分段][mark] 和 [05 清洁比较][wall]，
$$
 B_l(x)\asymp b_x(l,r) B_r(x),\qquad b_x(l,r)\le C(l/r)^p .
$$
这里第一式以三个高度相隔固定大倍数为起点。只改变任一端固定倍时用清洁 Harnack，末端可沿远离底面和另一端的有限步路径移到 $H$。只用固定正倍率时相应的臂还离零有距。这给出 $B$ 的各项比较。若 $|z-x|_\infty\le C_1 h$、$l\ll h$，则 $\Gamma_\xi(A_l^z,A_h^x)\asymp b_z(l,h)$，除以 $B_l(z)$ 并送 $l\downarrow0$ 即得第一行。若 $|z-x|_\infty\asymp r\gg h$，在两端半宽 $cr$ 的互离半盒侧顶壁作条件预测，振幅乘积给
$$
        0\le\Gamma_\xi(A_l^z,A_h^x)
                    \le C b_z(l,r)b_x(h,r).
$$
这是 [05 平方标定 (8)][square] 所用的逐图样两壁估计。除以 $B_l(z)$ 后得第二行。在固定紧集内距 $x$ 至少 $c r_0$ 时可只切在更小固定高度，用固定倍下盖。固定参数下强面预测和磁窗矩界将这些估计传到切线，先取可数稠密的 $z$，再用 $k_{h,x}$ 的连续性。对 $B$ 的比较只需可数个位置。

**证明 (4)。** 远处不能让固定倍 Harnack 的常数随 $z$ 失控。对 $R\le|z|_\infty<2R$、$R\ge R_D$，上述两壁及分段给
$$
   \sup_{h,x\in D}^{*}
       \frac{|\Gamma_\xi(A_l^z,A_h^x)|}{B_h(x)}
            \le C b_z(l,cR)b_0(1,cR) .                            \tag{5}
$$
具体地把 $b_x(h,cR)$ 分在高度一的固定小倍，内臂与 $B_h(x)$ 可比，外臂的两个清洁端可平移至原点上方。右边的两份臂可各换成只读自身小半盒内底面的振幅，常数一致。平方、用分离赔率与 [05 随机测度 (4)][measure]，期望至多 $C l^3 R^{-6}$。只需先取任意有限组 $(h,x)$ 的最大值，原格上证明再传到切线，故不涉及无限多个格距逼近的交换。

把有限组最大值的平方乘 $d(l)\asymp l^{-3}$ 再对该环积分。被积式可写成 $V_l^H(z)$ 乘有限个协方差商除 $B_h(x)$ 后的平方最大值，$V_l^H$ 是 [05 随机测度][measure] 的逼近密度。对固定有限组，商在紧环局部一致趋于 $k_{h,x}$，而 $B_h(x)$ 有依赖该有限组的确定正下盖。取随机测度弱收敛的共同几乎处处子列，环边的零质量来自平均密度。用 Fatou，再按有限组递增，得
$$
 E\int_{R\le|z|_\infty<2R}
          \left(\sup_{h,x\in D}^{*} k_{h,x}(z)/B_h(x)\right)^2
                          d\lambda(z)\le C R^{-4}.
$$
二幂求和即证 (4)。

## 3　只在创纪录的尺度取极限

固定满足上述结论的面。对 $\lambda$ 几乎处处 $y$，在充分大 $j$ 取
$$
    h_j=2^{-j},\qquad B_j=B_{h_j}(x_j(y)),\qquad
             L_j=\lambda(Q_{h_j}(y))/B_j^2 .
$$
$Q_l(y)$ 为中心 $y$ 半宽 $l$ 的方片。取 $3-2\alpha<d<2$，其中 $\alpha>1/2$ 为磁滑动下指数。由 [05 随机测度 (3)][measure]，最终 $\lambda(Q_{h_j}(y))\ge h_j^d$，从而
$$
                     L_j\ge c\,2^{(2p-d)j}.
$$
选固定 $0<\rho<2p-d$。沿 $2^{-\rho j}L_j$ 创新高的无穷多 $j$，对初始指标 $j_0\le m\le j$ 同时有
$$
                  L_m/L_j\le 2^{-\rho(j-m)} .                     \tag{6}
$$
取 $j_0$ 足以在片内用 (3)。不要求测度逐点倍增，也不要求幂律有极限。

对每个 $v\in L^2(\lambda)$，在其 $\lambda$ 微分点 $y$，沿上述指标有
$$
 \boxed{\qquad
  \frac{\int v(z) k_{h_j,x_j(y)}(z)\,d\lambda(z)}
       {\int k_{h_j,x_j(y)}(z)\,d\lambda(z)}
                  \longrightarrow v(y).
 \qquad}                                                          \tag{7}
$$
分母由 (3) 至少 $c B_j L_j$。为估计误差，在 $Q_{h_j}(y)$ 用上盖 $C/B_j$。对 $Q_{h_m}(y)\setminus Q_{h_{m+1}}(y)$，$j_0\le m<j$，(3) 给 $C B_j/B_m^2$，相邻有限档用首行。以 $e_m$ 表 $|v-v(y)|$ 在 $Q_{h_m}(y)$ 的 $\lambda$ 平均，故这些项除分母后至多
$$
             C\sum_{m=j_0}^j 2^{-\rho(j-m)}e_m\longrightarrow0.
$$
这里用对有限 Borel 测度按中心方片的微分定理，可由 Besicovitch 覆盖和连续函数稠密性得到。剩下的外部由 (4)、$\lambda$ 有限及 Cauchy–Schwarz，至多 $C_{y,v,\xi}/L_j\to0$。即得 (7)。满测度集合可随 $v$ 改变，创纪录的规则与 $v$ 无关。

现在若 $v$ 与 (2) 右侧各生成元的配对均非负，则 (7) 给 $v\ge0$ 在 $U$ 内几乎处处成立，因 $y\in U$ 时最终生成元符合支撑限制。由闭凸锥分离得 (2)。对每张具有 (3)、(4) 及维数界的面，这是其上全体 $L^2$ 函数的确定性结论，故容许 $U$ 或待逼近函数在见到整面后才选取。取紧片可数耗尽即得断言。

## 4　直接推论与边界

对任一有界正高度局部读数 $J$，已知同一实现上所有
$\int dM^{J,A_h^x}$ 和 $\int dM^{H,A_h^x}$，就由 (7) 确定 $k_J$ 的 $\lambda$ 几乎处处值，满支撑与连续性再确定每个位置的值。若所有前一类读数几乎处处非负，且 $J$ 磁翻号偶，则它们按真面翻号反号，故全为零，进而 $k_J=0$。由 (1) 和层混合，$u_J$ 为常数。这里要用逐图样的能量配对，单独取其无条件均值对任意偶 $J$ 都是零。

[下一稿](prediction.md)用解析性将有号张成进一步限制在正高度任意开球甚至一列点上。正锥的陈述仍需要近壁读数。相同正高度内的许多正系数相加会保留局部 Harnack 比较，不能照搬 (2)。

[square]: ../../20261211-ising-c4-05/energy/square.md
[measure]: ../../20261211-ising-c4-05/energy/measure.md
[rank]: ../../20261211-ising-c4-05/energy/rank.md
[chain]: ../../20261211-ising-c4-05/energy/chain.md
[mark]: ../../20261211-ising-c4-03-even-channel/mark.md
[wall]: ../../20261211-ising-c4-05/wall.md
