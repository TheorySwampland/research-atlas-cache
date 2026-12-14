# 真面律及平方重权律的逐样本剪切检验

## 1　结论

沿用[单站二次求逆](solverange.md)的输入与记号，另明确使用[逐图样有号分解 (2)][ann]、[幂重权相对混合 (1)][mix]、[振幅分段 (5)–(6)][mark]和[任意实场赔率 (3)][post]。本页为纸面候选。全部底面条件读数用半空间耗尽的共同连续版本，远壁影响由任意实场比较控制。特别不在与 $\pi$ 奇异的面律下任意选取 $\pi$ 的等价类代表。

取 $s\ge2$ 为二幂，用原格的固定剪切与固定高度表，定义
$$
   B_s=\sum_{s\le n<2s}a_n(1)\sum_{z\in\mathbb Z^2}
                        \Gamma_\eta(\sigma_o,D(z,n)),\qquad
   d\rho_s=W_s^2\,d\pi/E_\pi W_s^2 .
$$
$W_s$ 是[单站稿第 2 节](solverange.md)的一根半壁振幅乘 $s^{3/2}$。记 $\nu$ 为该稿 (14) 的**同一份固定**概率，亦即
$$
   \nu=\lim_{R\to\infty}
        \frac{\Gamma_\eta(\sigma_o,X_R)^2}{E_\pi\Gamma_\eta(\sigma_o,X_R)^2}
            \,\pi
$$
在有限图样上的极限。下面的结论不预设增长占正比例。
$$
 \boxed{\begin{aligned}
   {\rm C}\quad &\Longleftrightarrow\quad
         B_s/W_s\longrightarrow0\quad \nu\text{ 几乎处处}\\
      &\Longleftrightarrow\quad
         \nu\{\lim_{s\to\infty}B_s/W_s=0\}>0 .
 \end{aligned}}                                                     \tag{1}
$$
**式 (1) 还可以将 $\nu$ 全部换成原始真面律 $\pi$。** 换言之，只要一张真底面有正概率呈现逐档的相对消去，便足够唯一性。不要求检测任何给定的衰减率。

真时对任意 $\varepsilon>0$ 有
$\sum_s(\nu+\pi)(|B_s|>\varepsilon W_s)<\infty$。
假时有固定 $c>0$，在两份概率下均几乎处处有无穷多档 $|B_s|\ge c W_s$。只在 $\nu$ 下，对任意固定 $0<d<\gamma$，最终 $W_s\ge s^d$。因而，若原来的有号高度级数在 $\nu$ 正概率下沿二幂部分和收敛，即足够 C。此处没有声称在 C 下原级数按 $\nu$ 收敛。

还有一种完全不截高度的等价式，使用[单站稿 (1)](solverange.md)的 $Z$，
$$
       {\rm C}\quad\Longleftrightarrow\quad
           Z/W_s\longrightarrow0\quad\text{依 }\rho_s\text{ 概率}.  \tag{2}
$$
这个式子用的是与 $\pi$ 等价、随 $s$ 变动的概率。式 (1) 只需单份律和一系列有界的比值。对任意固定容差，该比值的适当归一版本可以在**所有**底面图样上一致逼近为一圈底面记录的函数。

## 2　两种谱下盖

设 $d\tau$ 如[层距 (4)](spacing.md)，$P_s(x)=\sum_{s\le n<2s}a_n(1)x^{n-1}$，
$$
       P(x)=\sum_{n\ge2}a_n(1)x^{n-1}
                 =x(1-x)^{-2}(1-x^2)^{-1/2}\quad (0\le x<1).
$$
记 $d_s=\int (1-x^2)P_s(x)^2\,d\tau(x)$。由[单站稿第 4 节](solverange.md)的热浴面积比较，
$$
      c d_s\le E_\pi B_s^2\le C d_s+C e^{-c s}.                     \tag{3}
$$
右边在 $x\ge1/2$ 直接用 $x^{-2}\le4$，另一段用 $\sup_{[0,1/2]}P_s(x)/x\le C e^{-c s}$，小 $s$ 调常数。若 C 成立，$\sum_s d_s\le \int(1-x^2)P(x)^2\,d\tau(x)<\infty$，由 $P_s\ge0$ 及[单站稿 (10)–(11)](solverange.md)。

反过来 $d_s\to0$ 即足够 C。事实上 $P_s(x)\ge c s^{5/2}x^{2s}$，因此
$$
       d_s\ge c s^5 [S(4s+2)-S(4s+4)].
$$
记 $\epsilon_s=\sup_{l\ge s}d_l$，上确界仍按二幂。$S(k)-S(k+2)$ 对 $k\ge2$ 非负非增，故 $S(4s+2)-S(8s+2)\le C s^{-4}\epsilon_s$。按二幂望远镜及 $S(k)\to0$，得 $S(4s+2)\le C s^{-4}\epsilon_s$。由单调性传到全部整数，$k^4 S(k)\to0$。由[涨落 (5)](axisdet.md)和该处的选择输入得 C。因此即使极少的孤立偏离也足以使一列 $E_\pi B_s^2$ 有共同正下盖。

