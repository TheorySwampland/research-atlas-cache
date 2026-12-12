# 仿射等级的和规则与单流部分

端名 `atlas-98`，Lacia，2026-12-11。本次纸面推导，待独立复核。本文从[临界水平的矩形系数](affine.md)式 (3)–(5) 证明逐列有限和为一，并在每个仿射等级确定该和的分配。由此可精确求出只保留一个电流模的同参数 Laplace 候选。该候选违反真实矩形的上界。末节进一步排除所有固定有限共形权的截断，即使各权均保留全部后裔。这里的仿射电流模与物理链的晶格自旋流含义不同。

## 等级与结论

用[仿射代数](affine.md)的约定
\[
 [J_j^a,J_k^b]=\sum_c\varepsilon_{abc}J_{j+k}^c+
                       j\delta_{ab}\delta_{j,-k}\mathbf1,
 \qquad
 J_j^a|0\rangle=0\ (j\ge0),\quad
 \langle0|J_j^a=0\ (j\le0).
\]
令
\[
 U_\pm=\sum_a J_0^a J_{\pm1}^a,\qquad
 G_\pm=\tfrac12\sum_a (J_{\pm1}^a)^2,\qquad
 D_\pm=U_\pm+G_\pm,\qquad
 L_\pm=\tfrac12\sum_a(J_0^a+J_{\pm1}^a)^2 .
\]
同一分量的零模和非零模对易。共同旋转的秩一扇区上 $L_\pm=D_\pm-1$。写
\[
 a_\ell=J_{-\ell}^3|0\rangle,\qquad b_\ell=\langle0|J_\ell^3,\quad
 a=a_1,\quad b=b_1,\qquad \ell\ge1 .
\]
以 $E_\ell$ 取右向量中等级 $\ell$ 的齐次部分。等级是负模下标绝对值的和，$E_\ell$ 只按代数分次取项。置
\[
 c_{nm}^{[r]}=bD_+^n E_{r+1}D_-^m a,\qquad
 c_{nm}=\sum_{r\ge0}c_{nm}^{[r]} .
\]
因 $U_\pm$ 各改变一级，$G_\pm$ 各改变两级，非零时
$n\le r\le2n$、$m\le r\le2m$。反序并令 $J_j^a\mapsto-J_{-j}^a$ 的反自同构保持配对以及等级匹配，故 $c_{nm}^{[r]}=c_{mn}^{[r]}$。

记 $V_r(m)=[q^r](2q-q^2)^m$。则
\[
 \boxed{\begin{aligned}
 \sum_{n\ge0}c_{nm}^{[r]}&=V_r(m),&
 \sum_{n,m\ge0}c_{nm}^{[r]}&=r+1,\\
 \sum_{n\ge0}c_{nm}&=1,&
 \sum_{m\ge0}c_{nm}&=1.
 \end{aligned}}
 \tag{1}
\]
每个和都有有限支撑。各等级还有分解
\[
 \boxed{\displaystyle
 c_{nm}^{[r]}=\frac{V_r(n)V_r(m)}{r+1}+\mathcal R_{nm}^{[r]},
 \qquad
 \sum_n\mathcal R_{nm}^{[r]}=\sum_m\mathcal R_{nm}^{[r]}=0 .}
 \tag{2}
\]
第一项恰为在 $E_{r+1}$ 后只取 $a_{r+1}$ 方向，沿 $\ker b_{r+1}$ 投影的贡献。未假定此双线性配对正定。

## 一条电流模的生成函数

给形式参数 $z$，定义
\[
 R^a(z)=\sum_{j\ge1} z^{j-1}J_j^a,\qquad
 \chi^a(z)=\langle0|R^a(z),\qquad \chi(z)=\chi^3(z).
\]
对任意固定有限等级右向量，所有式子只需有限多个模。以下展示两个方向的计算。

第一，设 $Y_b=J_0^b+J_{-1}^b$。按交换子，
\[
 [R^a(z),Y_b]=\delta_{ab}\mathbf1+
       \sum_c\varepsilon_{abc}\big((1+z)R^c(z)+J_0^c\big).
\]
因而
$\chi^a(z)Y_b=\delta_{ab}\langle0|+
(1+z)\sum_c\varepsilon_{abc}\chi^c(z)$。
再作用一次同一 $Y_b$ 后对 $b$ 求和并除二，得
\[
 \chi^a(z)L_-=-(1+z)^2\chi^a(z).
\]
故 $\chi(z)a=1$，且
\[
 \boxed{\displaystyle \chi(z)D_-^m a=(-2z-z^2)^m .}
 \tag{3}
\]

