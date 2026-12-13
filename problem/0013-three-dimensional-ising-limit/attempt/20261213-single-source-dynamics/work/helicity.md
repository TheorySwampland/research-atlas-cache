# 超线性质量和大自旋谱恢复光线内部位置

## 公式

题定最近邻三维临界 Ising 的任意实际磁切线。以下为纸面候选，使用下列上游候选及其前件。取去真空的正质量内部偶空间 $\mathcal K$，$M$ 为物理质量，$S$ 为静止自旋，$J=MS$。位置算子值概率记为 $G_h=P(h)$，各 $G_h$ 强对易，在共同谱上 $P$ 是居中概率。与[转动稿](trace.md)及 07 端相同，自旋符号取反向零旋转为 $N$ 时 $J=bN-ib(k\partial_b+a\partial_k)$ 的约定。以下既不用零双迹，也不用回归测度或尺度协变。

令 $L>0$，$e_\pm(x)=e^{\pm iLx}$，$D_L=(L^2+M^2)^{1/2}$。定义从 $\mathcal K$ 到两份 $\mathcal K$ 的有界算子
$$
       B_L w=2^{-1/2}\big(MG_{e_+}D_L^{-1}w,
                             MG_{e_-}D_L^{-1}w\big) .
$$
在两份输出上以相同方式作用的算子仍用原来的记号。则有下列极限，$\varphi$ 为任意有界连续函数，$C<\infty$ 固定，
$$
 \boxed{\begin{aligned}
    B_L^*\varphi(2S/M) B_L&\longrightarrow G_\varphi \quad(\text{弱算子}),\\
    \mathbf1_{M\le CL}B_L&\longrightarrow0,\qquad
    \mathbf1_{|S|\le C M\,\varepsilon_L}B_L\longrightarrow0
                                      \quad(\varepsilon_L\downarrow0).
 \end{aligned}}                                                    \tag{1}
$$
第二行是强算子极限，最后一个投影即 $|S|/M\le C\varepsilon_L$。特别有 $B_L^*B_L\to1$（强算子） 及 $\mathbf1_{|S|\le CL}B_L\to0$。在这些波上，质量和绝对自旋都比横向调制频率更快地逃向无穷。对任意 $w$，谱分布 $\langle B_Lw,\mathbf1_{2S/M\in dx}B_Lw\rangle$ 弱收敛到 $\langle w,P(dx)w\rangle$。下面 (15) 还有输出波的强逼近。一次抽样取回后，可在各自的弱极限已经取完后相乘。未声称同一个 $L$ 上的压缩乘积有相同极限。

采用以下前提。

* 02 [内部质量型 (1)–(2)](../../20261211-ising-c4-02-entropy/review/internal.md)、[有界剖面通量与单位换算](../../20261211-ising-c4-02-entropy/balance/ward.md)，07 [反向零旋转 (2)](../../20261211-ising-c4-07-radial-comparison/commutator/spin.md) 及其标架。使用真实光面 $H_g=bP(g(Y+\cdot))$，$Y=i\partial_k$。正质量分解的外动量为 $a,b,k$，$2ab=M^2+k^2$，测度在常数因子外为 $dk\,db/b$。
* 07 [互异位置联合绝对连续](../../20261211-ising-c4-07-radial-comparison/commutator/density.md) 的[逐切线版](../../20261211-conformal-locality/marginal/fiber.md)，02 [无原子 (1)](../../20261211-ising-c4-02-entropy/infinite/exclude.md) 及[逐扇区范围](../../20261211-ising-c4-02-entropy/infinite/scope.md)。第一条在离开对角线时已给出有限次抽样的联合绝对连续性，第二条排除余下的对角质量。此处用整个内部偶空间上的结论。
* [实时间楔与半圈](../../20261211-ising-kac-fold/modular/wedge.md)、02 [两种有界代表 (7)](../../20261211-ising-c4-02-entropy/audit/disjoint.md)、[对楔半线 (4)](../../20261211-ising-c4-02-entropy/pencil/aperture.md)、[半线截断与守恒表](../../20261211-ising-c4-02-entropy/pencil/tally.md)、08 [实时间应力 (1)–(4)](../../20261211-ising-c4-08-even-spectrum/operator.md)。包括单条切线真空应力偏振的质量谱上盖 $\rho([0,m])\le C m$，见 02 [应力谱取商](../../20261211-ising-c4-02-entropy/track/quotient.md)。不要求连续的谱密度。

## 1. 普通范数和动能去向不同

对任意固定有界 Borel 函数 $h$，有
$$
                    G_{h e_\pm}\longrightarrow0
                          \quad\text{强算子}.                       \tag{2}
