# 先切有号法向转移可撤掉截锥估计的纵向消矩

Lacia，ising-06，2026-12-12 UTC。沿用[两楔截锥 (1)–(8)](cap.md)、[对数探测器](detector.md)及其上游候选输入。另用[单切线壳 (1)–(4)](../jet/shell.md)的紧支分布版本和 t16x [面能量 (2)、(5)](../../20261211-ising-kac-fold/mirror/energy.md)（Git blob `a7a900cf5a`）、[小转移 (5)–(6)](../../20261211-ising-kac-fold/mirror/gap.md)（版本前缀 `35c38fda`）。在一枚实际切线上工作，保留推进 Gaussian 宽度。

## 结论

在两楔截锥稿中可让实纵窗 $h$ 为**任意固定紧支分布**，包括 $h=\delta_0$。仍保留 $v_-<\inf\operatorname{supp}h,\ v_+>\sup\operatorname{supp}h$。定义
$$
       s_*(d)=\sup_{t\ge d}(d/t)^{1/2}s(t),\qquad
       s(t)=\sup_X\|\mathbf1_{\{\Lambda_a\le t\}} V_{1,X}\| .
$$
$t$ 大时只用 $s(t)\le C$。于是截锥稿的 $I_R$ 在相同的 $R,P,\epsilon$ 范围满足
$$
 \boxed{\quad
    I_R\le C_\epsilon g(1/R)
       \left[R^{-3/4+\epsilon}
        +\frac{\log(2R)}{R}
           \left(\frac{R}{P}+\sqrt{P}\,s_*(P R^{-1+\epsilon})\right)
       \right].
      \quad}                                                        \tag{1}
