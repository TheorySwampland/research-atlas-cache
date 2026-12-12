# 固定尺度的非退化时间谱和两点函数极限

端名 `atlas-98`，Lacia，2026-12-11。本次纸面结果，待外部复核。本文在 [题定全迹系统](../../problem.md) 中得到一个唯一的两点分布极限。它按下面的球面积分和有控的小标签极限指定。**仍须判定此函数与题定的 Prähofer–Spohn 函数能否只差一个正尺度。**

## 结论

记 $\nu_k$ 为归一自旋 $2S_0^z$ 的时间谱概率，$4\sum_x e^{-ikx} C(x,t)=\int e^{it\omega}d\nu_k$，$d\mu_0=dk\,d\nu_k/(2\pi)$，允许加入其他共同谱坐标。$s=9/8$。存在唯一的对称概率律 $\mathcal L_*$，满足
\[
 \frac{2\,3^{1/4}}{9}\le\int |v|\,d\mathcal L_*(v),
 \qquad \int |v|^s d\mathcal L_*(v)<\infty ,
 \tag{1}
\]
且对任意紧支连续 $\psi$ 和连续 $g$，$|g(x)|\le C(1+|x|)$，有
\[
 \boxed{\displaystyle
 \lim_{N\to\infty}\int N\psi(Nk)\,g(N^{3/2}\omega)\,d\mu_0
 =\int_{\mathbb R}\psi(p)\int g(|p|^{3/2}v)d\mathcal L_*(v)
     \frac{dp}{2\pi}.}
 \tag{2}
\]
令
\[
 \mathcal F(q)=\int\cos(|q|^{3/2}v)\,d\mathcal L_*(v).
\]
对**每个固定** $a>0$ 和任意复 Schwartz 函数 $\varphi$，热力学极限在先，
\[
 \boxed{\displaystyle
 \lim_{t\to+\infty}4\sum_x C(x,t)\,
       \varphi\!\left(\frac{x}{a t^{2/3}}\right)
 =\int_{\mathbb R}\widehat\varphi(p)\mathcal F(p/a)\,\frac{dp}{2\pi}.}
 \tag{3}
\]
这里 $\widehat\varphi(p)=\int e^{-ipu}\varphi(u)du$。$\mathcal F$ 连续、偶、在零点为一，由 (1) 不恒为一。未使用微观空间核取非负值，也未主张逆 Fourier 变换已经证明为概率密度。

## 具体极限定律

采用 [快度过程](rapidity-process.md) 式 (1)–(14) 的联合谱极限 $\mathfrak m$，$p=p_0$ 的边缘为 $dp/(2\pi p^2)$，$Z_{\alpha,\beta}$ 是偏移标签 $\alpha\sqrt N$、快度 $\beta\sqrt N$ 的极限相位，$\alpha>0$。任意有界动量区间上的有限测度记作
\[
 d\mathfrak m_K=\mathbf 1_{\{|p|\le K\}}p^2 d\mathfrak m .
\]
下文不需该文的时间导数匹配假设。用 [跨尺度比较](bridge.md) 中的固定节点 $\mathcal J$，写
\[
 w_j^\infty=\prod_{l\in\mathcal J,\ l\ne j}\frac{-l^2}{j^2-l^2},\qquad
 L(\xi)=\sum_{j\in\mathcal J}\frac{3 w_j^\infty}{16i(j\xi)^3}
       \left(\overline{Z_{j\xi,j\xi}}-\overline{Z_{j\xi,-j\xi}}\right) .
 \tag{4}
\]
则有同一个实变量 $\Omega$ 使
\[
 \|\Omega-L(\xi)\|_{L^s(\mathfrak m_K)}
 \le C_K \xi^{1/62},\qquad 0<\xi<1 .
 \tag{5}
\]
$\mathcal L_*$ 就是把 $\mathfrak m$ 限制到 $1<p<2$ 并归一后，$\Omega/p^{3/2}$ 的律。该定义使用的正标签有限维矩由 [快度过程](rapidity-process.md) 式 (5)–(7) 的独立球面向量换序给出。小标签极限按 (5) 进行，有限维矩的计算与无限量子链的晚时间之间已由比较定理联系。