## 3　把比值限制到单独一圈

以下估计逐底面一致。由[单站稿 (7) 的分段证明](solverange.md)及[振幅上盖 (6)][mark]，
$$
    W_L/W_s\le C (L/s)^{1/2-\kappa}\qquad (L\ge s)
$$
对某个 $\kappa>0$。由该稿 (8)，$|B_s|/W_s\le C$，只计 $|z|>As$ 的项则上盖 $C A^{-2\kappa}$，并可逐项取绝对值。

取 $R=\lfloor c_0 s\rfloor$，固定 $c_0>0$ 足够小，以下只计充分大 $s$。改用
$$
    J_s=\frac{B_s}{s^{3/2}\Gamma_\eta(\sigma_o,X_R)} ,
        \qquad |J_s|\asymp |B_s|/W_s .
$$
**一致局部性。** 对每个 $u>0$，有固定 $0<a<1<b<\infty$ 和有界读数 $J_s^{(u)}$，只读底面 $as\le |z|_\infty\le bs$，使
$$
                     \sup_\eta |J_s-J_s^{(u)}|\le u                \tag{4}
$$
对所有充分大 $s$ 成立。常数可依赖 $u$。

先选 $A$ 截去水平尾，使误差至多 $u/3$。用 $D$ 的清洁壳预测，保留下来的和除以 $s^{3/2}$ 可以写成 $\Gamma_\eta(\sigma_o,G_s)$。$G_s$ 为 $Q_{MR}$ 外、$Q_{CAs}$ 内的上方读数，且 $\|G_s\|_\infty\le C_A$。这是因为每枚小壳预测至多 $C s^{-3}$，组合有 $O_A(s^3)$ 项，每项系数 $a_n(1)s^{-3/2}$ 有界。选 $c_0$ 时已使小壳都在 $Q_{MR}$ 外，$M$ 如[有号分解][ann]。

取 $1\ll r\ll R$，把 $\sigma_o$ 投到 $\Sigma_{\lfloor \lambda r\rfloor}$，减去最小值并除以其振幅 $U$，记所得读数为 $F$，$\lambda$ 为小固定数。$F$ 依赖壁内底面及该壁，取值在 $[0,1]$。用[振幅分段 (5)][mark]，有
$$
        \Gamma_\eta(F,X_R)
        =\Gamma_\eta(\sigma_o,X_R)/U\asymp b(r,R)
        =\Gamma_\eta(X_r,X_R).
$$
由[逐图样有号分解 (2)][ann]对 $F,G_s$ 使用，再除以上式的归一内因子，得
$$
 \left|
   \frac{\Gamma_\eta(\sigma_o,G_s)}{\Gamma_\eta(\sigma_o,X_R)}
       -\frac{\Gamma_\eta(X_r,G_s)}{\Gamma_\eta(X_r,X_R)}
 \right|\le C_A(r/R)^\zeta .                                       \tag{5}
$$
这里先除去根振幅不可省。直接取未经归一的 $\sigma_o$ 会在除法中损失长段的小量。

以固定小比例取 $r=\lfloor t R\rfloor$ 使 (5) 误差至多 $u/3$。现在第二商的分母有依赖 $t$ 的统一正下盖，由[振幅下盖 (6)][mark]。把 $X_r,X_R$ 各换成自身小清洁壁上的有界预测，不改相应协方差。三个读数均只读半径在 $c r$ 与 $CAs$ 间的记录。任意改变底面 $as$ 之内、$bs$ 之外的图样，三读数联合表的总变差至多
$$
                 C[(as/r)^\lambda+(CA/b)^\lambda]
$$
对某个正指数 $\lambda$。确实把变动的底面看成钉扎，其余固定为共同实场，先改内片再改外表，由[任意实场赔率 (3)][post] 两次应用。必要时先取有限外截断再耗尽。故取 $a$ 充分小、$b$ 充分大后第二商的误差至多 $u/3$。将两边未读的底面填定为全正，得到 (4)。

## 4　同一无限底面上的零一结论

由[单站稿 (14)](solverange.md)，对每个固定 $b\ge1$，
$$
       \nu|_{\mathcal F_{\lceil bs\rceil}}
                    \asymp_b \rho_s|_{\mathcal F_{\lceil bs\rceil}},
$$
因为 $W_{\lceil bs\rceil}\asymp_b W_s$。故任给 $u>0$，(4) 以容差 $u/4$ 应用，即得
$$
 \begin{aligned}
    \nu(|J_s|>u)&\le C_u \rho_s(|J_s|>u/2),\\
    \rho_s(|J_s|>u)&\le C_u \nu(|J_s|>u/2).
 \end{aligned}                                                      \tag{6}
$$
两端用原读数，中间只比较同一局部事件 $\{|J_s^{(u/4)}|>3u/4\}$。没有逐档不可和的概率误差。

若 C 成立，则由 (3)
$$
     \sum_s E_{\rho_s}J_s^2\le C\sum_s E_\pi B_s^2<\infty .
