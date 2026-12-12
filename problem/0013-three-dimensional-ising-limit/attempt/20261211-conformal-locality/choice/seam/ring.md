# 任意固定降幅的整面使磁臂严格变小

在三维最近邻临界格上把所有从 $\{x_3=0\}$ 到 $\{x_3=1\}$ 的跨面键改为 $\beta_c+u$，$u\ge-\beta_c$，其它键不变。记 $d_u(s,R)$ 为以原点为心的 $Q_s$ 与 $\partial Q_R$ 各自收缩为一枚自旋后的二点，$1\le s<R$。亦可将内端换为原点单站，此时在估计中取 $s=1$。所有半径为格点单位。写 $g_s,p_s,\mathcal D_s=s^2p_s$ 如[单面热窗稿](sheet.md)，$d_0(s,R)\asymp g_R/g_s$。

取固定大常数 $r_0$、固定小常数 $a_0>0$，下文指定。对 $u\ne0$，令 $r_*(u)$ 为不小于 $r_0$ 的最小二幂，使所有整数 $r\ge r_*(u)$ 均有 $|u|\mathcal D_r\ge a_0$。按[单面热窗 (2)](sheet.md)它总是有限，$u\to0$ 时 $|u|\mathcal D_{r_*}\asymp1$。记 $l=\max(s,r_*)$。则有 $\rho>0$ 和统一常数 $C$ 使
$$
 \boxed{
 \begin{aligned}
       d_u(s,R)&\le C\frac{g_R}{g_s}\min(1,l/R)^\rho
                                      &&(-\beta_c\le u<0),\\
       d_u(s,R)&\ge C^{-1}\frac{g_R}{g_s}\max(1,R/l)^\rho
                                      &&(u>0).
 \end{aligned}}                                                     \tag{1}
$$
此处只说接线臂，没有从磁化比值增大推出自发磁化。下式为降幅时的另一个推论。对两张相邻面上站点 $x,y$，允许在同侧，$R=1+|x-y|_\infty$，有
$$
          G_u(x,y)\le C q_R\min(1,r_*/R)^{2\rho} .                  \tag{2}
$$
其中 $G_u$ 取零场自由态。指数未断言足够大到使 (2) 在面上可和。

## 稀疏环的选择

将 $a_0$ 与 $r_0$ 取到满足[单面热窗 (4)](sheet.md)最后的两侧严格不等式，记相应损失为 $\delta$。取充分大固定整数 $D$，稍后选定。只在半径 $r_j=D^j l$，$1\le j\le n$ 的指定面环内，将跨面键改变量取为 $\operatorname{sgn}(u)a_0/\mathcal D_{r_j}$。这里 $n$ 为使 $D^{n+1}l\le R$ 的最大整数。若无一枚环，(1) 由 $R/l<D^2$ 及临界估计与 GKS 即得。各环不交，改变量绝对值不超过 $|u|$，改动后仍是铁磁图。

以下 $E$ 均指未改动的临界全格。按该稿设单环正权 $W_j=W_{r_j}(\operatorname{sgn}(u)a_0)$，已经逐环按临界背景归一，$E W_j=1$。令 $B_j=\prod_{i=1}^jW_i$，$B_0=1$。用内端全正、全负指示 $I_+,I_-$ 定义
$$
    H=\frac{I_++I_-}{2E I_+},\qquad
    F=\frac{I_+-I_-}{2E I_+}.
$$
$H$ 偶，$F$ 奇，$E H=1$，$|F|=H$。$\ell$ 为原格[有号磁投影](../../../20261211-tangent-uniqueness/higher/signed.md)。有
$$
                            a_0'=\ell(F)\asymp 1/g_s .               \tag{3}
$$
上盖直接用磁投影。下盖取 $|y|\gg s$，比较边界图样，$E[F\sigma_y]$ 等于全正内端的磁化。令 $M$ 为 $Q_s$ 中自旋的均值，则 $E[M\sigma_y]\le E|M|\,E[F\sigma_y]$，而 $E|M|\le Cg_s$，$E[M\sigma_y]\asymp G(0,y)$。单站时 $F=\sigma_0$。于是 (3) 成立。

## 每次只传递一个半径上的函数

对 $j\ge1$ 定义
$$
     X_j=E[FB_j\mid\partial Q_{4r_j}],\qquad
     a_j'=\ell(X_j)=\ell(FB_j),\qquad
     b_j=E[HB_j],\qquad h_j=E|X_j|/g_{r_j}.
$$
取 $X_0=F$，$b_0=1$，$h_0=E|F|/g_s$，首步的前一半径以 $s$ 计。设 $M_j=E[\sigma_0\mid\partial Q_{\lfloor r_j/2\rfloor}]$。由有号磁投影及两环分隔，给内面任意图样时有
$$
 E[X_{j-1}\mid\partial Q_{\lfloor r_j/2\rfloor}]
             =a_{j-1}'M_j+O(g_{r_j} D^{-\zeta} h_{j-1}),\qquad
                   \|M_j\|_\infty\le Cg_{r_j},                     \tag{4}
