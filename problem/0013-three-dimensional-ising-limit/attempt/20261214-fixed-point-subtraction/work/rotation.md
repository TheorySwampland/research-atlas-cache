# 真长度光滑窗的转动正则性

[三分量反测](triangular.md)没有真实的 $J=MS$。下面用实际模型的混合交换子与横向环带估计。目标是[回归差波 (1)、(5)、(8)][ret]所需的小幂图界。它能通过质心正交排除 [02 双迹表][table]为零而应力单迹持续非零的回归分支。

## 1　实际输入与结论

用[转动图 (1)–(6)][tr]、[无界矩 (2)–(5)][disp]、[02 负权 (1)][ref]、[多项式图 (1)、(4)][alg]及[逐切线版本][fiber]的候选输入。在双迹表为零的实际切线 $X$ 上记
$$
  v=J_\ell[M^2(1+M^2)^{-j-1}],\qquad J=MS,\quad H=M^2,\qquad
  D_l=(l^{-2}+H)^{1/2},\quad D=D_1 .
$$
这里 $j$ 固定充分大。$\ell$ 是逆质量平方迹偏振标签，$l>0$ 是**长度**。真长度平方 $Q=P(x^2)=\Lambda^2$，$P$ 是共同谱上的居中概率。依前稿 $\mathbb E_v$ 表不除以总量的谱积分。只用一次固定倍率变换和有界线性组合即适用于[回归差波][ret]的 $w=v_1-v_2$，此时另需该文的 (Z+) 下盖。此 $w$ 是归一迹波之差，与[换向响应](response.md)的应力投影残差分别使用。

有常数 $s_0>1/2$，对每个 $\phi\in C_c^\infty([0,\infty))$，
$$
 \boxed{\quad
    \big\||J|^{s_0}\phi(Q/l^2)v\big\|\le C_\phi l^{-1-2s_0}
                                \qquad (0<l\le1) .
 \quad}                                                              \tag{1}
$$
常数对共同紧支、共同 $C^2$ 上盖一致。$l\ge1$ 时上盖可换成 $C_\phi$。特别在任一固定正紧长度带，所有这类径向切割都保留了超过半阶的增益。没有把 $Q$ 当成与 $J$ 对易的乘子。

还有 $s_1>1/2,\ \epsilon>0$，使得
$$
 \boxed{\qquad
           \|(1+|J|)^{s_1}Q^z v\|\le C_K
                 \qquad(z\in K\Subset\{\Re z>1-\epsilon\}).
 \qquad}                                                             \tag{2}
$$
包括各固定阶对数导数。原来的线性读数 $Qv$ 只是 $z=1$ 一点。下面证明这两式，最后给出靠近零次幂时还需考虑的长度范围。

## 2　保留一点负质量图余量

用[无界矩 (2)][disp]的光滑偶截断 $\chi$，取 $\chi=\psi^2$，$0\le\psi\le1$，在 $[-1,1]$ 为一，支在 $[-2,2]$，在正半轴不增。对 $R\ge1$ 二幂，置
$$
 f_R(x)=x^2\chi(x/R),\qquad Q_R=P(f_R),\qquad
 W_R=P(x^2\mathbf1_{|x|\ge R}) .
$$
存在 $\alpha,\gamma>0$，可取 $\alpha<1/2,\ \gamma<1/8$，使
$$
 \boxed{\quad
       \|D^{-1+\alpha} JQ_Rv\|\le C R^{1/2-\gamma},\qquad
       \mathbb E_v W_R+\mathbb E_{Hv} W_R\le C R^{-1-2\gamma}.
 \quad}                                                              \tag{3}
$$

第二式由[转动图 (2)–(3)][tr]。具体对 $v$ 用其 $L_p$ 关于 $p^2$ 的 $j$ 阶导数，$Hv$ 是相邻两阶的差。将其严格三阶以上的位置尾按二幂环加总。

写 $\Pi_{A,T}$ 表 $1+H,1+|J|$ 的联合二幂壳，$A,T\ge1$。由[转动图 (1)][tr]得 $\|\Pi_{A,T}Qv\|\le C T^{-1/2-\sigma}$，$\sigma>0$ 固定。可减小 $\sigma<1/8$，使 (3) 第二式对 $2\gamma=4\sigma$ 也成立。