$$
结合 (6) 得逐阈概率可和。若 C 失败，由 (3) 及第 2 节末段，有一列 $E_{\rho_s}J_s^2$ 有正下盖。因 $|J_s|\le C$，(6) 给固定 $u>0$ 和一列 $\nu(|J_s|>u)$ 有正下盖。因此 $\{\limsup_s|J_s|\ge u\}$ 在 $\nu$ 下有正概率。

该事件属于底面远尾。事实上取趋零的一列容差，由 (4)，每个容差下局部近似的绝对值上极限都是远尾可测，送容差到零即得。$\nu$ 的远尾平凡由[幂重权相对混合 (1)][mix]取 $k=2$、内端一、外端 $R$。对固定的分离柱先送 $R\to\infty$，该式在 $\nu$ 下仍成立，外端再由单调类推广到外表。任意远尾事件可把外端距离送到无穷，故独立于每一有限柱，因而概率为零或一。这证明 (1)。强度陈述用
$$
    \nu(W_s\le s^d)\le C E_\pi[W_s^2\mathbf1_{W_s\le s^d}]
                 \le C s^d E_\pi W_s\le C' s^{d-\gamma}
$$
沿二幂求和即可。

### 回到真实面律

固定 $0<a<1<b$。对只读底面 $as\le |z|_\infty\le bs$ 的事件 $A$，有
$$
      \nu(A)\asymp_b\rho_s(A)
         \asymp_{a,b} E_\pi[W_{\lfloor as/K\rfloor}^2\mathbf1_A]
         \asymp_{a,b}\pi(A),
$$
$K$ 为固定充分大数。第二处用振幅的固定倍率双向比较，末处用[相对混合 (1)][mix] 取 $k=0$，外参考半径任取充分大，两片分离比 $K$ 使相对误差小于 $1/2$。因 (4) **同时**删去了内端和外端，(6) 的两式仍可将 $\nu$ 换为 $\pi$。真面律的远尾平凡由同一混合式，故前述可和及零一论证均不变。尽管 $B_s$ 在 $\pi$ 下已按绝对值可和，$W_s$ 也在趋零，不能据前者直接论证比值消失。

## 5　完整有号和不会把单尖峰相消

若 C 成立，$Z\in L^2(\pi)$。由 $E_\pi W_s^2\asymp1$ 及 $E_\pi W_s\to0$，有 $W_s\rightharpoonup0$ 于 $L^2(\pi)$，故 $E_{\rho_s}|Z/W_s|\to0$。

反之，对任意二幂 $l,s$，由[单站稿 (7)–(8)、(12)](solverange.md)，
$$
  E_{\rho_s}|B_l/W_s|\le C(\min(l,s)/\max(l,s))^\gamma,\qquad
  E_{\rho_s}|B_l/W_s|^2\le C.
$$
第一式可直接按水平壳长 $L\ge l$ 求和，取 $\gamma<1/2$。于是对 $1<p<2$，$Z/W_s$ 在 $L^p(\rho_s)$ 中一致有界，分别插值后按 $l$ 作几何求和即可。$Z$ 的高度截和也有同一上盖。记 $\Lambda=U_0 k_0^2$，由[单站稿第 6 节](solverange.md)，$\Lambda$ 在 $\rho_s$ 下有全部固定阶一致矩。因 $|B_s|/W_s\le C$，若 $Z/W_s\to0$ 依 $\rho_s$ 概率，则由一致可积
$$
     E_\pi[\Lambda Z B_s]
       = E_\pi W_s^2 \cdot
          E_{\rho_s}[\Lambda (Z/W_s)(B_s/W_s)]\longrightarrow0 .
$$
另一方面对[单站稿 (10)、(15)](solverange.md) 极化。对 $Z$ 先用有限截高版，$\mathcal Q_0$ 半范数对截高一致有界，和带 $B_s$ 的交叉误差至多 $C s^{-\epsilon_0/2}$。固定 $s$ 后去掉截高，左侧由刚证的插值界和逐档可和，谱积分由非负性，得
$$
      E_\pi[\Lambda Z B_s]
         =\int(1-x^2)P(x) P_s(x)\,d\tau(x)+O(s^{-\epsilon_0/2})
         \ge d_s-O(s^{-\epsilon_0/2}).
$$
故 $d_s\to0$，由第 2 节得 C，证毕。

## 6　剩余问题

普通底面律下同一绝对级数已经收敛。平方重权后，逐档剪切与一根壁振幅之比在所有图样上一致有界，可以按任意精度只读固定倍率的一圈。尚需在任一份面律下证明相对剪切消失。远尾平凡能把任何正概率的趋零放大到几乎处处，但本身不能提供那份正概率。

[ann]: ../../20261211-ising-c4-03-even-channel/annealed.md
[mix]: ../../20261211-ising-c4-03-even-channel/mixing.md
[mark]: ../../20261211-ising-c4-03-even-channel/mark.md
[post]: ../../20261211-tangent-uniqueness/box/posterior.md
