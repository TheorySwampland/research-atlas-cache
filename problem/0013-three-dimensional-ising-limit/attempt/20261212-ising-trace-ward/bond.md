# 裸键长响应的轴向下界

Lacia，`ising-trace`，`t17z` 原生子代理 bond，2026-12-12。手证候选，未形式化。对三维最近邻、单位耦合、精确临界、零场、无限体积自由态取
$$
 G(x)=E[\sigma_0\sigma_x],\quad G(x,y)=G(y-x),\quad q_n=G(ne_1),\quad
 Q_n=[-n,n]^3\cap\mathbb Z^3,\quad B_n=\sum_{Q_n}G^2,
 \quad E_x=\sum_{|d|_1=1}(\sigma_x\sigma_{x+d}-G(d)).
$$
凡下文轴向距离 $n$ 都取正整数。对充分大 $n$ 有
$$
 \boxed{\quad H(n):=E[E_0 E_{n e_1}]\ \ge\ c\, q_n^2/B_n^2\ \ge\ c' n^{-4}.\quad}       \tag{1}
$$
同一下界适用于一个固定最近邻键与其平移键，亦允许两端键向各异。常数不依赖 $n$。没有假设临界指数存在、正则变化、全尺度严格幂或连续极限。

若用无量纲最近邻耦合 $J(\ell)$ 延拓键长，$J(1)=\beta_c$，每键的对数长度增量取两端 Weyl 参数的平均，则对一站参数取局部重加权密度的对数导数，正好是 $J'(1)E_x/2$。这里将有限改键的 Boltzmann 权之比除以其原态均值。$J'(1)\ne0$ 时，这个定义**排除**轴向 $o(n^{-6})$。$J'(1)=0$ 时该响应为零。两种选择都在同一未变形模型取值，题定模型本身未规定这种延拓。正负号约定或非零常数倍不改变排除结论。这里没有证明该响应满足平移 Ward 恒等式。下界也不适用于经相消、扣掉热方向或依尺度定义的应力迹，不能据它否定 Ising CFT 或 Comparator C。

## 来源与增量

* 取 research-atlas-cache `ab9632640a3ba8c421cf76e5ea015559c54c59b5` 的同题工作稿。[带标记方向式 (3)](../20261211-ising-c4-03-even-channel/orientation.md)给下文的行列式比较。[远窗 (3)–(4)](../20261205-four-source-bubble/remote-hole.md)在边际尺度给首次命中估计。[普通根留盒](../20261211-tangent-uniqueness/paper/local.tex) 的式 `localface` 及[折叠与披露](../20261211-critical-magnetic-path/paper/reflection.tex)给根留盒的有限图证明。
* ising-model-cache `a25e2032d83be956f9afb9f43955ea91b687bb3e` 的[真实热桥 (10)、(13)–(15)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/local-thermal-bridge.md)和[热谱 (1)、(3)–(5)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/thermal-magnetic-spectrum.md)在 $q_n=n^{-p}\ell(n)$、$1\le p<3/2$、$\ell$ 慢变时给 $H(n)\gtrsim1/(n^6q_n^2)$。这里改用同侧轴向割线、余图上的行列式及普通完整根的披露，不用独立骨架。保留全部 $B_n$ 后，仍能在全部充分大整数尺度得到 (1)。不把旧稿的条件直接撤掉。
* 强下界 (1) 的磁输入取 research-release `b98cecb923375d19c3c65adbbb14f372897bf8ae` [Lemma 5.8](https://github.com/ACACIA0047/research-release/blob/b98cecb923375d19c3c65adbbb14f372897bf8ae/paper/ising/en/tex/en/inverse.tex) 及其前面的 MMS、轴凸性。该处两条尺度比有[对应的 Lean 源码](https://github.com/ACACIA0047/research-release/blob/b98cecb923375d19c3c65adbbb14f372897bf8ae/paper/ising/material/ising-lean/base/NonGaussianQFT/Scale/Ratio.lean)和[定位表](https://github.com/ACACIA0047/research-release/blob/b98cecb923375d19c3c65adbbb14f372897bf8ae/paper/ising/material/ising-lean/INDEX.md)第 95、97、99、105 项，调用时带上实际临界态的 MMS、逆能量界和滑动红外界。这里沿用这些输入，未重编。后文热下界是另行推导。

## 只用公开磁不等式的短证

先给不依赖本机候选链的较弱排除。令 $H_2(n)=\operatorname{Cov}(\sigma_0\sigma_{e_2},\sigma_{n e_1}\sigma_{n e_1+e_2})$。记 $F(j)=G(ne_1+j e_2)$。对任意四个不同标记，写 $\sigma_{ij}=\sigma_i\sigma_j$，有
$$
 \operatorname{Cov}(\sigma_{ij},\sigma_{kl})
 \ge |G(i,k)G(j,l)-G(i,l)G(j,k)|.
$$
例如在四源加真空的双电流中，协方差是两种交叉分划的质量之和，两种交叉乘积之差则是它们的质量之差。由此 $H_2(n)\ge q_n^2-F(1)^2$。关于 $x_1=n/2$ 的格反射正性给 $F(j-k)$ 正半定，故这个 Gram 空间中相邻向量距离的望远镜给
$$
 q_n-F(m)\le m^2(q_n-F(1)).
$$
整层镜的反射正性来自给定镜面后的条件平方，半整层镜用跨面键因子 $\cosh\beta_c(1+\tanh\beta_c\,\sigma_i\sigma_j)$ 的非负展开。取 $m=2n$，由 MMS 得 $F(m)\le q_{2n}$，遂有
$$
 (q_n-q_{2n})^2\le q_n(q_n-q_{2n})\le4n^2 H_2(n).
$$
若 $n^5 H_2(n)\to0$，沿 $n,2n,4n,\dots$ 求和并用 $q_n\to0$ 将有 $q_n=o(n^{-3/2})$。由 MMS 则 $\sum_{Q_{4n}}G=o(n^{3/2})$ 且 $n\sum_{k=0}^{4n}(k+2)q_k=o(n^{3/2})$，违反 [Duminil-Copin–Panis，arXiv:2404.05700v2，Thm 1.3 (1.13)](https://arxiv.org/pdf/2404.05700v2#page=5)。这里 $L(\beta_c)=\infty$，$q_n\to0$ 只用同文红外上界 (1.6)。故 $\limsup n^5 H_2(n)>0$，GKS 给 $H(n)\ge H_2(n)$。

## 全尺度磁输入与同侧几何

以下证明 (1)。只采用
$$
 c(r/t)^2\le q_t/q_r\le C r/t\quad(1\le r\le t),\qquad
 q_{|x|_1}\le G(x)\le q_{|x|_\infty},
 \qquad q\ \text{非增且凸}.                                             \tag{2}
$$
由此 $q_r\le C/r$，$\sum_{Q_n}G\le C n^3q_n$。对 $M=n^2q_n\gtrsim1$，
$$
 B_n\le 1+C\sum_{k=1}^n \min\{1,M^2/k^2\}\le C' M .                 \tag{3}
$$
任意固定倍半径的 $B_{Ln}\lesssim_L B_n$，从 $Q_{Ln}\setminus Q_n$ 逐点用 $q_n$ 且 $B_n\gtrsim n^3q_n^2$ 即得。

取 $a=-ne_1,b=-Kn e_1$，其中 $K$ 是大固定整数。小盒 $\Gamma=Q_{\lfloor n/8\rfloor}$ 内取 $U,V$ 两盒，中心分别为 $0,se_1$，$s=\lfloor\epsilon n\rfloor$，每盒半径 $\lfloor\eta n\rfloor$。先取 $K$ 大，再取 $0<\epsilon\ll1$，最后 $0<\eta\ll\epsilon$。令 $h=q_n$。对 $u\in U,v\in V$，
$$
 G(a,u)G(v,b)-G(a,v)G(u,b)\ge c h^2 .                              \tag{4}
$$
确实，选大整数 $L$ 使 $q_{Ln}\le q_n/2$，凸性给 $q_n-q_{n+s}\ge c(s/n)q_n$。以 $Kn$ 前半段割线及 (2) 得 $q_{Kn}-q_{Kn+s}\le C(s/(Kn))q_{Kn}$。两中心的差因而至少为 $c(s/n)q_n q_{Kn}$。偏离中心时由 MMS 把轴距前后移动至多 $3\eta n$，同一凸性上界给各因子相对误差 $O(\eta)$，于是得 (4)。以下所有几何常数均固定。

## 留在小盒的普通根

在有限大自由宿主 $D$，取源 $uv,\varnothing$ 的独立双电流，$S$ 为总支撑中含 $u,v$ 的完整分量。对每个固定充分大 $n$，所有足够大宿主都有
$$
 G_D(u,v)\Pr_D^{uv,0}(S\subset\Gamma)\ge c h .                     \tag{5}
$$
复核[内盒稿](../20261211-tangent-uniqueness/paper/local.tex)的关键一步。关于 $\Gamma$ 外一张相邻格点平面 $\Pi$ 取对称宿主，$D_+$ 为包含 $u,v$ 的开半边，$\theta$ 为镜射。对每个可能的 $S\subset D_+$，其双流内部权记为 $m(S)$，$Z$ 是无源电流配分和。取
$$
 d_S=Z_{D\setminus(S\cup\theta S)}/Z_D,\quad
 v_S=(Z_{D\setminus S}/Z_D)^2,\quad
 w_S=(Z_{D_+\setminus S}/Z_{D_+})^2 .
$$
GKS 逐步恢复与 $\theta S$ 相接的边给 $d_S\le\sqrt{v_S w_S}$。按 $m(S)$ 分别求和，三者给 $G_D(u,v)-G_D(u,\theta v)$、$G_D(u,v)\Pr(S\subset D_+)$、$G_{D_+}(u,v)$。第一式由折叠单流，触面时沿折叠路径把 $v$ 换为 $\theta v$。Cauchy 及 GKS 得 $G_D(u,v)\Pr(S\not\subset D_+)\le2G_D(u,\theta v)$。

每一面只取从 $u$ 沿 $\Gamma$ 内路径首次出盒至该面的事件。它只读有限键的占据性，故六面可独立用各自对称耗尽。一组键全空的源流概率是删键后与原图的有源配分和之比，可用原自旋中 $\sigma_u\sigma_v$ 乘删键指数的期望除以 $G_D(u,v)$ 表示，真空同理。容斥即有与耗尽无关的局部收敛。六面成本合计至多 $C q_n$，而 $G(u,v)\gtrsim h/\epsilon$，选小 $\epsilon$ 即证 (5)。

## 首次命中与热响应

有限自由宿主 $D$ 足够大，以下估计均匀。$G_D$ 在删点处补零。用 $A_D(a,u;v,b)$ 表示 $au,vb$ 双电流两源分量分离的权，已除以 $Z_D^2$。记 $Q^D_{au}$ 为 $au,0$ 总支撑的源分量律。揭示一个源分量给
$$
 A_D(a,u;v,b)=G_D(a,u) E_{S\sim Q^D_{au}} G_{D-S}(v,b).
$$
同一四源加真空记录中，$G_D(a,u)G_D(v,b)$ 对应分划 $au|vb$ 及全部接通，故 $A_D$ 至少为此乘积减 $G_D(a,v)G_D(u,b)$。换源另给 $G_D(x,y) Q^D_{xy}(w\in S)=G_D(x,w)G_D(w,y)$。

独立均匀选 $u\in U$、$v_1,\dots,v_N\in V$。在一对独立真空中删去前 $i-1$ 个查询站所在的全部分量，余图记 $D_i$，$\Gamma_i=D_i\cap\Gamma$。以下求和计两个方向。
$$
 \sum_{i\le N} E[G_{\Gamma_i}(u,v_i) A_{D_i}(a,u;v_i,b)]
 \le \beta_c\sum_{k\sim l\text{ in }\Gamma}
        E_u[G_D(k,u)^2] A_D(a,k;l,b).                              \tag{6}
$$
复核[首次命中](../20261205-four-source-bubble/remote-hole.md)的计数。在图 $F=D_i$ 先抽 $S\sim Q^F_{au}$。当 $v=v_i\notin S$ 时，对 $G_{\Gamma_i}(u,v)$ 从 $v$ 到 $S$ 用 Simon–Lieb，边 $lk$ 满足 $l\notin S,k\in S$。具体地，给 $\Gamma_i$ 上 $vu$ 源流配一份 $\Gamma_i-S$ 真空流。从 $v$ 的源路首次进 $S$ 必经一条这样的 $lk$，将每条可能边按第一色重数计入可得上界。去一个该边的第一色单位取出因子 $\beta_c$，保留 $v,l$ 在删图总支撑内相通的条件。在删图沿 $vl$ 路换源，再丢掉相通条件，得每项上界 $\beta_c G_{\Gamma_i-S}(v,l)G_{\Gamma_i}(k,u)$。

删图一腿以 $G_{F-S}(v,l)$ 上盖，另一腿以 $G_D(k,u)$ 上盖。乘余图 $G_{F-S}(v,b)$ 和源权取均值，保留部分为
$$
 \begin{aligned}
 &G_F(a,u) E_S[\mathbf1_{k\in S}G_{F-S}(l,v)G_{F-S}(v,b)]\\
 &\quad=G_F(l,b) E_{T\sim Q^F_{lb}}
      [\mathbf1_{v\in T}G_{F-T}(a,k)G_{F-T}(k,u)] .
 \end{aligned}
$$
两边都在分离记录 $au|lb$ 中标 $k\in S,v\in T$，由一次访问式先后揭不同分量。上盖最后一腿为 $G_D(k,u)$，剩下的是 $ak|lb$ 分离权且 $v_i$ 真在 $lb$ 分量中。若 $u$ 已删，原左端为零，直接以非负右端上盖。其他删点亦按零延拓。

将已揭真空分量放回，余图的 $Z_F^2$ 与分离权分母抵消，恰得原 $ak|lb$ 分离权再要求两个源分量都未遇先前查询、$lb$ 分量命中本次。对每个预取的查询表和每份分离记录，至多一个 $i$ 成功，故有 (6)。

**左侧的两个随机因子。** 对固定当前 $u,v_i$，在同一揭示中也有
$$
 \begin{aligned}
 E[G_{D_i}(x,y)]&=G_D(x,y)\Pr_{Q^D_{xy}}(S\text{ 避开先前查询}),\\
 E[G_{\Gamma_i}(u,v_i)]&\ge G_D(u,v_i)
       \Pr_{Q^D_{uv_i}}(S\subset\Gamma,\ S\text{ 避开先前查询}).
 \end{aligned}                                                     \tag{7}
$$
这里同时平均先前查询。第二行先在 $D_i$ 中只保留完整根留在 $\Gamma$ 的质量。缩小宿主至 $\Gamma_i$ 时每个这种根的外配分比 $(Z_{D_i-S}/Z_{D_i})^2$ 只增，故保留量由 $G_{\Gamma_i}$ 上盖。再放回已揭真空分量，即为第二行右边。没有假设两种观测独立。

对 $(x,y)=(u,v_i),(a,u),(v_i,b)$，一枚均匀旧查询 $w\in V$ 的访问质量 $E_w G_D(x,w)G_D(w,y)\le C h^2$。其中至多一腿有近点，利用 (2) 的一次行和即可。由 (5)、(7)，
$$
 E G_{\Gamma_i}(u,v_i)\ge c h-C(i-1)h^2,\qquad
 E[G_D(x,y)-G_{D_i}(x,y)]\le C(i-1)h^2 .
$$
令 $\Delta_i$ 为 $(a,u),(v_i,b)$ 两项非负删损之和。用较小配对的满图上盖及 (4)，在每份余图上
$$
 A_{D_i}(a,u;v_i,b)\ge c h^2-C h\Delta_i .
$$
此处先固定 $n$ 取大宿主，(4) 在 $D$ 中仍有一半严格余量。乘 $G_{\Gamma_i}\le C h$ 并取均值，每项至少 $c' h^3-C'(i-1)h^4$。取 $N=\lfloor c_*/h\rfloor$ 且 $c_*>0$ 固定充分小，(6) 左侧至少 $c h^2$。右侧 $E_u G_D(k,u)^2\le C B_n/n^3$。同一键两种方向的分离质量之和是 $\operatorname{Cov}_D(\sigma_{ab},\sigma_{kl})$，故取自由耗尽后得到
$$
 \sum_{x\in\Gamma}E[E_x\sigma_a\sigma_b]\ge c n^3 h^2/B_n .        \tag{8}
$$
多计的键均由 GKS 非负。

## 反射回两枚短键

令 $T=\sum_{x\in\Gamma}E_x$，$Y=\sigma_a\sigma_b-G(a,b)$。在 $x_1=-\lfloor n/4\rfloor$ 反射，$T,Y$ 在两侧。Lebowitz 不等式即删去四点连通的非正项，给 $E[(\theta Y)Y]\le C h^2$。由 (8) 和反射 Cauchy，
$$
 E[(\theta T)T]\ge c n^6 h^2/B_n^2 .
$$
反射后任两热星时间间距至少 $m=\lfloor n/8\rfloor$。轴距 $d\ge3$ 时加任意横移的协方差绝对值至多 $H(d)$，由关于时间中垂面的反射 Cauchy 得出。$H(d)$ 非增，因相邻距离满足 $H(d)^2\le H(d-1)H(d+1)$，取相应两个深度相差一层的热星向量即可，配合非负及有界性。于是左边至多 $C n^6 H(m)$。在这套论证中用 $8n$ 替代 $n$，由 (2)、(3) 及固定倍 $B$ 比较，即证 (1)。

## 局域替换

任给两个非空偶数基数的固定有限站集 $A,B$，记 $\sigma_A=\prod_{i\in A}\sigma_i$。事实上对充分大整数 $n$，
$$
 \operatorname{Cov}(\sigma_A,\sigma_{n e_1+B})\asymp_{A,B} H(n).   \tag{9}
$$
只需常数比较。两个独立副本 $\sigma,\tau$，令 $\xi_i=\sigma_i\tau_i$。给定 $\xi$，在同标边上 $\sigma$ 服从耦合 $2\beta_c$ 的零场 Ising，其余边断开。展开成实键 $\omega$ 和逐簇公平符号后，$(\xi,\omega)$ 权正比于
$$
 2^{k(\omega)}e^{-2\beta_c |D(\xi)|}
      (e^{4\beta_c}-1)^{|\omega|}\mathbf1_{\omega\subset D(\xi)},
 \qquad D(\xi)=\{i\sim j:\xi_i=\xi_j\}.
$$
$k$ 计连通分量含孤点。两组协方差写成 $E[(\sigma_A-\tau_A)(\sigma_{n e_1+B}-\tau_{n e_1+B})]/2$，故等于二倍以下事件概率。两组各自的 $\xi$ 乘积都为负一，且各簇所含两组标记总数为偶数。对于两条单键，这要求两种标号各有一条连接两端相应标记的实路。

从星中任一对单键的上述连接事件出发，取两个固定外盒，各含本端所有标记且互隔远距。保留两路各自从第一盒最后一次出盒至第二盒随后首次入盒的段及其跨界边，两段外部互不相交，每端两枚内边界入口互异。盒内将两条路各接至一组同标点，使一条收一个、另一条收其余奇数个标记。给出一种布置。取更小同心内盒，全部标记严格在内。选第一坐标最大的一个标记，沿正第一方向直行至内盒外邻层的一枚门，余下标记在去掉这条短线的内盒内仍可连通，并接到负第一面外的一枚门。连通性可沿负第一方向走到内盒负面，遇短线的点在短线所在行且其自身只可能在该线负侧。两盒间的闭格壳取足够厚，连至两枚入口只需两条不交路，允许交换门的对应。此壳删任一点仍连通，因为每层立方体表面各面方格删一点后仍连通，邻面仍有共同点，相邻两层间有多条不共端点的径向边。故由两路版 Menger 定理可接。令两支各沿保留外路的标号取值，打开所需边、关闭其它触盒边。每端两支均为奇数个标记且两种标号各一支，最终每簇的标记总数均偶。外路即使另有旁支也不影响此结论。

每次只改固定盒内的标号及触盒边，权比有统一正下界，原像数一致有界。在充分大的有限自由宿主做完后取极限，即得 (9) 的下界。反向时原事件中每种标号均有一簇在每端含奇数枚标记，因此两种标号各有一条跨盒路，照样改成指定两条单键即可。由 GKS 和有限展开，(1) 的下界因此也适用于非平凡、各非恒定项系数同号的固定局部偶自旋多项式的自身平移协方差。这里按消去 $\sigma_i^2=1$ 后的多线性展开计系数，常数项任意。带相反系数的线性组合没有这一推论。

## 对本端原格代表的限制

设 $F$ 是固定的中心化、翻号偶、连续面函数，例如[面代表稿 (4)](plane.md)按其条件所得的函数。若 $F$ 非常数，且公平独立自旋下所有非恒定 Walsh 系数同号，则
$$
                   E[F F_{n,0}]\ge c_F n^{-4}\qquad(n\gg1).         \tag{10}
$$
事实上，取一枚非零系数 $c_A$，在公平乘积律下给定越来越大的有限面片取条件均值。所得的有限多线性展开只保留面片内的全部系数，且由乘积拓扑的紧性、$F$ 的连续性一致逼近 $F$。若所有非常数系数都为零，$F$ 已是常数。每个包含 $A$ 的面片上，把该多项式按临界自由态计算平移协方差，GKS 逐项非负，保留 $c_A^2$ 对应的自协方差，用 (9) 及 (1)，再送面片至全平面即得 (10)。因此只要面代表稿的 $O(n^{-6})$ 成立，代表或为零，或必有相反符号的非恒定系数。这里使用的是公平乘积律的展开，协方差仍取临界自由态。

再令 $A_n$ 为任一中心化、自身关于 $x_1=0$ 镜偶的平方可积读数，仅读 $|x_1|<n/2$ 内，自平移二点 $E[A_n\tau_{n e_1}A_n]=O(n^{-6})$，其中 $\tau_x$ 把读数移到 $x$。在横向位移 $y\perp e_1$ 上一致有
$$
 \frac{|E[A_n E_{n e_1+y}]|}{H(n)}
    \le \sqrt{\frac{E[A_n\tau_{n e_1}A_n]}{H(n)}}
    \le C/n.                                                        \tag{11}
$$
第一步用中垂面反射 Cauchy，第二步用 (1)。这适用于[单元稿](cell.md)和面代表稿各自的候选上界。投向热方向的系数小至 $O(1/n)$ 仍然可以在 $n^6$ 单位下贡献非零反射范数，(11) 没有给它比本身范数更小的估计。