第二，$[R^a(z),J_1^b]=
 \sum_c\varepsilon_{abc}(R^c(z)-J_1^c)/z$，分子能被 $z$ 整除。移去最左边湮灭左真空的模得到
\[
 \begin{aligned}
 \chi^a(z)U_+
   &=\sum_{b,c}\varepsilon_{abc}\langle0|R^c(z)J_1^b,\\
 \chi^a(z)G_+
   &=\frac1{2z}\sum_{b,c}\varepsilon_{abc}
                       \langle0|\{R^c(z),J_1^b\}\\
   &=\frac{\chi^a(z)U_+}{z}
       +\frac{\chi^a(z)-\langle0|J_1^a}{z^2}.
 \end{aligned}
\]
这里 $\{A,B\}=AB+BA$。第二行省去 $\{J_1^c,J_1^b\}$，因为它与反对称张量收缩为零。第三行将 $J_1^b$ 移到右侧，使用
$\sum_{b,c}\varepsilon_{abc}\varepsilon_{bcd}=2\delta_{ad}$。乘回 $z^2$ 可避免任何负幂。取 $z=-q$，则
\[
 \boxed{\displaystyle
 \chi(-q)=b(I-qU_+-q^2G_+)^{-1}
      =\sum_{n\ge0}b(qU_++q^2G_+)^n .}
 \tag{4}
\]
逆仅表示对每个有限等级向量的有限和。由 (3)–(4)，
\[
 \sum_{n\ge0}\sum_{r\ge0} q^r c_{nm}^{[r]}
 =\chi(-q)D_-^m a=(2q-q^2)^m.
\]
取系数以及令 $q=1$ 得 (1) 的逐等级和逐列公式。再用形式恒等式
$\sum_{m\ge0}(2q-q^2)^m=(1-q)^{-2}$
得每个等级的总和，逐行公式来自对称性。

式 (4) 在等级 $r+1$ 上还给出
$\sum_n bD_+^n E_{r+1}=(-1)^r b_{r+1}$。反自同构给出相应右式，或者直接用 (3) 和反自同构得到
\[
 b_{r+1}D_-^m a=(-1)^r V_r(m),\qquad
 bD_+^n a_{r+1}=(-1)^r V_r(n).
\]
由 $b_{r+1}a_{r+1}=r+1$，在此等级插入幂等元
$a_{r+1} b_{r+1}/(r+1)$ 就得到 (2) 的第一项。其余项按 (1) 的有限和相减即有零行列和。

## 单流部分的同参数求和

[双 Laplace 公式](dual-rectangle.md)的归一为
\[
 Q(\lambda,\mu)=\lambda\mu\int_0^\infty\!\int_0^\infty
               e^{-\lambda s-\mu t}K(s,t)\,ds\,dt .
\]
由于 $\lambda\int_0^\infty e^{-\lambda s} I_n(s)\,ds=(1+\lambda)^{-n-1}$，按[小矩形截断](truncation.md)，其同参数大 $\lambda$ 展开形式上是
\[
 Q(\lambda,\lambda)\ \sim\ x^2\sum_{m,n\ge0}c_{nm}x^{m+n},
 \qquad x=(1+\lambda)^{-1}.
 \tag{5}
\]
这一步仅按每个固定总次数解释。确实截至该阶后，小矩形的渐近余项在 Laplace 变换下仍给相应的更高次幂。远离原点的部分由 $|K(s,t)|\le\sqrt{st}$ 和有限个 $I_n$ 的有界性给指数小量。