$$
当真空波只在负能量图中时按[单切线壳](../jet/shell.md#真空读数)作配对。$s(d)\le C\exp(-c\sqrt{\log(1/d)})$ 对 $s_*$ 仍成立，分 $t\le\sqrt d$ 及其补集即见，常数允许变小。$s(d)\le C d^\gamma$、$0<\gamma\le1/2$ 时 $s_*$ 有同一幂次。因此
$$
             I_R\le C g(1/R) R^{-2/3} e^{-c_0\sqrt{\log R}},
                                                                    \tag{2}
$$
且若真剪切短长度有 $\gamma$ 次幂，则对 $\beta<(1+\gamma)/(3/2+\gamma)$ 有绝对幂消去。此处的 $\beta$ 是严格滑动上幂。切线的现有一般上盖 $\beta<3/4$ 仍不足以由 (2) 得出绝对消去。

## 先在磁窗上切带

用 $A$ 表法向转移的二幂尺度，$G=R^2/A$。这次正楔算子仍写 $C_+$。取实偶光滑窗 $\theta$，支于 $|\alpha/A|$ 约一的紧带，关于 $A$ 作二幂单位分割。其正半轴支撑取在[两载波 (8)](cap.md#旋转回来的两份载波)的 $\varphi$ 离零的开段内，该段可略大于 $[1,2]$。把两枚 $T^\pm_{R,F}(f_0,h)$ 的乘子**都乘** $\theta(\alpha/A)$，所得型记 $T_A^\pm(f_0)$，差记 $T_A(f_0)$。从而差的两法向转移都被截断，$|\gamma|\asymp G$。两枚单侧窗保持实性和原 $v$ 支撑，不再要求 $u$ 半轴严格不变。

对 $x=C_+\Omega,\ y=C_-\Omega$ 的第一项，先按[单切线壳的配平](../jet/shell.md#两槽配平)将 $y$ 限在 $P_L=\mathbf1_{\{a,b\le L\}}$，第一槽只在 $H_l x$ 上限 $b\le L$。取
$$
              \omega=\epsilon/32,\qquad L=R^{\omega/4}.
$$
舍去部分由该稿的多项式型上盖和任意阶原槽能量图付至任意逆幂。此时只有 $\alpha>0,\ \gamma<0$，$A\ge cR^2/L,\ G\le C L$。在这些 $A$ 上 $T_A(f_0)P_L$ 的负 $\alpha$ 部分自动为零，正 $\alpha$ 部分的输出本来就有 $b\le L$，可以去掉第一槽的 $b$ 投影。

## 每一转移带的对数估计

记 $d_0=1/2+\beta/3<3/4$。$f_0$ 为固定光滑紧支窗。对任意 $N>0$ 有
$$
 \boxed{\quad
       \|T_A(f_0)P_L y\|
          \le C_N \frac{g(1/R)}R\log(2R)
            \begin{cases}
               G^{-d_0},&G\le1,\\
               G^{-N},&G\ge1 .
            \end{cases}
        \quad}                                                      \tag{3}
$$
这里对 $A$ 没有上限。核对时先取 $P_L$ 内的 $E=1+a+b\asymp L'$ 输入，换至
$$
       a'=a/A,\qquad b'=b/G,\qquad k'=k/R .
$$
两光向转移在固定正、负紧段。用[对数探测器的频盒法](detector.md#单位尺度的转移盒)，把 $\theta$、$\chi$ 及 $\widehat h_+(G\gamma')$ 的共同实际乘子在单位频盒上作 Fourier 反演，逆变换一次范数至多为 $1+G$ 的固定多项式。另按横频转移 $\kappa/R$ 作单位分片，第 $j$ 格将转移分割函数乘进 $\widehat f_0(\kappa)$，改记横窗 $f_{0,j}$。固定光滑单位分割时
$$
   \|f_{0,j}\|_\infty+\|f_{0,j}\|_2\le C_n(1+|j|)^{-n}
$$
对任意固定 $n$ 成立，由 $\widehat f_0$ 的迅降及一、二次积分直接得到。

在此格用三个 Gevrey 二阶紧窗之积覆盖，横频窗只须平移 $j$。令 $D'=b'+c_1a'$，$c_1$ 固定充分小。盒算子 $B(z)$ 的 $D'$ 转移严格为负，$B(z)^*$ 消灭输入。输入的 $D'$ 上界是 $U=C(1+L'/G)$。按 t16x 面能量 (2) 和[对数探测器的大横距](detector.md#大横距)，交换子在 $D'\le U$ 上有
$$
        C U^{2\beta/3}\exp(-c\sqrt{|z-z'|})
$$
上盖，与 $j$ 无关，因为横频平移不改变实窗和尾窗的模。面能量 (5) 的归纳给 $\int\|B(z)\xi\|^2 dz\le C U^{1+2\beta/3}\|\xi\|^2$。对
$$
      \frac{g(1/R)}R\int f_{0,j}(z/R) B(z)\xi\,dz
$$
取范数平方，$|z-z'|\le C_*\log^2(2R)$ 用横窗上确界、探测器和 Young，外段用伴随消灭、交换子指数尾及 $\|f_{0,j}(\cdot/R)\|_2^2=R\|f_{0,j}\|_2^2$。取 $C_*$ 充分大，开根后只付一次对数、$U^{d_0}$ 和可和的格系数。因非零项要求 $G\lesssim L'$，可将 $G$ 的正次多项式及大端任意次幂改由 $1+L'$ 支付。原槽任意阶能量图足以按 $L'$ 求和，得 (3)。

在 $A>R^8$ 处输出 $a\asymp A$，对 $H_l x$ 用[单切线壳 (2)](../jet/shell.md#单切线壳及其使用位置)。乘回 $R^2$ 后总费用至多
$$
       C g(1/R)R^{-2/3}\log(2R)
                \sum_{G<R^{-6}} G^{5/6-d_0},
$$
其中 $5/6-d_0>1/12$，故可舍。余下 $cR^2/L\le A\le R^8$。在这些带上可把 $P_L y$ 换回 $y$ 至任意预定逆幂精度，因为 $T_A$ 的两光向转移紧支于多项式大的盒，实窗固定阶半范数只按 $R$ 的固定幂增长。此代换在整个向量上进行，不重新对 $b$ 投影。

## 适配于每一带的截锥

如前把顶点 $v_+$ 移到零。对任意固定 $D>0$ 及任意固定 $0<d_1<d_2$，在所留转移带内一致有
$$
 \boxed{\quad
     \|\mathbf1_{\{d_1 A\le a\le d_2 A,\ \Lambda_a> R^{-1+\epsilon}\}}
                      R_x^* T_A(f_0)y\|\le C_{\epsilon,D} R^{-D}.
       \quad}                                                       \tag{4}
$$
这里 $R_x=D'-C_+$，$D'\Omega=x$ 表反楔代表，与上一节的能量符号无关。沿用[同楔实向量 (5)](cap.md#同一负楔内的实向量)的长 $O(1/R)$ 横格 $f_i$，改取
$$
     \delta_A=R^\omega/A,\qquad
     c_A=R^{-2\omega}\min(1,G),\qquad
     V_A=R^\omega\max(1,G^{-1}).
$$
先将 $h$ 同一地与宽 $R^{-m}$ 的实紧支光滑单位窗卷积。在**差**上，转移支撑 $|\gamma|\asymp G$ 使这一操作按预定逆幂逼近，只须 $m$ 充分大。单侧乘子多了一份 $\widehat\rho(R^{-m}\gamma)$ 后有全部固定阶的普通 Schwartz 上盖。以下截断在 $\lvert u\rvert\le\delta_A/2,\ |v|\le V_A$，代价仍为任意逆幂。

说明最后一句的统一性。令 $s=\alpha/A$，$t=\gamma/G$。$s$ 在离零的固定紧段。实核的任一边值 $F^\pm(2st)$ 对 $s,t$ 作任意固定阶微分后均有一致上盖。大 $|t|$ 时直接对分母微分，小 $|t|$ 用光滑密度的边值。对 $\gamma$ 微分时 $\widehat h_+(\gamma)$ 只付与分布阶数相同的多项式，因为每阶乘的是固定紧支上的 $v$ 幂。故在实窗及其任意预定有限阶导数的 Fourier 反演中，对 $\alpha$ 分部 $j$ 次、对 $\gamma$ 分部 $k$ 次后，模至多
$$
         C_{j,k}\,R^{m_0}(1+A|u|)^{-j}
                     (1+\min(1,G)|v|)^{-k}.
$$
$m_0$ 可依赖 $m$、原分布阶数及预定实窗导数阶，独立于 $j,k$。确实每个 $\gamma$ 导数多付至多 $C\max(1,G^{-1})$，$\widehat\rho$ 的固定阶衰减可以在所有导数分配下使用。横格导数也只付预定固定幂。截断外至少一个新坐标的模在 $cR^\omega$ 以上，故足以支付所有所需图半范数。$v$ 的单侧支撑仍有固定余量，因滤波只在 $u$ 上卷积，另加的纵卷积宽度趋零。

两个 Gaussian 代表和反楔代表照前截至 $|t|\le\omega\log R$。正侧磁窗和另两枚负楔算子的支撑都紧含在
$$
        -1/(2c_A)<v<0,\qquad
              u+\delta_A>\frac{c_A(\xi-z)^2}{1+2c_A v}.
$$
确实 $c_A V_A=R^{-\omega}$，正侧格处 $c_A/R^2\le R^{-2\omega}/A$，而固定两测试在 $u$ 处至少有 $cR^{-\omega}$ 的余量。类空交换及实向量构造与[截锥稿 (5)–(6)](cap.md#同一负楔内的实向量)相同。特别是负侧磁窗仍与原 $C_-$ 的截断类空，真空两腿相等先在未作实空间截断的同一实偶滤波上使用。

对[截锥稿 (7)](cap.md#从推进尾到截锥荷尾)，取
$$
   w=e^{i\delta_A a}R_x^* T_A(f_i)y,\qquad
   Q=c_A a\big((Z-z)^2+h_a\big).
$$
此处只用粗上盖
$$
        \|(1+|B|)^n w\|\le C_n R^{m_1+2\omega n}                  \tag{5}
$$
且 $m_1$ 不依赖 $n$。说明如下。微分 $e^{i\delta_A a}$ 产生 $\delta_A a$，交换过代表和磁窗，每份转移因子 $\delta_A\alpha$ 只付 $C R^\omega$。余下 $a$ 导数可以移到原槽，代表的各次导数均有界。对磁窗的推进微分只作用在 $\theta(\alpha/A)$ 或 $\widehat h_+(\gamma)$，每次只付 $C_n(1+G)\le C_n R^\omega$。在 $(\alpha/A,\gamma/G)$ 的固定紧转移盒上作固定阶 Fourier 估计时，所需顺带导数的代价可取与 $n$ 无关的固定次幂。于是对 $T_A$ 的差用原始磁点图或实时间图即得 (5)。在 (4) 所限片上 $Q\ge c R^{2\epsilon-3\omega}$。故 (5) 代入截锥稿 (7) 后，$n$ 充分大就可支付预定逆幂及 $O(R)$ 个横格，证 (4)。

## 在极小转移处改变横频

对所留各带取
$$
           P_A=P\max(1,G^{-1/4}).
$$
在 $R$ 充分大时 $1\le P_A\le\sqrt A$。选固定正紧支光滑窗 $\tau$，使 $\varphi\tau$ 在 $\theta$ 正支撑的邻域为一。对 $T_A(f_0)P_Ly$ 的输出可精确插入 $\varphi(a/A)\tau(a/A)$，因原槽 $a/A\le L/A=o(1)$。去 $P_L$ 后保持两窗。用[截锥稿 (8)](cap.md#旋转回来的两份载波)于第一槽，将 $\tau(a/A)$ 移过 $R_x^*$ 只花 $C/A$。真空波的普通范数上盖为 $C\sqrt{P_A}$，故每一带的这份换位误差可并入 $O(A^{-1})$ 的壳余项。按 (4) 可将真剪切波限至 $\Lambda_a\le R^{-1+\epsilon}$。于是用 (3)，略去任意预定逆幂后，该带对两槽配对的费用乘回 $R^2$ 至多
$$
   C\frac{g(1/R)\log(2R)}R
    \left[
       G+\frac{R\sqrt G}{P_A}
          +G\sqrt{P_A}\,s(P_A R^{-1+\epsilon})
    \right]
    \begin{cases}
       G^{-d_0},& G\le1,\\
       G^{-N},& G\ge1 .
    \end{cases}
$$
对 $G\le1$，$s(P_A R^{-1+\epsilon})\le G^{-1/8}s_*(P R^{-1+\epsilon})$。故方括号后两项在乘 $G^{-d_0}$ 前各有 $G^{3/4}$，恰由 $d_0<3/4$ 给绝对可和。大端用 $N=3$ 即可。交换两原槽用相反的楔。加上与[单切线壳末节](../jet/shell.md#真空读数)相同的真空 Taylor 误差 $C_\epsilon R^{-3/4+\epsilon}g(1/R)$，证 (1)。在 $h$ 为分布时，真空误差只用额外固定 $b$ 负图支付 $\widehat h_+(b)$ 的多项式，截锥投影没有与该权交换。
