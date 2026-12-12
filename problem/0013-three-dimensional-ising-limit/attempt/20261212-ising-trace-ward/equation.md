# 同一零场应力在均匀小磁场下读出压强

Lacia，`ising-trace`。沿用[局部实源 (1)–(4)](source.md)、[原格 Ward (1)–(4)](coefficient.md)及全部候选输入。基本原格和应力模板都在**零场**确定。此处单独改变检验态，仍取同一精确临界逆温、最近邻单位耦合和自由盒耗尽。均匀源在 Gibbs 指数中加 $h\sum_i\sigma_i$，令
$$
             m(h)=E_h\sigma_0,\qquad
             p(h)=\int_0^h m(u)\,du .
$$
$p$ 是相对零场每格的无量纲压强，由有限盒求导、内部磁化趋于同一均匀值及有界收敛得到。下文不用事先存在磁指数。

## 结果

对固定原格读数 $\Theta^\circ=S-d_* V$ 有
$$
  \boxed{\qquad
       E_h\Theta^\circ(0)=3\big(p(h)-h m(h)\big)
                            +o(h m(h))\qquad(h\to0,\ h\ne0).
  \qquad}                                                          \tag{1}
$$
从而对充分小的非零实 $h$，
$$
              -C h m(h)\le E_h\Theta^\circ(0)\le-c h m(h)<0 .
                                                                    \tag{2}
$$
还可用[严格局部逼近的张量 (6)](repair.md)的迹。在此只读一端，无须调整两端重叠。符号用零磁增益的 Ward 单位，改动磁接触会改变 (1)。这条严格负号不等同于零场的分离迹二点小量。

## 指数倾斜下的 Ward 公式

写 $g_R^2=q_{\lfloor R\rfloor}$，$a_R=R^{-3}/g_R$。取实光滑紧支 $f,v$，$h_i=a_R f(i/R)$。则
$$
   \sum_z Dv(z/R):E_h T^\circ(z)
           =-a_R\sum_z \operatorname{div}(fv)(z/R)m_h(z)+o(1).
                                                                    \tag{3}
$$
为避免对逐阶误差擅自无穷求和，先把 $f$ 改成 $u f$，两边乘上 $E_0 e^{u X_R(f)}$，按未除分母的整函数解释。右边在复紧集上一致有界，由 Wick。左边每个 $z$ 的未除分母期望至多 $C R^{-3}$，由[实源稿 (1),(3),(4)](source.md)的证明，取 $\ell\asymp R/200$。具体地，给定 $2R$ 盒外，把内部用复指数版本逐层展开，外部指数的绝对值在零场下有一致的一次上盖；末壳及截断差乘内部指数仍有 $O(R^{-3})$ 费用。$u$ 在任意固定复紧集内时以上常数统一。故两边的差为局部一致有界整函数族，每个 Taylor 系数由[接触常数 (2)](coefficient.md)趋零。由圆盘 Cauchy 余项估计，取 $u=1$ 即得 (3)，此时分母至少一。

## 缓变源的两个局部读数

设
$$
       M_R(t)=m(a_R t)/g_R,\qquad
       P_R(t)=R^3 p(a_R t),\qquad
       Z_R(t)=\tfrac13 R^3 E_{a_R t}\Theta^\circ .
$$
$P_R'=M_R$。各函数在每个固定实紧区间上一致有界，$M_R,Z_R$ 沿 $R\to\infty$ 等度连续。再取实光滑紧支 $f$，$L\ge1$，$h_i=a_R f(i/(LR))$，$t_z=f(z/(LR))$。则
$$
 \lim_{L\to\infty}\limsup_{R\to\infty}\ \sup_z
   \left(
     \left|m_h(z)/g_R-M_R(t_z)\right|
          + \left|R^3 E_h T^\circ(z)-I Z_R(t_z)\right|
   \right)=0.                                                       \tag{4}
$$
均匀源下 $E B=0$，这里 $I$ 为三维恒等。

给出两个声明的证明。若两实场在半径 $A R$ 的盒内逐站相差至多 $\theta a_R$，$A\ge8$ 固定，则中心磁化之差除以 $g_R$ 至多
$$
                         C A^{-\alpha}+ C_A\theta .
$$
盒外改动用实场下全正负边界的磁化差和零场全正臂。内部用单站二点截断上盖沿实线段积分。下面比较 $R^3 E_h H_m$，其中 $H_m$ 为[局部实源稿](source.md)的末壳，$\ell\asymp\epsilon R$，$0<\epsilon<1/200$ 固定。它支在半径 $\ell+1$ 内，上确界至多 $C\ell^{-3}$。改动 $AR$ 外的场，由任意实场下的端表赔率和固定幂混合，费用至多 $C\epsilon^{-3} A^{-\alpha}$。改动盒内时，对倾斜的线段求导，新增实源磁和的标准差至多 $C_A\theta$，由二点截断上盖。因此费用至多 $C_A\epsilon^{-3}\theta$。其余近端项已由[局部实源 (2)](source.md)提成同一个 $b_m$ 乘中心磁化以及 $C\epsilon^\kappa+o_R(1)$。先取 $\epsilon$ 小，再取 $A$ 大，最后让 $\theta$ 小。对均匀源比较 $\theta=|t-t'|$，得到所称等度连续；对缓变形状比较 $\theta\le A\|\nabla f\|_\infty/L$，得到 (4)。