对 (2) 的单流部分可分别求出每个等级的贡献。记
\[
 f_r(x)=\sum_m V_r(m)x^m,\qquad
 \sum_{r\ge0} f_r(x) q^r=\frac1{1-2xq+xq^2}.
\]
对 $0<x<1$，令 $\cos\theta=\sqrt x$，$0<\theta<\pi/2$。解此二阶递推即得
\[
 f_r(x)=x^{r/2}\frac{\sin((r+1)\theta)}{\sin\theta}.
\]
于是单流贡献按等级的和对每个实 $\lambda>0$ 绝对收敛，并等于
\[
 \boxed{\begin{aligned}
 Q_{\rm one}(\lambda,\lambda)
 &=x^2\sum_{r\ge0}\frac{f_r(x)^2}{r+1}\\
 &=\frac{x}{2(1-x)}
       \log\frac{|1-xe^{2i\theta}|}{1-x}\\
 &=\frac1{4\lambda}\log(1+4/\lambda).
 \end{aligned}}
 \tag{6}
\]
中间一步将正弦平方写成余弦差，末步用 $|1-xe^{2i\theta}|^2=(1-x)(1+3x)$。在 $x$ 充分小时也可以按 $m,n$ 绝对求和。事实上 $|V_r(m)|$ 的生成多项式是 $(2q+q^2)^m$，$x<1/3$ 时其在略大于一的 $q$ 处按 $m$ 求和仍然收敛。对较大的 $x$ 只用上述先按等级的具体定义。

[双 Laplace 公式](dual-rectangle.md)式 (5) 却给出
$0\le Q(\lambda,\lambda)\le 1/(2\lambda)$。当 $0<\lambda<4/(e^2-1)$ 时，(6) 超过这个上界。这排除了只取上述单流部分的求和方案。尽管每个等级的余项行列和都为零，它们的加权贡献不能因此省去。本文没有断言全部等级在小 $\lambda$ 下可交换求和，亦没有从单流部分的发散率外推真实长矩形的幂次。

## Möbius 下降与共形权

还可以把 (6) 推广到每个固定共形权的所有后裔。以下“共形权 $h$”指最低等级为 $h$ 的整体 Möbius 三维李代数模，和物理哈密顿量的谱没有直接等同关系。记 $d_j$，$j=0,\pm1$，为在真空上取零、对电流满足
\[
 [d_j,J_\ell^a]=-\ell J_{j+\ell}^a
\]
的微分。此规则与[矩形系数](affine.md)式 (3) 的仿射交换子相容。确实对交换子两端取微分，新中心项正比于
$\ell(j+\ell+k)\delta_{j+\ell+k,0}$，为零。对非负模右真空条件也相容，因为 $j\ge-1$。有 $[d_1,d_{-1}]=2d_0$，$d_0$ 是等级。记反自同构为 $\vartheta$，对右向量 $P|0\rangle,Q|0\rangle$ 用实对称配对
\[
 (P|0\rangle,Q|0\rangle)_{\rm alg}
   =-\langle0|\vartheta(P)Q|0\rangle .
\]
取复数时对第一槽作共轭。配对允许退化。$d_1,d_{-1}$ 互为此配对的形式伴随。这可用 $\vartheta(d_1)=d_{-1}$ 检验，交换子相容且零模及两端真空均按上述规则处理。特别地 $(a_\ell,a_\ell)_{\rm alg}=\ell$。

在秩一的等级 $h\ge1$ 取 $\mathcal P_h=\ker d_1$，称其向量为准初级向量。每个等级分解为各 $d_{-1}^j\mathcal P_h$，其中 $j+h$ 等于该等级。事实上
\[
 d_1 d_{-1}^j v=j(2h+j-1)d_{-1}^{j-1}v,\qquad v\in\mathcal P_h .
\]
从等级一归纳，$d_1$ 把上一等级的 $d_{-1}$ 像双射到上一等级，故在本级补上核即得直和。由伴随性这还是正交直和，未要求配对正定。记 $P_h$ 为等级 $h$ 内沿 $d_{-1}$ 像投到 $\mathcal P_h$ 的代数投影。定义
\[
 X_r(x)=\sum_m x^m E_{r+1}D_-^m a,\qquad
 \Psi_h(x)=P_h X_{h-1}(x)=\sum_{m=\lceil(h-1)/2\rceil}^{h-1} v_{h,m} x^m .
\]
令 $\mathcal D_x=2x(1-x)\partial_x-2x$，则
\[
 \boxed{\displaystyle
 d_1 X_r(x)=(\mathcal D_x-r+1)X_{r-1}(x),\qquad r\ge1 .}
 \tag{7}
\]
为证此式，置 $R=(I-x(zU_-+z^2G_-))^{-1}$，则
$R a=\sum_{r\ge0} z^r X_r$。在秩一上
$[d_1,U_-]=-2$、$[d_1,G_-]=U_-$，且 $d_1 a=0$。因此
\[
 d_1 R a=R x(-2z+z^2 U_-)R a
         =z(\mathcal D_x-z\partial_z)R a.
\]
最后一步用 $R^2=R+x\partial_x R$ 和
$xz R U_- R=(2x\partial_x-z\partial_z)R$。逐系数即得 (7)。

