# 从有限格的正距互信息到切线完整代数

本页检查[全格距候选结论](../../20261214-absolute-magnetization/work/result.md)所用的[正距传递](../../20261211-ising-c4-07-radial-comparison/cone/limit.md)。先给任意两端的量子引理，再列清原格需交付的比较。公共自旋记录的处理见[窄带](locality-record.md)，从有限直臂恢复曲切口见[接触](locality-arm.md)。本页的矩阵引理不假定 Ising。实际模型仍要证明第 4 节列出的概率和网的输入。

## 1　一个需要修正的估计

[正距传递 (5)][limit]中 $E_t(\rho,\sigma)=\sup_{0\le z\le1}(\rho(z)-t\sigma(z))$。仅由 $\|\chi-\sigma\|\le4\epsilon$，在第一项中直接换参照态得到
$$
  |E_t(\rho,\chi)-E_t(\rho,\sigma)|/t\le4\epsilon .
$$
原稿在此用了 $4\epsilon/t$。积分到 $C\epsilon^{-2}$ 时这个差别不能忽略。修法是保留 $\chi\ge a\sigma,\ a=(1-\epsilon)^2$。于是 $E_t(\rho,\chi)\le E_{at}(\rho,\sigma)$，换变量至多增加 $-\log a$，反向项增加至多 $4\epsilon\int_1^Tt^{-2}dt$，原结论保留。下文给不需要正部积分公式的替代证明。

## 2　有界的二次变分

记 $r,s$ 为态，允许第二个变量是正倍态。置
$$
  G_t(r,s)=\sup_x\{2\operatorname{Re}r(x)-t\,r(x^*x)-s(xx^*)\},
  \qquad t>0.                                                     \tag{1}
$$
上确界在考察的代数中取。两个态时有
$$
 \frac1{1+t}\le G_t\le\frac1t,\qquad
 r\le K s\ \Longrightarrow\ G_t\le K.
$$
依次用常数元、$|r(x)|^2\le r(x^*x)$、$|r(x)|^2\le r(xx^*)\le K s(xx^*)$。写相对熵为
$$
 D(r\Vert s)=\int_0^\infty\left(G_t(r,s)-\frac1{1+t}\right)dt.      \tag{2}
$$
在有限矩阵中用密度 $R,S$ 的两套正交特征基展开即可。若 $p_j,q_i$ 是相应特征值，基为 $v_j,u_i$，(1) 等于
$$
 \sum_{i,j:p_j>0}\frac{p_j^2|\langle u_i,v_j\rangle|^2}{q_i+t p_j}.
$$
对每个 $p_j|\langle u_i,v_j\rangle|^2$ 的系数积分得到 $\log p_j-\log q_i$，正权碰到 $q_i=0$ 给无穷。矩阵直和逐块相加。连续端可以直接把 (2) 作为定义。若接 Araki 定义，在标准形中令 $\xi_r$ 为代表向量，$\Delta_{s,r}$ 为相对模算子。$x\xi_r$ 是算子平方根在 $r$ 的右支撑上的型核心，平方型为 $s(x\,\operatorname{supp}(r)x^*)$。在 (1) 用 $x\,\operatorname{supp}(r)$ 代替 $x$ 不减目标，故 (1) 为 $\langle\xi_r,(t+\Delta_{s,r})^{-1}\xi_r\rangle$。在此向量的谱测度上积分 $-\log\lambda$ 即 (2)，正对数部由一阶矩 $\le1$ 控制。此对应只用相对模算子的定义和谱演算。后面的极限引理只用 (1)–(2)。

**有限矩阵范数界。** 假设 $r\le Ks$。将两矩阵压到 $S$ 的支撑，在其上 $S>0$。最优 $x$ 是
$$
              Sx+t xR=R,\qquad
              \|x\|\le\frac{\sqrt K}{2\sqrt t}.                    \tag{3}