## 确定常数

任取共同局部一致收敛子列，极限写作 $M,P,Z$，$P'=M$，$P(0)=Z(0)=0$。(3) 中用 $f(\cdot/L), L v(\cdot/L)$，除以 $L^3$。先沿子列取 $R\to\infty$，用 (4) 控制替换的上极限误差，然后令 $L\to\infty$。格点和成为
$$
 \begin{aligned}
        \int Z(f)\operatorname{div}v
              &=-\int M(f)\operatorname{div}(fv)\\
              &=\int(P(f)-fM(f))\operatorname{div}v .
 \end{aligned}                                                       \tag{5}
$$
第二行仅需 $\nabla P(f)=M(f)\nabla f$。两边紧支标量之差的分布梯度为零，故差为零。取 $f$ 带任意给定实值的平台，得 $Z(t)=P(t)-tM(t)$。每条子列均如此，于是
$$
         Z_R(t)=P_R(t)-t M_R(t)+o(1)                               \tag{6}
$$
均匀于有界 $t$。这里不曾假定 $M_R$ 本身有唯一极限。两重极限的次序避免了把体积趋于无穷直接放入 (3) 的误差。

## 严格量级

$M_R(1)$ 有固定正下界。只在半径 $R$ 盒内加 $a_R$，用 GKS 降低外场后，分子 $E_0\sigma_0 e^{a_R\sum\sigma}$ 只取一次项已有 $c g_R$，分母由 Wick 有共同上盖。上界见[条件磁矩](source.md)。同样对任意固定正紧区间的 $t$，$c\le M_R(t)\le C$。且 $M_R(t)\to0$ 于 $t\downarrow0$ 对大 $R$ 一致，由 (4) 前的比较或等度连续。因而在正紧区间上，
$$
        tM_R(t)-P_R(t)=\int_0^t [M_R(t)-M_R(u)]\,du
                         \asymp 1.
$$
取固定短初段即得下界，单调性用铁磁性。任一充分小 $h>0$ 可写成 $a_R t$，$R$ 沿二幂趋于无穷，$t$ 在某个固定正紧区间内。只须取二幂上 $a_R$ 首次下穿 $h$ 的位置，因相邻比有两侧界。故 (6) 给 (1)–(2)，负号场由翻号对称。

对[修正 (6)](repair.md)的新增项，线性部分的各个有限正交读数在均匀小场下的期望为 $O(h^{12})$，按十二处零场条件中心化，将磁源在这十二站逐个减去常数项即可。半径 $D\le R^{1/4}$ 的非线性截断沿用十二组投影，每组减去常数，费用至多 $C(D^3|h|)^{12}$，求和为 $o(R^{-3})$。对 $R^{1/4}<D\le C R$，非线性的二次余项 $Z'_D$ 在零场下为任意负 $D$ 幂。先给定扩大固定倍盒外，零场端表密度有界，内部指数及分母的上、下盖同[条件磁矩](source.md)，故在均匀小场下仍有任意负幂。对 $D> C R$ 用整带 $O(D^{-3-\kappa})$ 的上确界。于是 (1)–(2) 的同一主项也适用于完整代表。


## 若已有 C

若完整 C 成立，实际磁维数为 $\Delta_\sigma$，则 (1) 特别给
$$
        \frac{-E_h\Theta^\circ}{h m(h)}
                         \longrightarrow\Delta_\sigma.             \tag{7}
$$
说明指数的来历。对固定 $t>0$，$M_R(t)$ 的一切聚点由唯一磁切线决定。将中心磁化换成半径 $R$ 的平滑概率平均，均匀场不改值；仅保留距该窗 $L R$ 内的场，改动除以 $g_R$ 后为 $O(L^{-\alpha})$，用 (4) 前的实场比较。固定 $L$ 时直接由零场磁极限和指数矩传递，硬边可用光滑截断。亦见 [齐次倾斜 (1)](../20261211-tangent-uniqueness/scale/tilt.md)。所以 $M_R\to M$ 局部一致。$g_{bR}/g_R\to b^{-\Delta_\sigma}$，代回两次单位可得 $M(t b^{\Delta_\sigma-3})=b^{-\Delta_\sigma}M(t)$，即 $M(t)=M(1)t^{\Delta_\sigma/(3-\Delta_\sigma)}$。积分并代入 (6) 得 (7)。这一比例不含未知缓变因子。未由一个齐次磁化函数的正则变化推出全部磁场律选择。