$$
其中 $\zeta>0$，常数不依 $D$。把 (4) 乘 $W_j$，再传到 $\partial Q_{4r_j}$，左边成为 $X_j$。因 $W_j\ge0$ 且 $EW_j=1$，右边误差的一阶绝对矩至多为原上界。最后再取 $\ell$ 时只付 $C/g_{r_j}$。于是
$$
 \begin{aligned}
    |a_j'-A_{r_j}(\operatorname{sgn}(u)a_0)a_{j-1}'|
                          &\le C D^{-\zeta}h_{j-1},\\
                h_j&\le C_1(|a_{j-1}'|+D^{-\zeta}h_{j-1}).
 \end{aligned}                                                       \tag{5}
$$
此处使用 $\ell(E[M_jW_j\mid\partial Q_{4r_j}])=\ell(\sigma_0W_j)$。两次分隔都在原临界格上。即使单环权的二阶矩很大，也不出现在 (5)。

由[相对混合](../../../20261211-tangent-uniqueness/fk/mixing.md)，直接对两个非负函数 $HB_{j-1}$ 和 $W_j$ 有
$$
                      b_j/b_{j-1}=1+O(D^{-\alpha}),                \tag{6}
$$
$\alpha>0$。固定 $K\ge\max(8C_1, h_0/a_0',1)$，取 (3) 给出的统一上界。再取 $D$ 大到 (5) 的首项误差在 $h_{j-1}\le K a_{j-1}'$ 时至多 $\delta a_{j-1}'/8$，并使 $D^{-\zeta}K\le1$ 及 (6) 的误差至多 $\delta/8$。由 $A_{r_j}\ge1/2$ 得 $a_j'\ge a_{j-1}'/4$，故 $h_j\le K a_j'$，归纳闭合。两侧严格不等式遂给
$$
     \frac{a_n'}{b_n}
       \begin{cases}
          \le a_0'(1-\delta/2)^n,&u<0,\\
          \ge a_0'(1+\delta/2)^n,&u>0 .
       \end{cases}                                                  \tag{7}
$$

## 恢复接线臂

令 $I$ 为 $\partial Q_R$ 全正的指示除以其临界概率。稀疏改键后的接线二点恰为
$$
                          \frac{E[X_n I]}{E[HB_n I]}.
$$
分母为 $b_n(1+O(D^{-\alpha}))$。分子为
$$
         a_n' E[\sigma_0 I]+ O(g_R D^{-\zeta}h_n) .
$$
这是有号磁投影的最后一次使用。临界 $E[\sigma_0 I]\asymp g_R$，下界可在 $2R e_1$ 放另一枚自旋以其给定外面的磁化上盖 $C g_R$ 支付二点。故再增大 $D$，整个比值与 $g_R a_n'/b_n$ 双向可比。由 (7) 及 $n=\log_D(R/l)+O(1)$ 得稀疏改键版本的 (1)，统一取较小的正指数。最后 GKS 将稀疏改动补为整面。接线条件下外面以外的键不影响两端二点，因它们在固定面符号时只给对称的配分因子。

对 (2)，分别在两端取半径 $R/4$ 的盒，给定两盒内部以外，两个中心自旋条件独立。各自磁化的绝对值由所处盒的全正壁上界，再用 (1) 的单站版本，必要时关于键中面反射。得到 (2)。同理，无论另一端是否在缺陷上，若它有一枚半径与 $R$ 可比的完整内盒，至少可保留一份 $\min(1,r_*/R)^\rho$。

## 沿格距列的可见后果

对 $u_R<0$，若 $|u_R|\mathcal D_R\to\infty$，则 $r_*(u_R)/R\to0$。确实，若沿一条子列有 $r_*\ge cR$，则 $r_*\to\infty$，由它的最小性可取 $r\in[r_*/2,r_*)$ 满足 $|u_R|\mathcal D_r<a_0$。当 $r\ge R$ 时用[单面热窗 (2)](sheet.md)，当 $cR/2\le r<R$ 时用固定倍距比较，均得 $|u_R|\mathcal D_R$ 有界，矛盾。用原临界平面单位 $R^2g_R$ 对任意固定紧支有界窗求和，(2) 给出该接缝磁化的二阶矩趋零。具体把近对 $|x-y|\le\epsilon R$ 的贡献按 $q_s/q_R\lesssim(R/s)^{2b}$、$b<3/4$ 上盖为 $C\epsilon^{2-2b}$，其余对用 $C_\epsilon(r_*/R)^{2\rho}$。GKS 和 Wick 也给全部固定矩趋零。

这排除以原全格单位仍有非零面磁迹的严格削弱接缝。两侧体场是否成为自由半空间的独立乘积，需要再控制穿过此面的远距影响。单凭这里的零迹结论不能作此认同。
