# 单位剪切在中间偶态锐能窗中的读数

沿用[单位切面的物理转移](cut-transfer-cone.md)，$T=e^{-H}$，$M_x$ 为下层或平移到同一坐标的上层点自旋。两个外态 $\Phi_f,\Phi_g$ 保留原磁窗和切口缓冲，$q=e_1$。上窗为下窗的法向镜像沿 $q$ 平移 $m_0R$ 格，$m_0=3/2$。令 $u_R^2=\chi_R/R^3,\ \delta_R=Ru_R^2$，$\gamma=\sinh(2\beta_c)/4$。取 $0\le w\le1$ 光滑紧支，在原点邻域恒一，$w_M(X)=w(X/M)$。下面在每枚面元的两个局部自旋之间用真正的谱投影。记 $v_x^f=M_x\Phi_f$，$\Pi(I)={\bf1}_{RH\in I}$，定义实带符号测度
$$
 \mu_{R,M}(I)=\gamma\sum_{x\in\mathbb Z^2} w_M(x/R)\,
 \mathrm{Re}\{\langle v_x^f,\Pi(I)v_{x+q}^g\rangle
                -\langle v_{x+q}^f,\Pi(I)v_x^g\rangle\}.
$$
$v_x^f,v_x^g$ 属自旋翻转偶扇区。单位剪切在这个切面权和偶能窗 $I$ 中的读数为
$$
 J_{R,M}(I)=\int_I R(e^{-e/R}-1)\,d\mu_{R,M}(e).                     \tag{1}
$$
相邻层在插入中相距一步。$I$ 取全部时，两个自旋乘子对易，使减一项逐面元消去，故 (1) 恰还原原单位剪切。 在单个谱带中，式 (1) 固定使用 $(T-1){\bf1}_{RH\in I}$；单独插入 $T{\bf1}_{RH\in I}$ 会多出 $R\mu_{R,M}(I)$。

对每个固定 $M,B$，在全部格距上有
$$
 |\mu_{R,M}|([0,B])+|J_{R,M}|([0,B])\le C_{M,B}\delta_R.              \tag{2}
$$
因此 $\delta_R\to0$ 时，在这个切盘中连锐能窗各部分的总变差都趋零。若 $\delta_R\to\delta_*>0$，采用[正分支的 Coulomb 二点及四点输入](mixed-cut-fluctuation.md)，记 $G(\lfloor RX\rfloor)/u_R^2\to c_*/|X|$。将下窗按距切口深度 $h>0$ 写为 $f(X,h)$；切向 Fourier 变换取 $\widehat f(k,h)=\int e^{-ik\cdot X}f(X,h)\,d^2X$。定义
$$
 A_f(k)=\frac{2\pi c_*}{|k|}\int_0^\infty e^{-h|k|}\widehat f(k,h)\,dh.
$$
则每个 $B>0$ 都有
$$
 \lim_{M\to\infty}\lim_{R\to\infty} J_{R,M}([0,B])
 =4\gamma\delta_*\int_{2|k|\le B}
       |k|\, k_q\sin(m_0k_q)|A_f(k)|^2\frac{d^2k}{(2\pi)^2}.        \tag{3}
$$
内层极限在上述正分支上取，锐谱端点 $B$ 无须避开任何例外集。右侧在 $0<B\le 2\pi/m_0$ 严格为正。再取 $B\downarrow0$，其首项是
$$
  \frac{\pi}{6}\gamma\delta_* m_0 c_*^2
         \left(\int f\right)^2 B^3+o(B^3).                            \tag{4}
$$
因此在正分支，物理能量与 $1/R$ 同阶的中间偶态确实携带原磁窗的有向通量。式 (3) 指定先在固定宏观切盘上测量，再扩大切盘的次序。

## 谱变差的上盖