先记一个逼近事实。若 $e_b$ 及一阶导数满足
$$
 |e_b(x)|\le C x^2\min(1,|x|/b),\qquad
 |e_b'(x)|\le C |x|\min(1,|x|/b),\qquad b\ge1 ,
$$
则
$$
                       \|D P(e_b)v\|\le C b^{-1/2-\sigma}.           \tag{4}
$$
事实上由严格尾作二幂和，$U_b=P(x^2\min(1,x^2/b^2))$ 对 $v,Hv$ 的期望均至多 $C b^{-1-4\sigma}$。利用 $|P(e_b)|^2\le C Q U_b$，在 $\Lambda\le C_0\log(2b)$ 上只付对数平方，余段用[转动图 (3) 后][tr]的长度指数尾，同样适用于 $Hv$。质量型
$$
 \|M P(e_b)v\|^2=\Re\langle P(e_b)Hv,P(e_b)v\rangle+
                        \mathbb E_v\operatorname{Var}_P(e_b')
$$
即给 (4)，可先用实窗并在远端截断后按同一上盖取图极限。因而
$$
       \|\Pi_{A,T}Q_Rv\|
          \le C\big(T^{-1/2-\sigma}+ A^{-1/2}R^{-1/2-\sigma}\big).   \tag{5}
$$

## 3　横频趋零与高转动不能同时粗估

目标是 (3) 首式。取 $0<\lambda,\alpha\ll\sigma/100$。在 $A>R^{32}$ 时对所有 $T$ 一起用[02 负权 (2)][ref]的宽窗上盖取 $r=1/2$。具体将 $f_R$ 乘固定低通，$R$ 倍归一坐标的剖面为 Schwartz 一致族，但频支可到 $O(R)$。为免误用紧频支版本，先对 $y^2\chi(y)$ 作频率分片。$|\xi|\le1$ 是宽窗 $R$，$|\xi|\asymp 2^k\le R$ 是宽窗 $R/2^k$ 乘任意快降系数，$|\xi|\gtrsim R$ 的部分改在原坐标用该文 (1) 的 Schwartz 半范数。故
$$
       \|D^{-1/2}J Q_Rv\|\le C R^{2+5/2+1/8}.
$$
乘 $D^{-1/2+\alpha}$ 在 $A>R^{32}$ 上即有余量。此处 $v$ 是 (1) 所用两相邻有理波之差。

在 $A\le R^{32}$ 时取固定低通 $\widetilde f_R$，乘子为实偶且在零邻域为一。高频余项在原坐标的各固定 Schwartz 半范数是 $O_N(R^{-N})$，在目标图及 $D$ 图中也可略。故 (5) 对其低通版本仍成立。写 $t=T/(AR)$。在 $t\le(2AR)^\lambda$，将 (5) 乘 $T A^{-(1-\alpha)/2}$，对 $T$ 求和得
$$
               C A^{\alpha/2}(2AR)^\lambda R^{1/2-\sigma}.
$$
在该质量区求和仍为 $O(R^{1/2-\gamma})$，可取 $\gamma<\sigma/2$。

剩下 $t>(2AR)^\lambda$。把 $\widetilde f_R$ 按横频 $k$ 分成两份，以 $h=t^{-1/2}$，低频乘 $\chi(kR/h)$。该份可写成 $R^2 h\, g_h(hx/R)$，$g_h$ 是实偶的 Schwartz 一致族。去掉常数项，再用二次项和 (4) 的余项，得低频在 $\Pi_{A,T}$ 内的上盖
$$
     C h^3\big(T^{-1/2-\sigma}
                      + A^{-1/2}(R/h)^{-1/2-\sigma}\big).            \tag{6}
$$
这里 $T>1$，常数乘 $v$ 的投影为零。乘 $T A^{-(1-\alpha)/2}$ 后多出的 $t$ 幂至多 $t^{-1/2}$。这说明低频切分没有改变 $R$ 的目标幂。

对另一份 $g=\widetilde f_R-\text{低频份}$，有
$$
   \operatorname{supp}\widehat g\subset\{h/R\le |k|\le C\},\qquad
   \|\partial_k^q\widehat g\|_\infty\le C_q R^3(R/h)^q .
$$
将[转动图 (9)][tr]的紧环证明用于这一带可得，对任意预设 $p>0$，取 $j$ 充分大，
$$
        \|\Pi_{A,T}P(g)v\|\le C_{p,\lambda}(2ART)^{-p}
                                   \qquad (t>(2AR)^\lambda).        \tag{7}
$$
这里不能直接套用只对窄窗写的 (9)，因为频率内端低于一。下面列出修改。依[02 迹列缩窗 (3)][win]取消矩输入 $w_\omega$、中心窗 $0<u<1$、有界差卷积 $\mathfrak D_n$ 及真空应力阶跃波 $j(g)$。令 $X_0=2ART,\ n=X_0^\nu$，$\nu$ 最后取小。所有近似误差仅在普通输出范数控制，任取所需固定逆幂。因频支有界，外横频积分采用原稿 $L=1$，输出 $b\asymp1,\ |k|\le C$，$b$ 为正纵向动量。功率为 $k_0$ 的转动上盖为
$$
      C_{k_0} T^{-k_0}\sum_{i=0}^{k_0}
          A^{k_0-i}\|\Pi_{\rm out}N^i(\mathfrak D_n j(g))\|.
$$
这是该式 (3) 的反复分部，$\Pi_{\rm out}$ 不含转动截断。$N$ 为反向零旋转。各次只对外测试及已有系数作轨道微分，$A$ 的一次成本来自 $a=(M^2+k^2)/(2b)$。可先把输入光滑限于 $a\le C A n,\ b\le C n^2$，误差先投输出再用普通范数，[转动图 (9) 证明][tr]已允许任意固定阶误差和群导数。此处 $\|g\|_1$ 及固定阶空间导数的代价均为 $X_0$ 的固定幂；下端楔边截断只用 $c/n$，无需 $g$ 在横向有支撑空隙。

关键在输入的 $2ab\ge k^2\ge h^2/R^2$。每次反向零旋转在横窗付至多 $C n^C AR/h$，在纵阶跃 Fourier 付至多 $C|k|/b$，在张量指标付至多 $C\sqrt{a/b}$，两次微分还可有 $C a/b$。这些一次代价和二次代价的平方根均至多 $C n^C AR/h$。在固定 $a$ 的标架上 $b$ 随旋转参数至多二次，各阶即由乘积规则得出。未求导真空波偏振的上盖为 $C n^C R^3 b$，用[02 迹列缩窗 (4)][win]的 $dk\,dm\,db/b$ 和 $m\le\sqrt{2ab}$ 积分，$|k|\le C$，故第 $i$ 次输入导数所需范数至多
$$
       C_i n^{C_i} R^3 A^{1/4}(AR/h)^i .
$$
有界差卷积的任一固定阶 Lorentz 导数另付 $n^{C_{k_0}}$。代入得 $C_{k_0} n^{C_{k_0}} R^3 A^{1/4}t^{-k_0/2}$ 加可略普通误差。$2ART\le C t^{1+2/\lambda}$，先取 $k_0$ 充分大，再取 $\nu$ 足够小即得所需幂。用有限中心窗换回单切线时，固定倍率变化后的窗仍有同一频率下盖的固定倍和所有上述横频导数界；中心变量导数落到剖面时每阶至多另付 $C R/h$。只需固定阶中心 Sobolev 界，可在选 $k_0$ 前计入这份固定幂。等价地按[转动图第 2 节末][tr]先在中心变量展开，归一窗导数按上述界求和。最后照该稿第 3 节，以宽 $c X_0^{-\tau}$ 的消矩逼近转回 $v$，$j$ 先大于所需消矩数。半范数代价 $C X_0^{C\tau}$ 用略高的 $p$ 支付，普通误差乘 $\|g\|_\infty\le C R^3$ 由提高逼近阶数支付。于是得到 (7)。

(6)、(7) 在剩余壳求和，合上 (5) 的低转动区，证得 (3)。这样分频的目的在于避开仅由两次转动壳界插值会付的 $A^{1/4}$ 损失。

## 4　对非线性长度窗做差后插值

取 $0<l\le1$，$F(q)=\phi(q/l^2)$，写 $z_R=F(Q_R)v$。下面两式分别使用横窗的普通尾与 (3) 的转动尾，
$$
 \begin{aligned}
       \|D_l(z_{2R}-z_R)\|&\le C l^{-2}R^{-1/2-\gamma},\\
       \|D_l^{-1+\alpha}J z_R\|&\le C l^{-2-\alpha} R^{1/2-\gamma}.
 \end{aligned}                                                       \tag{8}
$$
首式对 $z_1$ 也有无 $R$ 因子的版本。

为看首式，$0\le Q_{2R}-Q_R\le W_R$，$|f'_R|^2\le C f_R$，$|f'_{2R}-f'_R|^2\le C x^2\mathbf1_{|x|\ge R}$。故 $B=F(Q_{2R})-F(Q_R)$ 满足
$$
  |B|^2\le C l^{-2}W_R,\qquad
  \Gamma_H(B,B)\le C l^{-4}W_R .
$$
第二式中梯度是 $F'(Q_{2R})f'_{2R}-F'(Q_R)f'_R$ 去均值后的 $P$ 平方范数。对 $f'_R$ 的系数差用 $C l^{-2}\min(1,W_R/l^2)$，非零时 $Q_R\le C l^2$。用质量型将两条上盖代入
$$
     \|D_l Bv\|^2=l^{-2}\|Bv\|^2+
                   \Re\langle B Hv,B v\rangle+\mathbb E_v\Gamma_H(B,B)
$$
得第一式。对 $z_1$ 只需 $F$ 有界、梯度至多 $C/l$。

为看次式，用 $Jv=0$ 和[多项式递推 (4) 后][alg]，
$$
 Jz_R=F'(Q_R)JQ_Rv-\tfrac12 F''(Q_R)\mathcal B(f_R,f_R)v ,
 \quad \mathcal B(f,f)=P(x(f')^2-2ff')+2P(f')P(f).                 \tag{9}
$$
先在 $D$ 的反对偶上成立。实际有更高正则性。$l^2 F'(Q_R)$ 的算子范数一致，其质量梯度至多 $C/l$，因为导数只用 $Q_R\le C l^2$。以互补乘子消去质量型的零阶交叉项，如[中心窗 (2) 后][cen]，它在 $D_l$ 图有界，插值及取对偶给 $D_l^{-1+\alpha}$ 上也有界。配合 $D_l^{-1+\alpha}\le D^{-1+\alpha}$ 在共同谱上的估计，(9) 第一项的所需范数至多 $C l^{-2}R^{1/2-\gamma}$。

对第二项，$P(f'_R)=P(f'_R-2x)$，绝对值至多 $C\sqrt{W_R}$。$x(f'_R)^2-2f_R f'_R$ 只在 $R\le |x|\le2R$ 上非零。用 $|f'_R|^2\le C f_R$，这一乘子的期望绝对值至多 $C R\sqrt{Q_R W_R}$。于是
$$
        \|F''(Q_R)\mathcal B(f_R,f_R)v\|
            \le C l^{-4}(R l+l^2)(\mathbb E_v W_R)^{1/2}
            \le C l^{-3}R^{1/2-\gamma}.
$$
另付 $\|D_l^{-1+\alpha}\|\le l^{1-\alpha}$ 得所需上盖。由于 $D,J$ 强对易，先在共同谱有界段上认同 (9) 两侧即可得到整个上盖，故 (8) 成立。若 $l\ge1$，各式使用 $D$，上盖中 $l$ 换成一。此时在 $F''$ 一项仍用 $(R l+l^2)l^{-4}\le C R$。

取
$$
        \tfrac12<s_0<\min(\tfrac12+\gamma,1/(2-\alpha)).
$$
对 $u=z_{2R}-z_R$ 或 $u=z_1$（后者取 $R=1$），共同谱 Hölder 得
$$
 \begin{aligned}
       \|D_l^{1-(2-\alpha)s_0}|J|^{s_0}u\|
          &\le \|D_l u\|^{1-s_0}\|D_l^{-1+\alpha}Ju\|^{s_0}\\
          &\le C l^{-2-\alpha s_0}R^{-1/2-\gamma+s_0}.
 \end{aligned}
$$
用 $D_l\ge l^{-1}$ 并求和，$Q_R\uparrow Q$，由谱乘子支配收敛及闭性得 (1)。$l\ge1$ 时用 $D\ge1$。证明只在**同一个带差**上插值；若先用 $JQv$ 的普通负图，再把 $F'(Q)$ 乘上去，就会要求未获保证的乘子界。

## 5　可到达的指数及剩余短带

现在取 $\phi$ 支在 $[1/4,4]$。由[质心发散 (3)][cent]或其全偶首项分带，$\|\phi(Q/l^2)v\|\le C\sqrt l$，$l\le1$。对 $l\ge1$ 有 $C e^{-cl}$。在 $0<s<s_0$，将前一界和 (1) 插值得
$$
 \||J|^s\phi(Q/l^2)v\|\le C l^{-\omega(s)},\qquad
        \omega(s)=2s+\frac{3s}{2s_0}-\frac12,\qquad 0<l\le1 .       \tag{10}
$$
长端仍有指数衰减。$\omega(1/2)=1/2+3/(4s_0)<2$，可取 $1/2<s_1<s_0$ 使 $\omega(s_1)<2$。用二幂单位分割并将 $\phi(q)$ 换为 $\phi(q)q^z$，有公共系数 $l^{2\Re z}$，对 $\Re z>\omega(s_1)/2$ 可和。这证明 (2)，对任意固定阶导数只附加对数幂。对差波 $w$，普通范数中的 $\sqrt l$ 还能换成 $l^{1/2+\eta}$，故 (10) 中的 $\omega(s)$ 可再减 $\eta(1-s/s_0)$。

对 (Z+) 给出的不变概率，固定 $0<\delta<2\eta$，取[长度相位 (1)][phase]的 $Q^{it}w$。由本页结果，对任意固定的光滑窗去掉 $\Lambda=0$ 的一个邻域，保留其余**全部**长度，转动 $s_1$ 阶图的上盖都有限且一致。那一页在小相位上给出的发散只能来自越来越短的带。

可以按转动壳说明还需测的长度。取 $T\ge2$ 二幂，$\Pi_T=\mathbf1_{T\le |J|<2T}$，令 $u_l=\phi(Q/l^2)Q^{it}w$，$|t|\le1$。记 $\tau=1/2+\eta$，任取
$$
     0<a<\frac{s_0-1/2}{1+2s_0},\qquad
             \frac1{2\tau}<b<1 .
$$
有某个 $c>0$ 使
$$
   \boxed{\quad
      \sum_{l\notin[T^{-b},T^{-a}]}\|\Pi_T u_l\|\le C T^{-1/2-c}
                          \qquad(l\in 2^{\mathbb Z}) .
   \quad}                                                           \tag{11}
$$
短侧用普通图 $l^\tau$，长侧到一用 (1)，一以上用 (10) 的长端版本与 $s_1>1/2$。共同谱上 $|J|\le D^{1+\delta}$ 已由[回归差波第 1 节][ret]控制。因此若要用该文的矛盾，尚需在 (11) 留下的长度带与低质量高自旋的**交区**上取得增益。这里的长度乘子始终在转动投影右侧，不能将二者称作联合谱。

(2) 已把原来一枚正幂的图估计扩到开半平面，尚未把边界推进到 $0$。结论不处理双迹谱非零的分支，亦未证 C。

[ret]: ../../20261213-bridge-entropy/work/return.md
[phase]: ../../20261213-bridge-entropy/work/spin.md
[tr]: ../../20261213-single-source-dynamics/work/trace.md
[disp]: ../../20261213-single-source-dynamics/work/dispersion.md
[cen]: ../../20261213-single-source-dynamics/work/center.md
[cent]: ../../20261213-single-source-dynamics/work/centroid.md
[table]: ../../20261211-ising-c4-02-entropy/beam/table.md
[ref]: ../../20261211-ising-c4-02-entropy/pencil/refine.md
[win]: ../../20261211-ising-c4-02-entropy/pencil/trace.md
[alg]: ../../20261211-conformal-locality/marginal/algebra.md
[fiber]: ../../20261211-conformal-locality/marginal/fiber.md