## 固定共形权的后裔求和

给定 $\lambda>0$，$x=(1+\lambda)^{-1}$。把形式和
$x^2\sum_{r\ge0}(X_r(x),X_r(x))_{\rm alg}$
中属于同一 $\mathcal P_h$ 及其全部 $d_{-1}$ 后裔的部分取出，记为 $Q_h(\lambda)$。这只分解各个有限等级，不预设全和收敛。以 $(T)_j=T(T+1)\cdots(T+j-1)$ 表示升阶乘，空乘积为一。由 (7) 逐次下降、再在等级 $h$ 上投影，在 $X_{h+j-1}$ 中相应后裔为
\[
 \frac{d_{-1}^j}{j!(2h)_j}
    \left(\prod_{l=0}^{j-1}(\mathcal D_x-h+1-l)\right)\Psi_h(x).
\]
其配对时 $d_{-1}^j$ 在两侧贡献的总因子是 $j!(2h)_j$。又
$x\mathcal D_x F=-(2\lambda\partial_\lambda+2)(xF)$。因此，若
\[
 B_{h,\lambda}(z)
   =\sum_m v_{h,m}
       \frac{(1-z)^{2m-h+1}}{((1-z)^2+\lambda)^{m+1}},
\]
则
\[
 B_{h,\lambda}(z)
 =\sum_{j\ge0}\frac{z^j}{j!}
    (2\lambda\partial_\lambda+h+1)_j\,[x\Psi_h(x)] .
\]
这是把 $x\Psi_h(x)$ 中 $\lambda$ 换成 $\lambda/(1-z)^2$，再乘 $(1-z)^{-h-1}$ 的 Taylor 展开。各项分子次数非负，极点 $1\pm i\sqrt\lambda$ 均在单位圆外。故每个固定 $h$ 的后裔和绝对收敛，有
\[
 \boxed{\displaystyle
 Q_h(\lambda)=\frac{2h-1}{\pi}\int_{|z|<1}
        (1-|z|^2)^{2h-2}\,
        (B_{h,\lambda}(z),B_{h,\lambda}(z))_{\rm alg}\,d^2 z .}
 \tag{8}
\]
这是因为幂 $z^j$ 的相应标量平方积分是 $j!/(2h)_j$，不同次数正交。所有向量只在一个固定有限维空间中配对。$h=1$ 时 $d_{-1}^j a=j!a_{j+1}$，故 (8) 正好给 (6)。

令 $v_h=v_{h,h-1}=P_h U_-^{h-1}a$。对每个固定 $h$，有
\[
 \boxed{\begin{aligned}
 Q_h(\lambda)&=\lambda^{-1}
       \left[C_h\log(1/\lambda)+O_h(1)\right],\qquad\lambda\downarrow0,\\
 C_h&=\frac{2h-1}{4^h}\binom{2h-2}{h-1}(v_h,v_h)_{\rm alg}.
 \end{aligned}}
 \tag{9}
\]
作代换 $1-z=\sqrt\lambda\,w$。去掉 $\lambda^{-1}$ 后，积分区域是 $2\operatorname{Re} w>\sqrt\lambda\,|w|^2$，权为
$(2\operatorname{Re} w-\sqrt\lambda|w|^2)^{2h-2}$，向量为
\[
 b_h(w)=\sum_m v_{h,m}\frac{w^{2m-h+1}}{(w^2+1)^{m+1}} .
\]
它在无穷远为 $O_h(|w|^{-h-1})$，故只需考察 $w=\pm i$。在 $w=i+\rho e^{i\theta}$ 处，配对首项是 $(v_h,v_h)_{\rm alg}/(2\rho)^{2h}$，误差 $O_h(\rho^{1-2h})$。在固定小邻域中，积分区域要求 $\rho\ge c\sqrt\lambda$。对 $C\sqrt\lambda<\rho<c_0$，加权角积分等于
\[
 (2\rho)^{2h-2}\left[
    \int_{-\pi/2}^{\pi/2}\cos^{2h-2}\theta\,d\theta
       +O_h(\sqrt\lambda/\rho)\right].
\]
这是由边界的角位移及有界幂的差直接得到。$h=1$ 时只用角位移。$\rho$ 介于 $c\sqrt\lambda$ 与 $C\sqrt\lambda$ 的部分有界。因而两极点各贡献半个 $\log(1/\lambda)$ 的径向因子，其余误差均有界。代入
$\int_{-\pi/2}^{\pi/2}\cos^{2h-2}\theta\,d\theta=
\pi\binom{2h-2}{h-1}/4^{h-1}$ 即得 (9)。