需要把[单磁态的格上谱锥 (1)](cut-transfer-cone.md)用到 $v_x^a$ 所在的偶子空间。实际上同一证明适用于任意有界局部原自旋柱函数 $A$ 的 OS 态，且锥常数相同。将该文 (2) 的 $g(j,k)$ 换为 $\langle (\theta_n A)\tau_{jq+kn}A\rangle$，先固定支撑，$h$ 取其直径的充分大倍数。在离 $(0,2h)$ 的 $h/3$ 方块内，$n,n+q$ 两个方向各有 $ch$ 空层。两种镜下两个端态的范数由 $\|A\|_\infty$ 上盖，这用的是原自旋概率律。即使两簇形状不同也可按正转移表示矩阵元；格移整个第二簇时，纯 $l$ 阶差仍由 $\|A\|_\infty^2(Cl/h)^l$ 上盖。截断、两方向 Plancherel 和 $n$ 格点镜下的正谱矩证明照用。令 $h\to\infty$ 所得 $H\ge c|P_q|$ 的 $c$ 独立于固定的 $A$；局部柱函数稠密即可传至整个 OS 空间。特别可用于每个有限 $R$ 的磁窗与点自旋之积。

设 $S$ 为切向一步格移。令 $a'=R(S^{-1}-1)a$ 表示在外态上平移其磁测试再作差商。视磁窗为连续采样时这些差商是支撑一致的光滑函数，收敛到相应有号导数。精确地
$$
 v_{x+q}^{a}-v_x^{a}=(S-1)v_x^{a}+R^{-1}S v_x^{a'} .
$$
对 $I\subset[0,B]$，$\|(S-1)\Pi(I)u\|\le B\|\Pi(I)u\|/(cR)$。将 $\mu$ 中相同 $x$ 的项相消，再对任意谱分割使用 Cauchy–Schwarz 与正交性，得
$$
 |\mu_{R,M}|(I)\le C(1+B)\delta_R\,\rho_{R,M}(I),\qquad
 \rho_{R,M}(I)=\frac{1}{R^2u_R^2}\sum_x w_M(x/R)
        \sum_{a=f,g,f',g'}\|\Pi(I)v_x^a\|^2.                         \tag{5}
$$
对 $t>0$，$\int e^{-te}d\rho\le C_{M,t}$ 一致成立。确实，这些范数的热矩在整数传递步是原四磁点（其中两点涂抹）的矩；根间相隔 $tR+O(1)$ 法向格，内根与外源的距离有固定正缓冲。偶矩配对界逐个给 $C_t u_R^2$，对有号源取紧支包络；非整数传播用相邻整数在正谱测度中的上下夹逼。故 (5) 给 (2)。还可将 (5) 用于各单位谱区 $[j,j+1]$，以固定 $s<t$ 的热矩上盖 $\rho([j,j+1])\le C_{M,s}e^{s(j+1)}$。结果是 $e^{-te}d|\mu|$ 有一致可和的远能尾，可在以下 Laplace 极限中使用。

## 固定切盘的锐谱极限

记连续普通磁腿
$$
 b_a(X,t)=\int e^{ik\cdot X-t|k|} A_a(k)\frac{d^2k}{(2\pi)^2},
 \qquad A_g(k)=e^{-im_0 k_q}A_f(k).
$$
$t$ 是内层和外态间附加的宏观传播距离。在正分支，考察 $d\mu$ 的 Laplace 变换。先取传播步为最接近 $tR$ 的整数。具有 $w_M$ 的有限切盘只采样无碰撞紧集；原有[矩形剪切的连通核一阶差 (3)–(4)](rectangle-shear-response.md)给出，两取向的连通差逐面元为 $o_{M,t}(u_R^2/R)$。这里两内根间法向投影为 $tR+O(1)$，切向一步差可由 $n+q,n$ 两种有纵深的差相减求得。相应证明对每个固定 $t>0$ 都适用，将外窗随两内层向外平移即可保持原外态。整数取整对 Laplace 极限无影响：在任意 $e\le L$ 的误差为 $O_{t,L}(R^{-1})$，余下由 (5) 的指数加权远尾支付。

局部对角配对乘双外磁积的真空项在两取向完全相同。自己的外磁端接同侧内根的配对独立于传播距离，在谱中位于 $e=0$。另一个交叉配对越过传播间隔。将磁腿的切向一步移到光滑磁窗，乘回 $R$ 后收敛至其导数。由此 Laplace 极限为
$$
 \gamma\delta_*\int w_M(X)
  \{b_f(X,0)\partial_q b_g(X,0)-\partial_q b_f(X,0)b_g(X,0)
   +\partial_q b_f(X,t)b_g(X,t)-b_f(X,t)\partial_q b_g(X,t)\}\,d^2X .
                                                                         \tag{6}
$$
(5) 给有号测度在紧集上的相对紧性和 Laplace 唯一性，故 (6) 确定局部弱极限。还须排除锐端点附近符号相消的集中。对此使用 (5) 中的正测度。$\rho$ 的极限热矩是 $\sum_a\int w_M(X)$ 乘
$$
     b_a(X,0)^2+b_a(X,t)^2+\frac{c_*}{t}\,Q_{aa}(t)
$$
的 $d^2X$ 积分，$Q_{aa}(t)$ 是两外窗的连续二点（上下镜像并多传播 $t$）。这是相同三类 Wick 配对，差商窗以其连续极限代入。$Q_{aa}$ 是 $e^{-t|k|}$ 对连续切向动量密度的积分，$c_*/t$ 是常数能量密度的 Laplace 变换。每条 $b_a$ 的有号能量测度由 $A_a(k)e^{ik\cdot X}d^2k/(2\pi)^2$ 经 $k\mapsto|k|$ 推前，只有绝对连续密度；$1/|k|$ 在二维局部可积，法向缓冲支付其无穷远尾。两个此类 Laplace 函数之积对应卷积。故除 $b_a(X,0)^2$ 的零点原子外，$\rho$ 的极限在正能量上无原子。由正测度弱收敛及 (5)，$B>0$ 附近宽度趋零的谱区对 $\mu$ 的总变差趋零（先取 $R$ 上极限）。这一步允许在 (6) 施加锐截断。$R(e^{-e/R}-1)\to-e$ 在 $[0,B]$ 一致，并消去零点原子。对固定切盘得到
$$
 \lim_R J_{R,M}([0,B])=-\gamma\delta_*\int w_M(X)d^2X
    \int_{|k|+|l|\le B} (|k|+|l|) i(k_q-l_q)e^{i(k+l)\cdot X}
         A_f(k)A_g(l)\frac{d^2k\,d^2l}{(2\pi)^4}.                    \tag{7}
$$

## 扩大切盘与恢复原配对

在 (7) 中 $w_M$ 的 Fourier 变换构成总质量为一的近似单位（采用 $d^2p/(2\pi)^2$）。被测函数是固定 $p=k+l$ 的内积分；它在 $p=0$ 连续。为核对红外端点，在有界域其绝对被积函数至多为 $C[1+|k|/|p-k|+|p-k|/|k|]$。先剔除 $|k|$ 或 $|p-k|$ 小于 $\eta$ 的区域，其代价在 $|p|\le\eta$ 时为 $O(\eta^2)$。余域用支配收敛，$2|k|=B$ 的圆周为二维零测集。故令 $M\to\infty$ 可代入 $l=-k$。利用镜像平移的相位即得 (3)。小 $k$ 时 $|k|A_f(k)\to2\pi c_*\int f$，$k_q\sin(m_0 k_q)=m_0 k_q^2+O(|k|^4)$，极坐标积分给 (4)。

$B\to\infty$ 时 (3) 的积分绝对收敛，其值是全切面原交叉配对 $W_1$ 在同一分支的极限：在物理两条普通磁腿之间取法向一步差和切向一步差，对应 Fourier 乘子为 $-(|k|+|l|)$ 及 $i(k_q-l_q)$，同 (7)；也可直接用[原两点平面卷积 (2)–(3)](fixed-shift-spectrum.md)。在 $\delta_R\to0$ 分支则以 (2) 及 $W_1=O(\delta_R)$ 即可。特别可取一列 $M_R,B_R\to\infty$ 充分缓慢，使**同一个扩大切盘**的锐投影满足 $J_{R,M_R}([0,B_R])=W_1+o(1)$（在所取分支或用子列紧性作对角选择）。此时准确的 Ward 缺口是该切盘内 $RH>B_R$ 的互补读数，加切盘外按 $1-w_{M_R}$ 的原完整通量，二者须合计为 $\mathcal C_R/r-W_1+o(1)$。固定格距下在无穷切面直接插入锐谱投影、再求热力学极限所需的一致空间尾，此处仍待控制；(2) 用的是先固定宏观切盘的次序。

## 每个切面格点上的真实正偶谱

上述有向读数可与每个原格点的正谱质量对照。在同一非零接触尺度，存在 $a,b,c,C>0$ 和固定充分大的 $M_0$，使
$$
 c u_R^2\le \|{\bf1}_{a\le RH\le b}M_x\Phi_f\|^2\le C u_R^2
               \qquad (|x|_\infty\ge M_0 R).                          \tag{8}
$$
对镜像平移的 $g$ 同理。在[带有盒质量幂比较的非零接触记录尺度](source-layer-cancellation.md)，(8) 对**全切面每个 $x$** 成立，常数仍独立于 $x$。本节使用原两点的滑动红外界、四源 switching 和接触谱质量，允许 $\delta_R\to0$。

令 $F_x(j)=\langle v_x^f,T^jv_x^f\rangle-|\langle\Omega,v_x^f\rangle|^2$，它是去掉真空向量后的正谱热矩。对一对实际外端，两个簇各为一个内自旋和一个外自旋。四源 switching 把簇间协方差从下控制为两份交叉配对之差的绝对值，[原四点行列式下界](paired-source-layer.md)。按正窗求和，得
$$
 G(jn)\langle\Phi_f,T^j\Phi_f\rangle - V_{f,j}(x)^2
 \le F_x(j)\le G(jn)\langle\Phi_f,T^j\Phi_f\rangle + V_{f,j}(x)^2,
 \quad V_{f,j}(x)=\langle M_x\Omega,T^j\Phi_f\rangle .               \tag{9}
$$
上界是 Lebowitz 不等式。对 $j=R$，[非零磁接触的正谱带 (7)](cut-transfer-cone.md)使第一项 $\ge c u_R^2$；这用到原点自旋的谱质量及磁外态自身的质量。$|x|_\infty\ge M_0R$ 时滑动红外给 $|V_{f,R}(x)|\le C u_R/M_0$。故在此区 $F_x(R)\ge c' u_R^2$。

若要包括磁窗正投影之内的全部面元，在带记录比较的尺度使用 $\chi_{\lfloor tR\rfloor}\le C t^{d_*}\chi_R$，$d_*>1$。给定小常数 $s>0$，滑动盒估计使 $\chi_{\lfloor sR\rfloor}\ge c s^2\chi_R$。再选 $0<t\ll s$ 使内盒 $\chi_{\lceil tR\rceil}$ 至多是后一量的一半。内外盒质量差至多为 $C s^3R^3 G(\lfloor tR\rfloor n)$，由 MMS 及轴向单调性。于是 $G(\lfloor tR\rfloor n)\ge (c/s)u_R^2$。对 $0<t\le1$，$\langle\Phi_f,T^{\lfloor tR\rfloor}\Phi_f\rangle\ge c_1>0$；另一方面 $|V_{f,\lfloor tR\rfloor}(x)|\le C u_R$ 对全平面成立。先取 $s$ 足够小，(9) 即在全部面元给出 $F_x(\lfloor tR\rfloor)\ge c_2 u_R^2$。

固定刚得到的 $t>0$（只在远区时取 $t=1$）。(9) 给 $F_x(\lfloor tR/2\rfloor)\le C_tu_R^2$。若 $L\ge2$，以滑动红外分别上盖跨 $LR$ 距离的每条腿，$G(\lfloor LR\rfloor n)\le C u_R^2/L$，外窗间配对至多 $C/L$，$V_{f,\lfloor LR\rfloor}\le C u_R/L$，一致于 $x$。所以 $F_x(\lfloor LR\rfloor)\le C u_R^2/L^2$。在 $F_x(\lfloor tR\rfloor)$ 的正谱积分中，$RH<1/L$ 的部分至多为 $e C u_R^2/L^2$；$RH>b$ 的部分至多为 $C_t e^{-tb/3}u_R^2$。先取常数 $L$ 大，再取 $b$ 大，余下 $a=1/L\le RH\le b$ 至少承担当初热矩的固定份额。反向由同一带上的 $e^{-\lfloor tR\rfloor H}\ge e^{-tb}$ 和 (9) 得到上界，证得 (8)。

特别地，每个充分大的记录格距上，即便去掉一个任意大的有限切盘，(8) 的正偶谱质量对剩余格点求和仍为无穷。在正面积固定宏观切块内，该质量之和为 $\Theta(R^2u_R^2)=\Theta(\chi_R/R)$。因此以两侧正谱范数分别作三角上盖确实失去整面有向抵消；(1) 中的切向一步和 $(T-1)$ 同时保留才能取得 (2) 的尺度。

## 逐能窗与原奇磁接触比较

在两张相邻切层之间的物理奇态 $\Phi_f$ 上，将既定接触限于 $RH\le b$，记作
$$
 \mathcal C_R^{\le b}=R\int_{RH\le b} e^{-H}\sin P_q\,
                                  \sin(m_0 R P_q)\,d\mu_f(H,\boldsymbol P).
$$
这是[原磁外态的接触谱](cut-transfer-cone.md)的锐截断。在上述正分支，对每个 $b>0$ 都有
$$
 \lim_{M\to\infty}\lim_R J_{R,M}([0,2b])
                 = 2\gamma L_c\,\lim_R \mathcal C_R^{\le b}.          \tag{10}
$$
$L_c$ 是[原两点层差系数](fixed-shift-spectrum.md)。为证，只需从原两点计算 $\Phi_f$ 在 $(RH,R\boldsymbol P)$ 的极限正谱测度。其 Laplace–Fourier 变换是两磁窗在法向再隔 $\lfloor tR\rfloor$ 步、切向再平移 $\lfloor RZ\rfloor$ 格的实际二点和。该和收敛至相同两窗的 Coulomb 卷积；正的法向缓冲和外态谱锥给能量、动量的一致紧性与取整误差 $o(1)$。因此在联合谱中，极限支撑于 $e=|k|$，其切向正测度为
$$
 \frac{2\pi c_*}{|k|}\left|\int_0^\infty e^{-h|k|}
                       \widehat f(k,h)\,dh\right|^2\frac{d^2k}{(2\pi)^2}.
$$
对 $b>0$，边界 $e=b$ 质量为零；接触乘子在此带上一致趋于 $k_q\sin(m_0 k_q)$。将 (3) 中 $B=2b$ 的被积函数与这份接触逐动量比较，它们之比的常系数为 $8\pi\gamma\delta_*c_*=2\gamma L_c$，用到原格经典单位 $RG(RX)\to L_c/(4\pi|X|)$。恒等式保留原窗的全部 Fourier 权。

沿 $\mathcal C_R\ge c_0>0$ 的尺度，[外态能量尾 (5)](cut-transfer-cone.md)与 $R|P_q|\le RH/c$ 给某个**固定** $b$ 使 $\mathcal C_R^{\le b}\ge c_0/2$。在每一正分支上，(10) 使这份奇接触减去 $r$ 倍相应锐偶带读数的极限为 $(1-2r\gamma L_c)\lim_R\mathcal C_R^{\le b}$，严格大于其接触的 $1/25$。[已固定的数值下界](fixed-shift-spectrum.md) 在 $\delta_R\to0$ 的分支，不用 Coulomb 输入，(2) 使同一固定偶带读数依次取极限后为零，原奇接触锐带仍至少承担 $c_0/2$。因此，两支都可在有限的宏观能宽中辨出同一原单位剪切与接触的正缺额。原完整 Ward 还容许其余偶态及扩大切盘外的读数补回这一缺额，并与奇接触其余能量段一同匹配。

## 扩大切面内可统一剔除的软偶态

这里始终对 (1) 中的 $(T-1)$ 作锐投影。对于单独的 $T$ 项，谱截断后逐面元的等时对易消去不成立。令 $P_\Omega$ 为真空向量的投影。对任意 $0<b\le1$，包括有号差商在内的四个窗，都满足
$$
 \sup_x\|\Pi([0,b])(1-P_\Omega)v_x^a\|^2\le C u_R^2 b^2 .
$$
确实，取 $j=\lceil R/b\rceil$。在 (9) 的上界中可把有号测试换成其绝对值：展开逐对根的真空减除协方差，用 GKS 保证非负，再用四点配对上界。法向距离至少 $j$，滑动红外界使 $G(jn)\le C b u_R^2$，两外窗配对至多 $Cb$，跨面单腿至多 $C b u_R$。去真空热矩因而至多 $C b^2u_R^2$，锐带上的热权至少是 $e^{-2}$。这些估计对差商窗的一致紧支包络同样成立。

(5) 的证明可在 $1-P_\Omega$ 上重复，因它与转移及切向平移均交换。$P_\Omega$ 的贡献被 (1) 的乘子严格消去，且此乘子在 $[0,b]$ 上的绝对值至多 $b$。半径 $L\ge C_0R$ 的切盘最多有 $CL^2$ 个面元，故
$$
 |J_{R,L/R}|([0,b])\le C\delta_R(L/R)^2 b^3 .
$$
这控制整个软带的总变差，可以任意挑选其中的 Borel 子集。另一方面，真电流在切盘外的绝对尾至多 $C R\chi_R/L^2$，[逐面元的空间尾 (5)](translation-current-estimate.md) 也适用于平滑切盘的互补权。以 $N_1$ 表示完整物理剪切，取 $L\asymp R^{5/4}b^{-3/4}$，相加得
$$
 \left|N_1-J_{R,L/R}((b,+\infty])\right|
        \le C\delta_R\sqrt{R b^3}.                                      \tag{11}
$$
无穷能端点包含 $T$ 的可能零谱投影。例如取 $b=R^{-1/2}$、$L\asymp R^{13/8}$，(11) 在全部尺度给 $O(\delta_R R^{-1/4})=o(1)$。这以原 Ward 绝对精度同时剔除了切盘外的完整通量和切盘内 $H\le R^{-3/2}$ 的补偿读数。固定正宏观能窗之外的真实偶态合计仍须估计。

采用[整片外区的逐面元避让估计 (1)](cut-exterior-avoidance.md)，令 $s_R=\epsilon(\lfloor cR\rfloor)+R^{-1/2}$，其中 $c$ 选得足够小。上一估计的两笔费用之和还可取为
$$
 C\delta_R\left[(L/R)^2 b^3+\sqrt{s_R}\,R^3/L^2\right].
$$
在 $0<b\le1$ 取 $L\asymp R^{5/4}s_R^{1/8} b^{-3/4}$，则 $L/R\to\infty$，得到
$$
 |N_1-J_{R,L/R}((b,+\infty])|\le C\delta_R s_R^{1/4}\sqrt{R b^3}.  \tag{12}
$$
特别取 $b_R=R^{-1/3}s_R^{-1/12}$，有 $b_R R^{1/3}\to\infty$，半径可用 $L_R\asymp R^{3/2}s_R^{3/16}$。在全部合法尺度上，$H\le b_R/R$ 的切盘内补偿读数与切盘外完整通量的两笔绝对费用合计仅为 $O(\delta_R s_R^{1/8})=o(1)$。如某条子列另满足 $\delta_R s_R^{1/4}\sqrt R\to0$，(12) 还允许 $b\in(0,1]$ 固定；此时使用同一扩大切盘即可，无需先后两个极限。