$$
方程在两套特征基下逐元可解。由 (1) 中的二次项配方即知它最优，延零回原矩阵仍最优。取单位向量 $w,v$ 使 $xw=\lambda v,\ x^*v=\lambda w,\ \lambda=\|x\|$。若 $A=\langle v,Sv\rangle>0,\ B=\langle w,Rw\rangle$，则
$$
 \lambda(A+t B)=|\langle v,Rw\rangle|\le\sqrt{KAB}.
$$
$B=0$ 直接得零，否则用算术几何平均。直和上取各块的解，范数界不依赖维数。

设格上联合态 $r$ 的真实边际积为 $s=r_1\otimes r_2$，已经有某两个态的支配
$$
             r\le C\tau_1\otimes\tau_2,\qquad C\ge1.                \tag{4}
$$
不要求 $\tau_i=r_i$。取 $0<\epsilon<1/2$，写
$$
 s_\epsilon=\bigotimes_{i=1}^2((1-\epsilon)r_i+\epsilon\tau_i),
 \qquad a=(1-\epsilon)^2,\qquad K=C\epsilon^{-2}.
$$
有 $s_\epsilon\ge as$、$r\le K s_\epsilon$。因相对积态的熵减去互信息等于两边际相对熵之和，
$$
              I(r)=D(r\Vert s)\le D(r\Vert s_\epsilon).
$$
对有限矩阵直接在各边际支撑上取对数即得。另用 (4) 的积态可得 $I(r)\le\log C$。后一上界也能由 (1)–(2) 直接得 $I(r)\le1+\log C$。

**一个有量纲无关常数的连续性界。** 记 $\delta=\|r-s\|_1$。在 $0<t<T$ 将 (3) 代入目标函数，用 $s_\epsilon\ge as$，只把线性项和第一二次项中的 $r$ 换成 $s$，得
$$
 G_t(r,s_\epsilon)\le \frac1{t+a}
                      +\delta\left(\sqrt{K/t}+K/4\right).
$$
在 $t>T$ 用 $G_t\le1/t$。于是
$$
 I(r)\le -\log a+\delta(2\sqrt{KT}+KT/4)+1/T.                      \tag{5}
$$
取 $\epsilon=\delta^{1/4},\ T=\delta^{-1/4}$，当 $0<\delta<1/16$ 时右边 $\le (5+2\sqrt C+C/4)\delta^{1/4}$。$\delta=0$ 直接成立。这里需要固定 $C$。只有迹范数趋零不保证维数增长时互信息趋零。

## 3　正距互信息的夹逼

两端格代数先取有限矩阵或有限矩阵直和，放在两份独立的格面 Hilbert 空间上。记 $r_n$ 为物理联合态，$s_n$ 为两边际积态，要求 (4) 的 $C$ 一致。连续端在相应的双面空间上有内外两份候选代数 $\mathcal B_-\subset\mathcal B_+$，带相容的正规联合态 $r$ 和积态 $s$。只需以下三条。

* 内代数的强星稠密有界词可在格上有界强星逼近，两态的词配对收敛。
* 每列一致有界的格元可抽到子列，使其在所有强收敛向量上的配对弱收敛到 $\mathcal B_+$ 的元 $x$。此时 $r_n(x_n)\to r(x)$ 及 $s_n(x_n)\to s(x)$。
* 同一弱收敛下 $r(x^*x)\le\liminf r_n(x_n^*x_n)$ 及 $s(xx^*)\le\liminf s_n(x_nx_n^*)$。若在稍大固定片上有第二条的配对，分别用 $2\operatorname{Re}r_n(y_n^*x_n)-r_n(y_n^*y_n)$ 和 $2\operatorname{Re}s_n(x_n y_n^*)-s_n(y_n y_n^*)$ 即得。这里 $y_n$ 取稍大固定片上强星逼近 $y$ 的词，允许逼近 $\mathcal B_+$ 中的 $x$。

则
$$
 \boxed{ \quad I_-\le\liminf I_n\le\limsup I_n\le I_+<\infty .\quad} \tag{6}
$$
末个有限性若内外不同，要求在含 $\mathcal B_+$ 的一对稍大正距片上也有第一条及一致支配。