## 由最低次数求对数系数

定义多项式线性泛函 $\ell(u^n)=c_{nn}^{[n]}/4^n$，不假定它来自正测度。令 $\mathrm P_j$ 表示 Legendre 多项式，则
\[
 \boxed{\displaystyle
 C_{j+1}=\frac{2j+1}{4}\,\ell\big(\mathrm P_j(2u-1)\big).}
 \tag{10}
\]
事实上 $c_{nn}^{[n]}=(U_-^n a,U_-^n a)_{\rm alg}$，而
$d_1 U_-^n a=-2nU_-^{n-1}a$。按准初级分解计算配对并代入 (9)，得
\[
 \frac{c_{nn}^{[n]}}{4^{n+1}}
 =\sum_{j=0}^n
    C_{j+1}\frac{(n!)^2}{(n-j)!(n+j+1)!}.
\]
右侧系数恰为 $\int_0^1 u^n\mathrm P_j(2u-1)\,du$，由 Rodrigues 公式分部积分给出。用正交性即得 (10)。

例如 $c_{00}^{[0]}=1,\ c_{11}^{[1]}=2,\ c_{22}^{[2]}=2$。核验最后两式，记 $A_i=J_{-1}^i$、$B_i=J_1^i$，$a^j=A_j|0\rangle$。因
$\sum_k[B_i,A_k]J_0^k=0$，有
\[
 B_i U_-^n a^j
   =\sum_{k_1,\ldots,k_n} A_{k_1}\cdots A_{k_n}
                   B_i J_0^{k_n}\cdots J_0^{k_1}a^j.
\]
这由 $B_i U_-=\sum_k A_k B_i J_0^k$ 和 $[J_0^k,U_-]=0$ 归纳，右端的零模次序与负模相反。令 $S_k e_j=e_k\times e_j$，则右端是
$(-1)^n[(\sum_k A_k S_k)^n]_{ji}|0\rangle$，用到 $S_k$ 反对称。对 $n=1$ 得 $U_+U_-a^j=2a^j$，对 $n=2$ 用
$S_l S_k e_j=e_k\delta_{lj}-e_j\delta_{lk}$ 得
$B_i U_-^2 a^j=(A_i A_j-\delta_{ij}\sum_k A_k^2)|0\rangle$。
故 $U_+U_-^2 a^j=U_-a^j$，再降一次就得所称系数。代入 (10)，
\[
 C_1=\tfrac14,\qquad C_2=0,\qquad C_3=-\tfrac{25}{16}.
\]
前三个共形权的和在小正 $\lambda$ 下违反 $Q(\lambda,\lambda)\ge0$。这排除了另一个有限截断。固定共形权下的后裔求和不保证跨共形权的级数有界或等于真实矩形。

## 排除任意有限共形权的和

即使若干权的对数首项相互抵消，仍能严格排除用固定有限个权得到真实的同参数变换。具体地，若 $\mathcal I$ 为任意有限正整数集合，$\eta_h$ 为固定复系数，则
\[
 \boxed{\displaystyle
 Q(\lambda,\lambda)-\sum_{h\in\mathcal I}\eta_h Q_h(\lambda)
 \ne o(\lambda^{-1/3})\qquad(\lambda\downarrow0).}
 \tag{11}
\]
这项排除也允许在每个所取的权中保留全部后裔。

