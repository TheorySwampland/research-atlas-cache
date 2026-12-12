# 慢纵窗的零面应力与有限横荷强对易

固定题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任意实际磁切线，允许随列变化。采用 05 [大推进 (3)–(5)][limit]与[势的型界 (1)][potential]、02 [零面型 (2)–(3)][slab]、07 [能量紧序列空间][space]与各稿所列候选输入。若这些输入只在共同扇区给出，下文同取该扇区。本页不要求伸缩律或自旋上限。

取 $u=(t-x)/\sqrt2,\ v=(t+x)/\sqrt2$，动量 $a,b,k$ 及 $2ab=M^2+k^2$。按前向谱 $a,b\ge0$。记 $P_{A,B}=\mathbf1_{\{a\le A,\ b\le B\}}$，$A,B\ge1$。对实光滑紧支 $F(\xi,y)$ 置
$$
    R_N(F)=T_{vv}(\delta_0(u) F(v/N,y)),\qquad N\ge1 .
$$
按 02 零面型在两槽上读取。取 $H_g=b\mu(g(Y+x_{\rm int}))$，$Y=i\partial_k$，$g$ 实光滑有界且各阶导数有界。

## 结论

存在正型 $\mathcal L_\epsilon(F)$ 使 $F\ge0$ 时
$$
       0\le\mathcal L_\epsilon(F)
                    \le\|F\|_\infty(b+\epsilon^2 a).
$$
它依赖 $N$。下列第一式中 $\epsilon=N^{-8/7}A^{-4/7}$，按读数的能带选择。对任意固定 $F$，
$$
 \boxed{\begin{aligned}
   \|P_{A,B}(R_N(F)-\mathcal L_\epsilon(F))P_{A,B}\|
                           &\le C_{F,B}N^{-2/7} A^{3/7},\\
   \|P_{A,B}R_N(F)P_{A,B}\|&\le C_{F,B} A^{3/7}.
 \end{aligned}}                                                     \tag{1}
$$
常数对固定紧支的有界光滑族一致。第二式的 $3/7<1/2$ 供一次跨带求和。实窗可线性扩为复窗。

沿 $N=N_j\to\infty$ 的能量紧 Hilbert 超积上，两槽共同处在有限能带时以 (1) 的矩阵元极限定义 $\rho(F)$。这给出正算子值测度，满足
$$
       0\le\rho(\mathbb R^2)\le b,\qquad
        [\rho(F),b]=0,\qquad
        \boxed{\quad [\rho(F),H_g]=0 .\quad}                       \tag{2}
$$
首式在各正有界 $b$ 带取单调极限，未将可能逃到无穷处的质量算入。第二、三式指强对易。$H_g$ 用原列的真实有限横荷传递。若另有普通角或纵标签等 Hilbert 空间放大，可先在每一项张量恒等，(1) 与 (2) 不变。

## 共同能带图

令 $w=\epsilon N=N^{-1/7}A^{-4/7}$，
$$
        f(x,y)=F\big(x/(\sqrt2 w),y\big).
$$
按 05 大推进稿 (3)–(5)，$\mathcal L_\epsilon$ 取 $\sqrt2\epsilon$ 倍的真面梯度型 $L_f$ 作用到 $B_\epsilon^*\psi$ 两槽，总质量恰为 $b+\epsilon^2 a$。将梯度换成法向应力时须扣除 $\sqrt2\epsilon$ 倍的真空势。对 $P_{A,B}$ 中单位向量，推进后普通能量的期望至多 $C_B/\epsilon$，因 $\epsilon^2 A\le1$。势型界中的两类二阶导数代价分别至多为 $C_F w^{-1}$ 和 $C_F w^{-3/2}$。故势误差上盖为
$$
   C_{F,B}\left(\frac{1}{N\delta}
                 +w^{-3/2}(\delta+\sqrt{\epsilon\delta})\right).
$$
取 $\delta=N^{-1/2}w^{3/4}$，前两项均为 $N^{-11/28}A^{3/7}$，末项为 $N^{-37/56}A^{5/14}$。这里使用的是给定横窗的二阶导数积分，不能把 $f$ 当作不随推进变化的固定窗。

用 05 大推进稿 (5) 把剩下的应力写成
$$
 \int F(v/N,y)
  (T_{vv}+2\epsilon^2 T_{uv}+\epsilon^4 T_{uu})
                              (-\epsilon^2 v,v,y)\,dv\,dy .
$$
两侧有共同紧能带，故可用 08 [点型能量界][stress]。在 $P_{A,B}$ 内先把 $a,b$ 的上限以推进平衡至 $C_B\sqrt A$。普通点型三次幂及两张量指标给 $T_{vv}, T_{uv}, T_{uu}$ 的上盖分别为 $C_B A^{1/2},C_B A^{3/2}, C_B A^{5/2}$。也是 02 零面稿对可比高带的换元。沿 $u$ 求一阶导数另付 $2A$，由平移的两端谱带直接给出。于是把 $T_{vv}$ 拉回 $u=0$ 并去掉另两分量共需
$$
   C_{F,B}\big(\epsilon^2 N^2 A^{3/2}
                 +\epsilon^2 N A^{3/2}+\epsilon^4 N A^{5/2}\big)
                       \le C'_{F,B}N^{-2/7} A^{5/14}.