$$
事实上平方范数在两次抽样上积分 $\bar h(x)h(y)e^{\pm iL(y-x)}$。由上述两项输入，给定有限向量权后的 $(x,y)$ 联合测度绝对连续。用 Riemann–Lebesgue 即得。这一步加强结果库 `position-fourier-weak-limit` 的单次抽样弱极限，使用了该记录以外的前提。

对固定光滑有界且各阶导数有界的 $h$ 和 $v\in\mathrm{Dom}\,M$，记
$$
           W_L(h)v=\frac1{\sqrt2 L}
               (M G_{he_+}v,M G_{he_-}v).
$$
质量型给出
$$
   \|W_L(h)v\|\le C\big[(\|h\|_\infty+L^{-1}\|h'\|_\infty)\|v\|
                              +L^{-1}\|h\|_\infty\|Mv\|\big].        \tag{3}
$$
例如把实部和虚部分别除以 $2\|h\|_\infty$，以所得乘子 $U$ 和 $\sqrt{1-U^2}$ 作平方和，其质量平方之和等于原质量平方加上两个梯度平方，后者由一阶导数上盖。见[中心窗稿](center.md) (3) 之前。故 $B_L$ 一致有界，且在 $\mathrm{Dom}\,M$ 上
$$
              \|B_Lv-W_L(1)v\|\longrightarrow0 .                   \tag{4}
$$
将 (3) 用于 $(LD_L^{-1}-1)v$ 即可。由 (2) 得 $\|\mathbf1_{M\le CL} W_L(h)v\|\to0$。此处若直接以普通范数代替动能，所有位置读数都会丢失。

对实光滑有界 $h$ 及其有界导数，另记 $B_L(h)w=W_L(h)LD_L^{-1}w$，故 $B_L=B_L(1)$。有强算子极限
$$
                    B_L(h)^* B_L(h)\longrightarrow G_{h^2}.        \tag{5}
$$
先取 $v\in\mathrm{Dom}\,M^2$，$\|w\|\le1$，$u=LD_L^{-1}w$，则 $\|u\|\le1,\ \|Mu\|\le L$。写 $f_1=h\cos Lx,\ f_2=h\sin Lx$。由 (3)–(4) 的同一论证，在第二槽以 $W_L(h)v$ 代替 $B_L(h)v$ 的误差为 $o(1)$。所余配对是
$$
 \begin{aligned}
    L^{-2}\sum_i\langle M G_{f_i}u,M G_{f_i}v\rangle
      =L^{-2}\sum_i \big(&\langle u,\Gamma(f_i,f_i)v\rangle\\
        &+\tfrac12\langle Mu,M G_{f_i}^2 v\rangle
         +\tfrac12\langle G_{f_i}^2 u,M^2v\rangle\big),           \tag{6}
 \end{aligned}
$$
其中 $\Gamma(f,f)=P((f')^2)-P(f')^2$。按 (2)，$G_{f_i}v=o(1)$，同样 $L^{-1}G_{f_i'}v=o(1)$。质量型给
$$
    \|M G_{f_i}^2 v\|^2
       =\Re\langle M^2v,G_{f_i}^4 v\rangle
                 +4\langle G_{f_i}v,\Gamma(f_i,f_i)G_{f_i}v\rangle
       =o(L^2) .
$$
故 (6) 后两项一致可略。第一项用 $(f_1')^2+(f_2')^2=L^2 h^2+(h')^2$，及 $LD_L^{-1}\to1$ 强收敛。由 (3) 的一致有界性延拓即得 (5)。使用两个相反调制避免了虚的反对称配对项。对实 $h,k$ 极化 (5) 只直接给出 $B_L(h)^*B_L(k)$ 及其伴随的平均，不能由此单独去掉一项。

## 2. 稠密的双楔输入

以下导出高质量角谱的关键关系。先把内部向量取自如下稠密族。令 $A_*$ 为右楔 $u<0<v_{\rm null}$ 内的紧局域有界 Hermitian 偶测试，经紧支 Poincaré 磨光。$V_s$ 为该楔的纵向推进，$p$ 为任意固定宽度的归一实 Gaussian。按 02 [双代表 (7)](../../20261211-ising-c4-02-entropy/audit/disjoint.md) 在原点楔取
$$
 A_+=\int p(s)V_s A_* V_s^* ds,\qquad
 A_-=J_W\left(\int p(s-i\pi)V_s A_* V_s^* ds\right)J_W .
$$
$J_W$ 是楔模共轭。由半圈公式，$A_+\Omega=A_-\Omega$。楔稿证明的 $J_W$ 为纵向反射合成复共轭，因而被积的紧局域测试分别在对置的开楔内。具体可取实时间磁网的紧局域测试，用楔稿的反射对面乘法、平移及实标量场的作用，故也反射其有界谱截断生成的局域网。对置测试仍然群光滑。在这两份代表上再同时作一枚横向平移卷积，Fourier 窗 $\chi\in C_c^\infty$，允许复线性组合。仍记结果为 $A_\pm$，令
$$
                    x=A_+\Omega=A_-\Omega,\qquad D_0=A_--A_+ .
$$
$D_0$ 杀真空，各固定阶平移和 Lorentz 导数均有界。确实推进轨道上每个固定阶群导数只付固定指数 $e^{C|s|}$，横向平移只付多项式，皆被两核吸收。截到紧参数段时各份代表均为有限余量的楔内局域测试，撤去截断在任意固定阶群导数范数中收敛。$x$ 具有任意阶普通能量图且 $k$ 紧支，去掉真空分量不影响后文，可预先中心化 $A_*$。

对 $\psi\in C_c^\infty(0,\infty)$ 取
$$
       \mathcal L y=\int \psi(b)y(b,k)\,dk\,db/b,\qquad
                  v=\mathcal L (b x).
$$
此处 Fourier 归一令 $Y=0$ 的取值为 $k$ 积分，或把相同常数计入 $\mathcal L$。$b$ 在正紧段，$k$ 在固定宽度的任意平移带上时 $\mathcal L$ 的范数有共同上盖。$v$ 在所有质量图中。这样的 $v$ 的复张成稠密。若 $w$ 与所有 $v$ 正交，先让 Gaussian 宽度趋零，再取所有 $\chi,\psi$，则 $w$ 乘任意乘积型紧支外窗都与右楔偶测试的真空向量正交。后者稠密，见楔稿半圈证明中的复稠密性及偶部投影，故 $w=0$。

取 $h$ 为 Fourier 变换光滑紧支的 Schwartz 函数，$g=h e_+$ 或 $h e_-$。以 $\ell=\pm L$ 表相应调制。光面算子 $H_g=bP(g(Y+\cdot))$ 满足
$$
                   \mathcal L H_g x=G_g v,\qquad
                    H_g x=D_0 j(g),                              \tag{7}
$$
其中 $j(g)=\int_{v_{\rm null}>0}g(y)T_{vv}(0,v_{\rm null},y)\Omega\,dv_{\rm null}dy$。第一式因 $Y=0$，且 $H_g x$ 的 $k$ 支在 $|k-\ell|\le C$。第二式即对楔半线公式，按固定负能量图解释。说明这里更换双代表的域。对左楔紧 Hermitian 测试 $C$，按通量公式得
$$
  \langle C\Omega,H_g x\rangle
       =\langle j(\bar g),C A_+\Omega\rangle
                     -\langle C\Omega,A_+ j(g)\rangle .
$$
第一项换 $A_-\Omega=x$，再把正半线右移，半线上每一点均与 $C,A_-$ 的紧截断类空，即得 (7)。在纵向远端先截到有限段，近端以光滑阶跃逼近，再取负能量图极限。$T_{vv}$ 真空腿有 $b^2$，阶跃在 $b>0$ 上给常数乘 $1/b$，故该极限存在。双代表的截断误差在所有所需的能量图或负图算子范数中趋零，因有界平移导数。最后以左楔测试真空腿的正能量图稠密性读出向量等式。这里没有把未截的应力锐片认作有界算子。

## 3. 两个谱带上的强余项

置
$$
       K_L=2J/(M^2+L^2),\qquad
       Y_L(g)=D_L G_g v /L .
$$
固定非实 $z$。将证明
$$
   \boxed{\quad
      \|(K_L-z)^{-1}\{K_L Y_L(g)-Y_L(xg)\}\|=o(1).
   \quad}                                                         \tag{8}
$$
这里 $xg$ 记剖面 $y\mapsto y g(y)$，与物理向量 $x$ 区分。第一项按有界函数 $K_L/(K_L-z)$ 解释，故无需预先断言整个 $Y_L(g)$ 在转动域。证明的关键是先比较 $N$ 的主横导数和乘 $y$，再估余项。若对两者分别取绝对值，所得误差不趋零。

取二幂壳 $A=L^2 2^i$，$i\ge0$，按 $A\le M^2+L^2<2A$，投影为 $\Pi_A$。在 $\mathcal L$ 用到的输出 $b$ 正紧段及 $|k-\ell|\le C$ 上，$a\asymp A$。对光滑波 $y$ 的这段外积分，由 07 标架及分部，
$$
    J\Pi_A\mathcal L y=\Pi_A\mathcal L (bN y)+
                         O\big(L\|\Pi_A P_{\rm ext} y\|\big).      \tag{9}
$$
$P_{\rm ext}$ 为稍宽的同类外带。此处要注意，若额外对 $k$ 放固定宽度的硬截断，分部会付 $A$。我们在 $H_g x$ 的整个支撑上取一，再把截止导数所在的带留给 (7) 的零值或可略误差。因此 (9) 在以下使用时允许另加任意小的 $O(A^{-N_0})$。具体地，在整个 $k$ 轴的轨道分部中，$b k\partial_b$ 移到固定 $\psi$，$b a\partial_k$ 只打系数时给 $k$。若在 $H_g x$ 的支外才出现截止导数，则在那一带 $y$ 与 $H_g x$ 相差至多下述截断误差。所有涉及的收敛先在任意有限自旋上作，再由与 $K_L$ 有关的有界函数撤去投影。

### 输入截断与偏振

在 (7) 及以下守恒式的右侧，在输出所需外带和质量壳上，可将每份 $D_0$ 或其固定阶平移导数的转移限于 $|a_{\rm tr}|+|b_{\rm tr}|\le Cn$，$n=A^\xi$，$\xi>0$ 足够小。误差在普通范数内为任意预给的 $O(A^{-N_0})$。用平移光滑性的高阶导数和 Fourier 低通，尾的任意固定阶平移导数范数为 $O_m(n^{-m})$，仍从固定负能量图映到自身。所需一次 Lorentz 导数费用可取 $O(n^C)$，由把导数移到平移核和 $D_0$ 的群导数得到。输出投影只付 $A$ 的固定幂。可先作这些普通范数替换，再对主项应用 (9)，因为 (8) 中 $K_L/(K_L-z)$ 有界。

输入因而只需 $a\asymp A,\ b\le C n$，$k=\ell+O(1)$。用 $a/A$ 的稍宽光滑平台，$N$ 保持 $a$。可同时在不改变输出的前提下加 $b/n$ 平台。$2ab\ge k^2$ 给 $b\gtrsim L^2/A$。积分测度按
$$
            dk\,d\rho(M)\,db/b,\qquad M\le C\sqrt{A n}
$$
上盖，固定轴的偏振按各自质量谱加和。于是幅度界转范数只须多付 $C n^C A^{1/4}$，其中吸收 $\log(2A)$，$\xi$ 固定后允许常数依赖它。下文 $n^C$ 的幂可取与 $\xi$ 无关。频率避开零使这里单条切线的累计谱上盖就够用。

### 先用守恒降低高质量费用

写 $j_{ij}(q)$ 为以 $T_{ij}$ 代替 $T_{vv}$ 的同一半线真空波。由于 $|k|\asymp L$，全部以 $1/b$ 表示阶跃的波在足够高的负图中均有意义。对输出乘 $a^2$，用两次守恒分部，即 02 守恒表中前三项，得
$$
   a^2 H_g x=
     c_0 D_0 j_{yy}(g'')+ c_1 [a,D_0] j_{yv}(g')
                  + c_2 [a,[a,D_0]]j_{vv}(g) ,                  \tag{10}
$$
其中各 $c_i$ 是固定常数，对 $g$ 和 $xg$ 相同，以下不使用其数值。确实 $\partial_u^2T_{vv}=\partial_y^2T_{yy}-2\partial_y\partial_vT_{uy}+\partial_v^2T_{uu}$，一次分部用 $\partial_u T_{vv}=\partial_y T_{yv}-\partial_v T_{uv}$。纵向导数打在半线下端时给 $u=v_{\rm null}=0$ 的边缘分布。$D_0$ 及其平移导数杀真空，且与这些边缘分布在光滑图上对易，故其贡献为零。具体地，先对 $A_\pm$ 的推进和横向平移核作紧截断，每份支撑均与整条边缘类空。对紧片的光滑边缘近似交换，再撤至锐面，靠实时间应力的能量图和 $g$ 的快降。撤去双代表截断后，作用于真空的差及其导数为零。在上端的大窗导数只留 $b=0$ 的候选项，已由 $k$ 支撑避开零排除；也可用 $a\gtrsim L^2/b$ 的负图权直接取极限。

以下只写输出外带和 $\Pi_A$ 上的普通范数，允许 $C n^C$。按守恒表的偏振界除以 $b$，$j_{yy},j_{yv},j_{vv}$ 在给定横向 Fourier 窗幅度一时分别花 $A,\sqrt{A b},b$。因此令
$$
            y_g=c_0 a^{-2}D_0 j_{yy}(g'')
$$
在右边作上述转移和输入截断后，有
$$
       \|y_g\|\lesssim n^C A^{-3/4} L^2,\qquad
       \|H_g x-y_g\|\lesssim n^C A^{-5/4}L .                       \tag{11}
$$
在输出的 $a$ 上可用稍宽平台使逆幂有界，不产生 $N$ 导数。上述两式对 $xg$ 同样成立。若在 (9) 中代 $y_g$，输出 $k$ 截止导数所在带允许再付 $C A$ 倍 (11) 第二项，因 $H_gx$ 在此为零。除回 $M^2+L^2$ 后该误差仍满足 (11) 第二项。

### 旋转的首项和余项

输入固定 $a,M$ 的适配标架上 $N=i a\partial_k$。对 $j_{yy}(q)$，横向 Fourier 窗以外的偏振因子及阶跃乘积是常数倍的
$$
       a\,\frac{M^2 U+Mk V+k^2 W}{M^2+k^2} ,
$$
见 02 [远横环带 (5)](../../20261211-ising-c4-02-entropy/pencil/feedback.md)，在 $b>0$ 取尖阶跃，$b\widehat{\mathbf1_{v_{\rm null}>0}}$ 为常数。标签 $U,V,W$ 受上述谱上盖控制。该系数为 $O(A)$，其 $k$ 导数为 $O(A/L)$。若导数落到 $b/n$ 平台，因 $\partial_k b=k/a$，也在此界内。由 $i\partial_k\widehat{g''}=\widehat{(xg)''}-2\widehat{g'}$，有输入范数估计
$$
        \|N j_{yy}(g'')-a j_{yy}((xg)'')\|
                        \le C n^C A^{9/4} L .                     \tag{12}
$$
这里半线真空波均取相同输入截断。费用是幅度 $A^2 L$ 乘 $A^{1/4}$。把 $N$ 移过 $D_0$ 时只用一次 Lorentz 导数，把 $a$ 移回输出只用一次平移导数，各误差在乘 $a^{-2}$ 以前至多 $C n^C A^{5/4}L^2$。由此
$$
       \|N y_g-a y_{xg}\|\le C n^C A^{1/4} L .
$$
在 (9) 乘 $2b$ 的主导数对应 $2ba=M^2+k^2$，在外带可将 $k^2$ 换作 $L^2$，误差系数 $O(L)$。这个误差和轨道分部的 $O(L)$ 乘 (11) 首项后均至多 $C n^C A^{1/4}L$，因 $L^2\le A$。于是
$$
     \|\Pi_A (2J\mathcal L y_g-(M^2+L^2)\mathcal L y_{xg})\|
                          \le C n^C A^{1/4}L .                     \tag{13}
$$
$\mathcal L$ 在此取前述略宽的输出窗。这里所有微分均在确定质量壳上按分布先计算；(9) 经紧自旋投影及有界上盖证明主项在该壳有 $J$ 图。对 (13) 乘 $D_L^{-1}/L$ 再乘 $(K_L-z)^{-1}$，费用为 $C_z n^C A^{-1/4}$。将 $y_g,y_{xg}$ 换回 (7)，两次分别用 $K_L/(K_L-z)$、$1/(K_L-z)$ 有界，按 (11) 第二项只付 $C_z n^C A^{-3/4}$。取 $\xi$ 足够小，在 $A=L^2 2^i$ 上绝对求和即得 (8)。

## 4. 从余项到谱测度

对上述稠密 $v$，(8) 中 $Y_L(g)$ 可换成 $M G_g v/L$，因 $0\le (D_L-M)/L\le1$，误差由 (2) 趋零。两份相反调制合起来，再如 (4) 以 $B_L(h)$ 代替 $W_L(h)$，得
$$
        (K_L-z)^{-1} B_L((x-z)h)v-B_L(h)v\longrightarrow0 .       \tag{14}
$$
由 (3)，对每个固定的 $h$，此式延拓至所有 $v\in\mathcal K$。再用横频的光滑截断在 Schwartz 拓扑逼近，(14) 对任意 Schwartz 函数 $h$ 成立，不要求所用双楔代表的常数对 $v$ 一致。

令 $r_z(x)=(x-z)^{-1}$。在 (14) 用 $h=r_z\chi(x/R)$，$\chi$ 实光滑紧支且在原点邻域为一。由 (5)，对固定 $v$，$\|(B_L-B_L(\chi(\cdot/R)))v\|$ 的上极限随 $R\to\infty$ 趋零。另一项用 (3) 的上确界及导数代价消去截断。故 $(K_L-z)^{-1} B_L v-B_L(r_z)v\to0$。有限个这种分式的线性组合在 $C_0(\mathbb R)$ 一致稠密，因不同极点乘积可作部分分式，重极点可用差商。对固定光滑有界且导数有界的 $\varphi$，有
$$
         \limsup_{L\to\infty}\|B_L(\varphi)v\|
                          \le C\|\varphi\|_\infty\|v\| .
$$
由 (3) 直接可见。因此对光滑紧支 $\varphi$，$\varphi(K_L)B_Lv-B_L(\varphi)v\to0$。

对实的这类 $\varphi$，由 (5) 的实极化以及 $\varphi(K_L)$ 自伴，得到
$$
                B_L^*\varphi(K_L)B_L\longrightarrow G_\varphi
                              \qquad\text{弱算子} .
$$
这里先取同一向量的实对角配对，再极化。总质量由 (5) 的 $h=1$ 收敛，故对每个固定 $v$ 的输出谱概率紧，结论延拓到全部有界连续 $\varphi$。对任意固定光滑有界且各阶导数有界的 $\varphi$，以相同的 $\chi(x/R)$ 截断，用输出谱紧性及 (5) 对实部和虚部的尾界即得到相应的向量逼近。

因在 $M>0$ 上 $2S/M=K_L(1+L^2/M^2)$，且 $M/L$ 在输出波上逃到无穷，$K_L$ 的紧性说明任意有界连续函数在这两个变量上的差作用于 $B_L v$ 时范数趋零。具体先限 $|K_L|\le C_1$，再使 $M/L\ge C_2$，在紧段上一致连续即可。综上，除 (1) 首式外，还得到
$$
          \boxed{\qquad
             \|\varphi(2S/M) B_L v-B_L(\varphi)v\|\longrightarrow0
                          \qquad (v\in\mathcal K) .\qquad}         \tag{15}
$$
此式取上述光滑有界 $\varphi$。极限测度 $\langle v,P(dx)v\rangle$ 在零点没有原子，故 $|S|/M\le C\varepsilon_L$ 的输出范数趋零。再与 $M/L\to\infty$ 合用，即得 $|S|/L\to\infty$。这完成 (1)。

## 5. 二次质量上盖

同一输出上 $M/L^2$ 与 $|S|/L^2$ 的谱测度紧。这里的紧性是固定输入 $v$、$L\to\infty$ 的紧性，并无一个对所有单位向量的共同上盖。只需在第 2 节稠密输入上证明 $M$ 的结论，且可先取固定紧横频的 $h$ 替代常数一，最后用 (5) 去掉这个截断。自旋再用 (1) 即可。

在 (11) 的**零阶**估计中可以去掉 $n^C$。对 $D_0$ 及其前两次 $a$ 平移导数，将转移动量 $(a_{\rm tr},b_{\rm tr})$ 作光滑二幂分带，带宽记为 $d\ge1$，算子范数至多 $C_N d^{-N}$，由任意阶平移光滑性。对 $d\le c A$，$c$ 足够小，输入满足 $a\asymp A$、$b\le C d$。固定 $M,k$ 后，$b=(M^2+k^2)/(2a)$ 所在区间的端点比有共同上盖。因此先积 $db/b$，再积 $dk\,d\rho(M)$，所用谱体积至多 $C\sqrt{A d}$，没有 $\log A$。三个偏振的上盖分别是 $C A,C\sqrt{A d},C d$。按 (10) 用 $d^{-N}$ 支付所有 $d$ 幂即可。在 $d>c A$ 可直接用固定负能量图的转移尾及任意 $N$，见第 3 节输入截断。于是
$$
       \|\Pi_A W_L(h)v\|\le C_{h,v} L A^{-1/4}.
$$
故对 $R\ge1$，$M>RL^2$ 的平方范数至多 $C_{h,v}/R$。如上撤去 $h$ 并用 (3) 稠密延拓，得
$$
  \lim_{R\to\infty}\limsup_{L\to\infty}
       \|\mathbf1_{M+|S|>RL^2}B_L v\|=0 .                          \tag{16}
$$
特别，(1) 和 (16) 将承载读数的质量与自旋同时限制在超线性至至多二次的范围。并未得到其中某个固定幂的极限律。

## 6. 多次测量与次序

取 $F=G_f$，$f$ 为固定光滑实有界窗，导数有界。它按对角方式作用于输出。则
$$
      \|F B_L(h)v-B_L(h)Fv\|\longrightarrow0                       \tag{17}
$$
对任意固定光滑有界 $h$（各阶导数有界）成立。先取 $v\in\mathrm{Dom}\,M$，两边可以用 $W_L(h)$，故只需估计 $[M,F]w/L$，$w=G_{he_\pm}v$。有 $\|w\|=O(1),\ \|Dw\|=O(L)$，其中 $D=(1+M^2)^{1/2}$。

说明一个对易子细节。质量型对角上 $|\langle u,i[M^2,F]u\rangle|\le C\|u\|\|Mu\|$。按任意 $a_0>0$ 用 $a_0\|u\|^2+a_0^{-1}\|Du\|^2$ 支配再极化，取两槽的质量图比值的几何平均作 $a_0$，得到
$$
 |\langle y,[D^2,F]w\rangle|
      \le C(\|Dy\|\|w\|+\|y\|\|Dw\|).
$$
在 $D\le K$ 的输出，令 $R_t=(D^2+t^2)^{-1}$，用
$$
       [D,F]=\tfrac2\pi\int_0^\infty t^2 R_t[D^2,F] R_t\,dt
$$
的型配对。它由 $D^2R_t$ 的积分先截断再取极限得到，$F$ 保质量图。$1\le t\le K$ 时用 $\|D R_t\|\le C/t$，$t>K$ 时在输出用 $\|D R_t y\|\le K t^{-2}\|y\|$，输入用 $\|D R_t w\|\le t^{-2}\|Dw\|$。零端直接有界。于是
$$
       \|\mathbf1_{D\le K}[D,F]w\|
          \le C((1+\log K)\|w\|+K^{-1}\|Dw\|).
$$
$D-M$ 有界，故取 $K=L^3$ 足够。高端对 $M Fw/L$ 用 $M G_{he_\pm} Fv/L$ 的二次紧性，这对 $h$ 由 (15)–(16) 及 (4) 同一逼近得到。对 $F M w/L$，先把 $Mw/L$ 截到 $D\le L^{5/2}$，余下仍由二次紧性趋零。截后的波再乘 $F$，用其保持质量图知超过 $L^3$ 的范数为 $O(L^{-1/2})$。这就证明 (17)，一般 $v$ 由 (3) 延拓。

令 $T_L(h)=h(2S/M) B_L$，以下先取光滑有界实窗，允许常数。$F$ 还可取有限个上述位置乘子的乘积。由 (15)、(17)、(5)，
$$
          T_L(h)^*F T_L(h)\longrightarrow F G_{h^2}
                                     \qquad\text{弱算子}.           \tag{18}
$$
确实先在两槽以 $B_L(h)$ 代换，再用 (17) 和 (5)。特别 $F$ 作用在第二个谱判读之外，不必在输出上把位置与自旋当作对易量。

每次新加一份两值标签，以后各算子不动已有标签。由 (18) 逐层取极限，得到
$$
 \boxed{\quad
  \lim_{L_1\to\infty}\cdots\lim_{L_m\to\infty}
      \|T_{L_m}(h_m)\cdots T_{L_1}(h_1)v\|^2
          =\mathbb E_v\prod_{i=1}^m P(h_i^2).
       \quad}                                                      \tag{19}
$$
先固定所有早先的调制频率，让最后施加的 $L_m$ 趋于无穷。此式恢复了共同谱上整个位置概率的分布，因取光滑紧窗的平方可确定单个有限测度，再取可数确定族的全部联合矩即可。每个输入上的标签加总保留在真实谱范数中。

若把两个操作倒置，顺序效应已经在常数窗可见。对 $B_L=B_L(1)$ 有
$$
   \boxed{\qquad
   \lim_{L\to\infty}\lim_{H\to\infty}\|B_H B_L v\|^2=\|v\|^2,
        \qquad
   \lim_{L\to\infty}\lim_{H\to\infty}\|B_L B_H v\|^2=0 .\qquad}     \tag{20}
$$
第一式是 (19)。第二式固定 $L$，令 $q=B_H v$，$u=D_L^{-1}q$，由 (1) 得 $\|u\|\to0$ 且 $\|Mu\|\le C$。需要把 $M G_{e_\pm}u$ 与 $G_{e_\pm}Mu$ 比较。按上面对易子估计取 $K=H^3$，还要保证 $\log H\cdot\|u\|\to0$。这一步不需要逃逸速率。把 $q$ 先截到 $M\ge\sqrt H$，误差由 (1) 和 $B_L$ 有界而趋零，此时 $\|u\|\le C H^{-1/2}$。高端可直接先把 $q$ 再截到 $M\le H^{5/2}$，由 (16) 无损。在这个截断上，对 $M G_{e_\pm}u$ 超过 $H^3$ 的尾仅有质量图上盖，故另用下述平方和论证处理。

对实部和虚部的每个固定乘子 $F=G_{\cos Lx},G_{\sin Lx}$，$F^2$ 也满足同一对角质量交换子上盖（乘子梯度为 $2F$ 乘原梯度）。因此在上述截断上
$$
     \|M F u\|^2=\Re\langle Mu,M F^2 u\rangle+O(\|u\|^2)
                              =\|F Mu\|^2+o(1).
$$
最后用 $Mu$ 已支在 $D\le H^3$ 及对 $F^2$ 的低端对易子界。对 $F Mu$ 自身超过 $H^3$ 的尾由质量图为 $O_L(H^{-1/2})$，故再用对 $F$ 的低端对易子界得 $\|M F u-F Mu\|=o(1)$。撤去截断后 $Mu=q+o(1)$，故
$$
       \lim_{H\to\infty}\|B_L B_H v\|^2
          =\lim_{H\to\infty}\|G_{e_+} B_H v\|^2=\|G_{e_+}v\|^2
$$
其中 $e_+$ 取频率 $L$，两符号平方范数相同，用了 (17) 及 (5)。再用 (2) 即得 (20)。这说明高质量逃逸传递到下一次调制时，较低频率与较高频率的作用有可区分的极限。

## 7. 双迹分支仍需的比较

例如在[单迹波稿](centroid.md)的 (Z+) 上，记 $v$ 为该稿归一迹波，$c_X$ 的局部代表为 $\zeta$，$z_R=\mathbf1_{\Lambda\le R}\zeta$。对任意有界连续 $h$，有
$$
       \lim_{R\to\infty}\lim_{L\to\infty}
             \langle B_L z_R, h(2S/M) B_L v\rangle=0 .             \tag{21}
$$
由 (1) 先取 $L$ 极限，再以 $v$ 的长度指数尾及 $\|z_R\|\le C\sqrt R$ 撤去长度截断，适用该稿 (3)。这在全部角谱窗口上给出交叉波的消失。相反，在同一 $X$ 的单位换算族 $v_R$ 上，$v_R$ 在固定短长度内趋向 $\zeta$。若能把 (21) 增加一枚固定的短长度投影，保留消失性并允许 $v$ 用各个 $v_R$，就会矛盾。确实 (18) 中的固定乘子可在取完 $L$ 极限后按共同谱逼近该投影，交叉读数将给短长度内 $\zeta$ 与 $v_R$ 的内积，而单迹波稿固定物理环带的下界使其极限严格正。

目前 (21) 来自一次抽样的正交。即使 (19) 从角谱中恢复了任意多次抽样，它也没有把一次正交自动传给这些新读数。另一条具体缺口是 (1) 的谱弱收敛对固定连续窗成立，不能径直用来约束随动力学轨道同时收缩的中心窗。这里获得的是内部位置概率的物理高质量测量及其频率次序，没有解决 C。

## 8. 两次位置抽样在对角线上的必要粗糙度

还有一条不涉及双迹状态的推论。取任意 $v\in\mathrm{Dom}\,M$，实 $h\in C_c^\infty$，满足 $\mathbb E_v P(h^2)>0$。有
$$
  \boxed{\quad \liminf_{L\to\infty}L^2\mathbb E_v
                     |P(h(x)e^{iLx})|^2>0 .\quad}                   \tag{22}
$$
由 (4)–(5) 对带 $h$ 的版本，$\|W_L(h)v\|^2\to\mathbb E_v P(h^2)$。由 (15)–(16)，取固定充分大 $R$，在 $M\le R L^2$ 的投影上仍保留至少一半的极限平方范数。此段上 $M/L\le RL$，两相反频率的普通范数相同，故 (22) 成立。常数可依赖 $v,h$。特别，按 Fourier 范数允许取无穷，有
$$
                  \mathbb E_v \|h P\|_{H^{1/2}(\mathbb R)}^2=\infty .
$$
这是随机位置概率的二次平均，未推断每个谱点的 Sobolev 性质。

对[位置密度稿](position.md) (1) 的通常迹波 $v$，若 $h$ 的支撑还避开零，平均测度 $\mathbb E_v (hP)$ 本身属于 $H^s$，$s<2/3$。确实平方根在紧集上有界且为 $H^s$，取 $1/2<s<2/3$ 后用平方差的分数半范数即可。记 $\bar P=\mathbb E_v P/\|v\|^2$，令
$$
       A(d)=\int_{\mathbb R} e^{-d^2 L^2}\,
         \mathbb E_v\big|(P-\bar P)(h e^{iLx})\big|^2\,\frac{dL}{2\pi} .
$$
则对所有充分小 $d>0$，有 $A(d)-A(2d)\ge c d$。在 $1/d\le L\le2/d$ 用 (22) 积分给出 $c_0 d$，而扣去平均项在此频段至多花 $C d^{2s}=o(d)$。其余频率的方差非负。

更具体地，若 $A(0)<\infty$，则 $h(P-\bar P)$ 有平方可积密度 $r$，按共同谱平均，且
$$
                 \mathbb E_v\|r(\cdot+t)-r\|_2^2\ge c|t|
                          \quad(0<|t|\ll1).
$$
用 $|t|^{-1}\le L\le2|t|^{-1}$ 上 $|e^{itL}-1|$ 的正下盖即可。若 $A(0)=\infty$，则连有限平均二次密度也不存在。因而光滑的单次边缘密度不能直接用作同一内部概率两次抽样的对角线正则性输入。这对尝试把 (21) 传到二次位置读数尤其有关。