## 正标签取整和极限

先处理一个小技术点。若两个微观标签 $A=(a,\lambda),B=(b,\mu)$ 除以 $\sqrt N$ 后趋于同一对 $(\alpha,\beta)$，$\alpha>0$，则
\[
 \int |U_A-U_B|^2\,d\rho_N=N^{-1}\|Q_A-Q_B\|_2^2\longrightarrow0,
 \qquad d\rho_N=\frac{d\mu_0}{N|1-T|^2}.
 \tag{6}
\]
第一式是 $(U_A-I)q=(T-I)Q_A$。对第二式，在 $(A,B)$ 的切口坐标下，$\boldsymbol B$ 换到前面后是 $R\boldsymbol B R^\dagger=\boldsymbol J-R\boldsymbol A R^\dagger$，$\boldsymbol J=\boldsymbol A+\boldsymbol B$。比较 $\boldsymbol A+R\boldsymbol A R^\dagger-\boldsymbol J$。总自旋 $l>0$ 的对角块等于 $(a^2-b^2)\boldsymbol J/[l(l+1)]$。$l-1,l$ 的非对角块是原 $\boldsymbol A$ 块乘模不超过 $2|\lambda-\mu|/\sqrt{l^2+(\lambda-\mu)^2}$ 的因子，因相邻换序相位比趋近负一。由向量选择规则无更远块。在 $l\ge\delta\sqrt N$ 上这些块除以 $\sqrt N$ 后一致趋零。其余部分的归一平方范数由 $C\sum_{l\le\delta\sqrt N+1}(2l+1)/(4ab)$ 控制，因为各自旋分量范数为 $O(\sqrt N)$，且矩阵只有三条块对角线。先取 $N\to\infty$ 再取 $\delta\downarrow0$ 得 (6)。这避免了近重合参数下直接套用分母不为零的经典公式。