$$
连同势误差即得 (1)。特别对于固定能带，极限用纵窗上确界和 $b$ 即能控制。

## 零面应力的完整共轭

记 $T_0(l)=T_{vv}(\delta_0(u)l(v,y))$。对任意实紧支光滑 $l$ 及 $V=e^{it H_g}$，
$$
        \boxed{\quad
            V T_0(l)V^*=T_0(l(v-tg(y),y)) .
        \quad}                                                      \tag{3}
$$
相位按真空波中 $\widehat l(b,k)=\int e^{ibv-iky}l(v,y)\,dv\,dy$。两端图取 02 零面稿的 $\mathcal D=\operatorname{Dom}((1+a+b)^s(1+b)^m)$，$1/4<s<1/2$，$m$ 充分大。这里将该稿的横窗外共轭扩至全窗，仅需在真空核上保留位移。

确实沿用该稿[真空腿][slab]的正规波，内向量 $J_c[H_0(l_0M)]$ 的范数至多 $C l_0^{-1/2}$，支在 $\Lambda\le C l_0$，$l_0\downarrow0$。在固定正紧 $b$ 带，$V$ 在这份波上与 $e^{itb g(Y)}$ 只差 $O(l_0^{3/2})$ 的普通范数，因为
$$
          |H_g-bg(Y)|\le\tfrac12 b\|g''\|_\infty\Lambda^2 .
$$
后一乘子正给 (3) 右侧的窗。先取图对偶极限再穷尽 $b$ 带，真空处无额外零端项，且 $V$ 保持两端图，故真空腿相同。取平移光滑有界 $C$ 在足够晚的楔，使 $C$ 及 $V^*CV$ 分别在两窗所需的晚楔内。把 $C\Omega$ 所在的算子换至另槽，由同稿[晚楔证明][slab]即得 (3) 在这批向量上的配对。确切地，$V^*C\Omega=(V^*CV)\Omega$，换槽后对向量 $V^*C^*\eta$ 读左窗真空腿，再换成右窗真空腿对 $C^*\eta$ 的配对。光滑晚楔真空波在 $\mathcal D$ 中稠密，给 (3)。

在两个有共同 $b$ 上限的图槽上 $H_g$ 保图有界，可于 (3) 求导。因此
$$
             i[H_g,R_N(F)]=-N^{-1}R_N(g\partial_\xi F).            \tag{4}
$$
此处不对 $u\ne0$ 的应力断言共轭。若把 $g$ 取常数一，得到普通纵向平移的一阶式。

## 从跨带和到强对易

能量紧超积中先在具有共同有界能量的代表上读 (1) 的极限，代表的选择因共同上盖无关。对 $F\ge0$ 由首行的正型得 $0\le\rho(F)\le\|F\|_\infty b$。对固定纵平移，$F$ 的第一变量只平移 $O(1/N)$，由 (1) 得极限纵平移不变。故 $\rho(F)$ 在每个 $b$ 有界带有界并与纵平移强对易。由正性和上确界连续性，在该带按标量测度表示及极化得到 (2) 的正算子值测度，带间相容。

给定两份共同有界能量、$b\le B$ 的代表 $\zeta_j,\psi_j$。由 02 [剖面保图][internal]或[零面稿 (4) 之前][slab]，$H_g\psi_j$ 在 $b\le B$，且有共同 $\sqrt a$ 图上盖。特别 $H_g$ 在能量紧空间按普通序列作用。对 $A$ 充分大，用 (1) 后式得
$$
 \left|\left\langle \zeta_j,R_{N_j}(F)
           \mathbf1_{\{A\le a<2A\}} H_g\psi_j\right\rangle\right|
                        \le C_{F,B,g,\zeta,\psi} A^{-1/14}.
$$
第一槽同样。这项按 $A$ 的二幂尾一致可和。故传递 (4) 可以先插入固定的光滑 $a$ 截断，再用 (1) 的有界带极限，最后撤去截断。右端在原共同带上为 $O(N_j^{-1})$，由此得 (2) 末式。在固定 $b$ 带两者都是有界算子，利用稠密性及有界 Borel 演算可改用任意有限测度窗和剖面酉。

**边界。** 这里的强对易是与原轴的 $H_g$。要由此推出 $\rho$ 内部所有窗互相对易，尚须其它轴的搬运及其生成关系。极限没有先验认定为投影值测度。(1) 只以有限能带矩阵元构造极限，未将 $R_N(F)$ 当作有共同普通范数的有界算子。

[limit]: ../../20261211-ising-c4-05/boost/limit.md
[potential]: ../../20261211-ising-c4-05/boost/potential.md
[slab]: ../../20261211-ising-c4-02-entropy/infinite/slab.md
[space]: ../../20261211-ising-c4-07-radial-comparison/massless/leak.md#能量有界序列中的实现
[stress]: ../../20261211-ising-c4-08-even-spectrum/operator.md
[internal]: ../../20261211-ising-c4-02-entropy/review/internal.md