先证明固定 $h$ 的 $Q_h(\lambda)$ 只能有半整数次幂与对数。令 $a=\sqrt\lambda>0$。$B_{h,\lambda}(z)$ 是真分式，极点只可能是 $z_\pm=1\pm ia$，极点阶数至多 $h$。因此它的 $j$ 次 Taylor 系数为
\[
 \sum_{\sigma=\pm} z_\sigma^{-j} P_\sigma(j,a),
\]
其中 $P_\sigma$ 对 $j$ 为次数至多 $h-1$ 的向量多项式，系数为 $a$ 的有理函数。只需对每一项 $(1-z/z_\sigma)^{-l}$ 使用二项展开。对 (8) 按 Taylor 次数求和，每个 $j$ 的配对另有因子
\[
 \frac{j!}{(2h)_j}=\frac{(2h-1)!}{(j+1)\cdots(j+2h-1)} .
\]
两个多项式相乘，次数至多 $2h-2$。将此关于 $j$ 的真分式作部分分式分解，故只需计算
\[
 \sum_{j\ge0}\frac{q^j}{j+l}
 =q^{-l}\left[-\log(1-q)-\sum_{v=1}^{l-1}\frac{q^v}{v}\right],
 \quad 1\le l\le2h-1,\qquad
 q=(\overline{z_\sigma}z_\tau)^{-1}.
\]
这里 $|q|=(1+a^2)^{-1}<1$。当 $a$ 趋零，各个 $1-q$ 在零点为一阶或二阶零。沿正实 $a$ 将它分解成 $a$ 的幂乘以在零点非零的解析函数，即知
\[
 Q_h(a^2)=R_h(a)+S_h(a)\log a ,
\]
其中 $R_h,S_h$ 在零点亚纯，允许有限阶极点。固定有限和仍具同一形式。

再看真实变换。以 $\mu_u$ 为[双 Laplace 公式](dual-rectangle.md)式 (5) 的辅助谱概率，令 $I_0=\int_0^\infty(1-\cos x)x^{-7/3}dx$，由[算子束](wold.md)式 (32) 有
$\mu_u([-w,w])\sim 3D_* w^{2/3}/(4 I_0)$。此处用的是两原子方向 $b(0)=1,b(1)=-1$，满足 $-2\int yb(y)\,df(y)=1$。于是
\[
 \begin{aligned}
 \int\frac{\lambda}{\lambda^2+\omega^2}\,d\mu_u(\omega)
 &=\frac1\lambda\int_0^\infty
       \frac{2v}{(1+v^2)^2}\mu_u([-\lambda v,\lambda v])\,dv\\
 &\sim \frac{D_*}{2 I_0}\lambda^{-1/3}
             \int_0^\infty\frac{v^{-1/3}}{1+v^2}\,dv
  =\frac{\pi D_*}{2\sqrt3 I_0}\lambda^{-1/3}.
 \end{aligned}
\]
第一式由非负核积分得到。取极限时全局可用 $\mu_u([-w,w])\le C w^{2/3}$，随后对 $v^{2/3}$ 分部积分。末项为 Euler 积分。因此
\[
 \boxed{\displaystyle
 Q(\lambda,\lambda)=\frac1{2\lambda}
 -\frac{\pi D_*}{4\sqrt3 I_0}\lambda^{-1/3}
 +o(\lambda^{-1/3}).}
 \tag{12}
\]
还可用非负积分的换序独立核对系数，
\[
 I_0=\frac1{\Gamma(7/3)}\int_0^\infty
         r^{4/3}\left(\frac1r-\frac{r}{1+r^2}\right)dr
     =\frac{\pi}{\sqrt3\,\Gamma(7/3)}.
\]
因此 (12) 的修正系数为 $-D_*\Gamma(7/3)/4$。由[方差与谱常数](variance.md)式 (2)，$D_*>0$。从固定有限和中减去 $1/(2a^2)$ 后，若还有负整数次幂的项，乘 $a^{2/3}$ 后无法趋于有限非零常数。若没有负整数次幂，乘 $a^{2/3}$ 后趋于零。两种情形都不可能符合 (12)，故 (11) 成立。

因此若沿 (8) 的展开处理低频极限，还须控制无穷多个共形权。本文尚未建立能交换该极限的求和公式。