下盖对 (1) 用第一条和上确界，再按 (2) 用 Fatou。对上盖固定 $\epsilon,t$，在格上取 $G_t(r_n,s_{n,\epsilon})$ 的最优元。由 (3) 可使用后两条，并以 $as_n$ 代替第二二次项的参照态。对实现上极限的子列抽取，得
$$
      \limsup G_t(r_n,s_{n,\epsilon})\le G_t(r,as)
                         =a^{-1}G_{t/a}(r,s)\quad\text{于 }\mathcal B_+.
$$
抽取允许随 $t$ 改变。格上 (2) 被积式在 $(0,1)$ 由 $K$ 上盖，在 $[1,\infty)$ 由 $1/(t(1+t))$ 上盖。反向 Fatou 和换元得
$$
     \limsup I_n\le I_+ + \int_0^\infty
                  \left(\frac1{a+t}-\frac1{1+t}\right)dt
                 =I_+-\log a .
$$
最后送 $\epsilon$ 到零。若格上一端无界，先按有限站穷尽，(1) 的内词强星稠密及 (2) 给从下收敛。可逐 $n$ 取足够大的有限截取使差小于 $1/n$ 并含物理半径 $n$ 内本站。弱极限仍由原无界片的外测试定位。

## 4　实际磁切线所需的输入

考虑原格面上两个正距片 $P,Q$，允许一片含尽某个大框外的区域。任选稍大的、仍正距的两片 $U,V$。写 $M$ 为开片磁迹乘法和重采样网，$Z$ 为乘法网。下列依赖不由弱磁律收敛单独给出。

* [分离赔率][odds]和有限格上下反射给格上 (4)。固定正距时 $C$ 只依几何，允许共同钉扎。下文[窄带稿](locality-record.md)给有限求和证明。
* [格片条件均值 (2)][subplane]和[条件密度 (2)–(4)][projection]给所用内矩形乘法和更新的强星极限。原格若用转角平均，可先固定角，收敛到旋转后的物理几何。极限旋转协变使数值不变。
* 弱极限定位用[混合交换子 (2)][mixed]。对未经测量的开片，在 $P,Q$ 的严格外侧测试，弱极限与双方外网对易，所以对任意小的 $\eta>0$ 落在 $M(P^\eta)\bar\otimes M(Q^\eta)$。沿实际磁列无须把开片和其双对偶混同。在 $M(P)=M(P^{\rm out})'$ 与 $M(Q)=M(Q^{\rm out})'$ 都成立时直接落在两内片的张量积。若一侧为 $R(A,W)=M(A)\vee Z(W)$，要有 $R(A,W)=R(V,W)'$，其中 $V$ 是 $A,W$ 外的开补。此时外测试取 $V$ 的重采样与 $A$ 外的乘法。仅此一步使用精确几何的对偶。
* 物理联合态对任意弱收敛测量的配对仍须证明。下段给只作用于实际测试的短证明，无需把联合态延拓到任意双面测量。极限联合态的正规性也可由同一证明得到。

**有限个矩阵元足够。** 沿用[双面实现 (2)–(4)][lift]的符号。两份独立整面为 $\alpha=(u,e,c_1),\ \zeta=(v,f,c_2)$，其中 $u,v$ 是略放大的 $U,V$，$e,f$ 为有正宽的外缓冲，$r_0$ 为原单面余部。引入辅助记录的条件律 $\pi(dr_0\mid e,f)$。写
$$
 \begin{aligned}
 A^2&=\frac{d\pi(du\mid e)}{d\pi(du\mid e,c_1)},&
 B^2&=\frac{d\pi(dv\mid f)}{d\pi(dv\mid f,c_2)},\\
 \nu&=\pi_{u,e}\pi_{v,f}\pi(dr_0\mid e,f),&
 D^2&=\frac{d\pi}{d\nu}.
 \end{aligned}