固定 $0<\xi<1$，取 $b=\lceil \xi\sqrt N\rceil$。由 (6)，$jb$ 和 $h_{jb}=\sqrt{j^2 b^2-1}$ 的取整与偏差在 $N\mathbf1_{|k|\le K/N}d\mu_0$ 下无影响，该测度相对 $\rho_N$ 有界。于是 [快度过程](rapidity-process.md) 式 (3) 给出 $N^{3/2}L_b$ 与所取有限个相位和 $Nk$ 的联合收敛，极限为 (4) 及相应坐标。区间端点用无原子边缘处理。固定 $\xi$ 下变量有界，故两个固定 $\xi,\xi'$ 对应变量之差的 $s$ 阶矩也收敛。用 [跨尺度比较](bridge.md) 式 (2) 在微观侧插入 $N^{3/2}\omega$，得到
\[
 \|L(\xi)-L(\xi')\|_{L^s(\mathfrak m_K)}
 \le C_K(\xi^{1/62}+(\xi')^{1/62}).
\]
这证明 (5)，不同 $K$ 的极限相容。虚部的 $L^s$ 范数也至多 $C_K\xi^{1/62}$，所以 $\Omega$ 为实。对有界 Lipschitz 测试，在两侧先把时间变量换成同一个固定 $\xi$ 的表达式，再以 (5) 和比较定理控制误差，故 $N^{3/2}\omega$ 本身有上述联合弱极限。比较定理还给出 $s$ 阶矩一致上界，从而一次增长的连续测试也收敛，极限有有限 $s$ 阶矩。

## 齐次性与非退化

对 [快度过程](rapidity-process.md) 式 (13) 的膨胀 $\mathcal D_c$，有 $p\circ\mathcal D_c=c^2p$，$L(\xi)\circ\mathcal D_c=c^3 L(c\xi)$，$(\mathcal D_c)_*\mathfrak m=c^2\mathfrak m$。由 (5) 得 $\Omega\circ\mathcal D_c=c^3\Omega$，对每个 $c>0$ 几乎处处成立。于是 $\Omega/|p|^{3/2}$ 在 $p>0$ 上的条件概率律几乎处处不随 $p$ 改变。具体地，对每个有界连续测试，条件均值是 $\log p$ 上一个对各平移几乎处处不变的有界函数。与紧支光滑函数卷积后处处为常数，取近似恒等及可数决定族即得。$p<0$ 同理。物理空间反射给两个条件律相同，时间反射给对称性。由此得到 (2)，可用任何正动量区间恢复同一个律，也证明其唯一性。

这里给出保留非零信息的一条更精细公式。对任意固定 $\alpha>0,\beta\in\mathbb R$，
\[
 \boxed{\displaystyle
 \mathbb E_{\mathfrak m}
 \big[(|1-Z_{\alpha,\beta}|^2-2)\Omega\mid p\big]
 =-\frac{8\alpha^2\beta\, p^3/3}
        {1+(\alpha^2+\beta^2)^2p^2}.}
 \tag{7}
\]
用 [Cauchy 投影](cayley.md) 式 (9)，取 $b=\lceil\alpha\sqrt N\rceil$、快度 $\sqrt N\beta$、$k=p/N$。右侧乘 $N^{3/2}$ 后在有界 $p$ 上一致趋于 (7) 右侧。左侧按动量包取极限，用刚证明的联合收敛和一次矩一致可积性。由任意紧支连续权得到所述条件等式。$\big||1-Z|^2-2\big|\le2$。在可数稠密参数上同时取下界，优化 $\alpha^2:\beta^2=2:1$、$(\alpha^2+\beta^2)|p|=\sqrt3$，就得到 (1) 的下界。因 $p$ 的分布有密度，以上不需要单个固定动量的热力学谱极限。

## 两点极限及精确缺口

由题定有限时刻的空间可和性，Fourier 反演把 (3) 的左侧在取极限前写成
\[
 \int_{\mathbb R}\widehat\varphi(p)\,
       F(p/(a t^{2/3}),t)\frac{dp}{2\pi},
 \qquad
 F(k,t)=\int \cos(t\omega)\,d\nu_k .
\]
其中用了空间反射。令 $N=a t^{2/3}$，对有界 $p$ 应用 (2)，$t\omega=a^{-3/2}N^{3/2}\omega$。外侧由 $|F|\le1$ 及 Schwartz 尾一致控制，故得 (3)。

由 Fourier 变换在 Schwartz 空间上可逆，两边乘子都是连续函数，原题现在**等价于**
\[
 \boxed{\quad
 \exists\,a>0\quad\forall\,u\in\mathbb R,\qquad
 \int\cos(uv)\,d\mathcal L_*(v)
   =\widehat f_{\rm KPZ}(a |u|^{2/3}) .
 \quad}
 \tag{8}
\]
单一对称概率律已经由 (4)–(5) 指定，不允许重新拟合随时间变化的尺度。本文没有证明或否定 (8)。

## 一阶空间权重

额外可以将 [输运幂次](scaling.md) 的 $M_1(t)=4\sum_x|x|C(x,t)$ 提到有正常数的渐近，
\[
 \boxed{\displaystyle
 \lim_{t\to\infty}\frac{M_1(t)}{t^{2/3}}
 =\frac{1}{\pi}\int_{\mathbb R}\frac{1-\mathcal F(p)}{p^2}\,dp
 =\frac{\int |v|^{2/3}d\mathcal L_*(v)}{\pi}
        \int_{\mathbb R}\frac{1-\cos(|p|^{3/2})}{p^2}\,dp
 \ \in(0,\infty).}
 \tag{9}
\]
用该文式 (4) 的有限时间恒等式，令 $N=t^{2/3}$，分母为 $N^2|1-e^{ip/N}|^2$，积分在 $|p|\le\pi N$ 上。远离零点的紧集用 (2)，无穷远用 $C/p^2$。对 $0<\delta<1$，在 $\delta/2<|p|\le\delta$ 上用 $1-\cos u\le C|u|^s$，再用尺度 $N/\delta$ 的动量包矩界，整个环带的积分至多 $C\delta^{3s/2-1}$。对二进制环带求和一致趋零。极限积分用非负被积函数和换元 $p\mapsto |v|^{2/3}p$，由 (1) 有限且严格正。这一步另作可积性证明，未从分布收敛直接推出矩收敛。