$$
取正平方根。三份密度和逆均有一致上界。$D^2$ 是 $(e,f)$ 的边际相对积律密度与给定 $(e,f,r_0)$ 后 $(u,v)$ 对两份局部条件律之积密度的乘积。第 2 条概率输入可用于各因子，先在有界端切小块，按条件律链式逐个用[截去薄带的四核式][projection]。每次先固定各小块到对侧的正距，条件资料可以与任一端相接。无界一侧交换目标和对侧即可。这里缓冲及略大片可取有限直角片，只须容纳原本的曲边区域。

在格上对给定 $e,f,r_0,c_1,c_2$ 的 $u,v$ 条件律作平方根变换，向量 $A B D$ 恰给真联合态。因为在计数测度上它为 $\sqrt{d\pi_{e,f}/d(\pi_e\pi_f)}\,\sqrt{\pi(u,v\mid e,f,r_0)}$，对其余记录积分即得。无限侧先测试有限站。每个实际测试 $x_n$ 都与 $e,f$ 的乘法对易。故用
$$
          D^*=\sum_{i=1}^m L_i(u,e) R_i(v,f) H_i(r_0)
$$
替换 $D$ 后，记 $\xi_i=A B L_i R_i$、$g_{ij}=E(\overline H_i H_j\mid e,f)$，配对精确等于
$$
                     \sum_{i,j}\langle\xi_i,x\,g_{ij}\xi_j\rangle .   \tag{7}
$$
这是逐 $(e,f)$ 积掉辅助记录。式中格标略去，只用有限个函数。$D^*$ 可取有界连续柱函数的有限和，使 $D-D^*$ 在 $\nu$ 和格上 $\nu_n$ 的均方误差上极限任意小。理由为真实记录上的强收敛、柱测试稠密及双向密度界。替换后的向量误差恰为 $\|D-D^*\|_{L^2(\nu)}$，格上相同。

由条件均值强收敛和 $(e,f)$ 真实联合律对独立边际的双向界，(7) 的每个 $g_{ij}\xi_j$ 在双面上强收敛。这里先用真实 $(e,f)$ 上的柱测试逼近条件均值，再换到独立边际。$\xi_i$ 同理。故任一弱收敛的测试列都有 (7) 的极限。极限的有限和是正规泛函。它们随逼近精度在与 $e,f$ 乘法对易的代数上按泛函范数成 Cauchy 列，可直接对两份 $D^*$ 用同一有限 Gram 展开和 Cauchy 不等式。所得极限在内生成词上由强星收敛即原物理态，故在两略大片上也为该正规态。乘上略大片的有界强星收敛词仍可这样配对，满足第 3 节第三条。格上的 $s_n$ 只用独立真空向量。

这样在[正距传递 (1)][limit]中可分别取 $\mathcal B_-=M(P)\bar\otimes M(Q)$、$\mathcal B_+=M(P^\eta)\bar\otimes M(Q^\eta)$。有对偶时可同取内片，包括有对偶的混合记录。在没有对偶时只能取外邻域的下确界。若两片同时严格嵌套，取一个共同增大的实参数，正距量非降，除可数跳点外上下界合并。

## 5　Lean 的分工

有限矩阵部分可先独立实现三条。给出正半定 $R,S$、$R\le KS$ 和 $t>0$，在 $S$ 的支撑解 Sylvester 方程并由最大奇异向量证明 (3)。再由两个态的外积支配构造 $s_\epsilon$ 并证明 (5)。最后将 (6) 写成标量积分的夹逼，只把有限 $G_{t,n}$ 的近最优值可由一致有界测试实现、固定 $t$ 的弱上界和内词下界作为外部接口。接原模型时不允许把后两项从弱分布收敛直接推出。第 4 节明确分开了网的定位和联合态配对。

[limit]: ../../20261211-ising-c4-07-radial-comparison/cone/limit.md
[lift]: ../../20261211-ising-c4-07-radial-comparison/cone/lift.md
[mixed]: ../../20261214-fixed-point-subtraction/work/mixed.md
[subplane]: ../../20261211-tangent-uniqueness/fk/subplane.md
[projection]: ../../20261211-tangent-uniqueness/fk/projection.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
