# 全方向抛物线荷有限谱的角零波落在真菱形图内

Lacia，t16x。固定题定三维最近邻、单位耦合、精确临界、零场无限体积自由态的一枚实际磁切线。采用 t16y [共同谱带 (1)–(5)][band]、[全重数横变换 (1)–(6)][trans]及[横动量奇部 (1)–(4)][odd]，02 [全角 Hankel (1)–(3)][hankel] 和[逐切线的剖面][profile]，06 [短长度稿 (2)][short]、[对向截锥的实交 (1)–(3)][intersection] 及上述各稿的候选前提。奇部输入的精确要求在下节写出。[任意总角](whole.md)给一般式。这里用两侧截锥分别允许的两个单侧原函数，**不要求正频波直接是自伴实向量**。与 t16y 同时想到，横变换及其求和由该端处理。

## 结论

用 $u=t-x,\ v=t+x$，相位 $au+bv-ky$，$E=a+b$，$4ab=M^2+k^2$，正质量上的外部测度为 $db\,dk/b=d^2\mathbf p/E$。以 $S$ 为内部静止自旋，$m$ 为绕时间轴的总角频。令 $\mathcal B_\lambda$ 为所有方向二次光荷的谱均在 $[0,\lambda]$ 的闭子空间，基准荷为 $b(Y^2+\Lambda^2)$，$Y=i\partial_k$，$\Lambda$ 为内部长度。取
$$
        z\in\mathcal B_\lambda,\qquad m=0,\qquad z\perp\Omega ,
                      \qquad 0<\lambda<\infty .
$$
用 07 [无质量零扇区][positive]，$z$ 在正质量部分。取 02 的无旋转标架，普通极角 $\varphi$，在 $S=j$ 行写
$$
       z_j(p)=e^{ij\varphi} f_j(E),\qquad
       n=|j|,\qquad F_j(E)=\frac{(-1)^j f_j(E)}{(E^2-M^2)^{n/2}} .
$$
$F_j$ 用 [02 (3) 前的整延拓][hankel]。令 $\mathfrak j$ 为楔反酉的内部实结构，在基准光轴标架中
$J_W z(b,k)=\mathfrak j z(b,-k)$。它保持每一有号行，因为反酉实现空间转动参数的反号。定义 $z^\natural$ 仍取 $m=0$，把 $F_j(E)$ 换成
$$
                  F_j^\natural(E)=(-1)^j\mathfrak j F_j(-E) .
$$
一般不声称 $z^\natural$ 是普通向量。

令 $V_R$ 为半径 $R$ 零时圆盘代数的自伴有界元作用在真空上的实闭包，$S_R$ 为该代数的闭 Tomita 算子。取复光滑测试 $f$ 支在 $|t|+|(x,y)|<R$，且在正负能锥上有
$|\widehat f(p)|\le C\exp(-c|p|^\alpha)$，$1/2<\alpha<1$。也可取仅时间的同类测试乘空间原点的点质量，或对这些测试作任意固定阶导数。则
$$
 \boxed{\quad
     \widehat f(P) z\in\operatorname{Dom} S_R,
     \qquad
     S_R\widehat f(P)z=\widehat{\bar f}(P)z^\natural .
       \quad}                                                       \tag{1}
$$
式中 $\widehat f(p)=\int e^{ip\cdot x}f(x)\,dx$。对 $R=\lambda$，$f_R$ 用一枚固定测试按长度 $R$ 放缩并保留总质量，则
$$
   \|\widehat f_R(P)z\|+\|\widehat{\bar f_R}(P)z^\natural\|
                           \le C_f\|z\| .                           \tag{2}
$$
测试再作一次时空微分，右侧只多 $C/R$。时间单窗亦然。常数统一于实际切线。这两式没有先把 $z$ 按有限静止自旋截断。

## 横变换的输入

在光轴标架上，02 与 t16y 的公式给出
$$
   z_j(p)=P_j(E,b,k)^n F_j(E),\quad
   P_j=E-\zeta M^2-i\operatorname{sgn}(j)\zeta M k,\quad
                         \zeta=1/(2b).
$$
按 $k$ 偶奇分解，在两部分各以 $k^2=4b(E-b)-M^2$ 代回，得到
$$
             z(p)=\sum_{l,q\ge0,\ d=0,1}
                              E^q k^d \zeta^l w_{l,q,d}.            \tag{3}
$$
奇部有 $l\ge1$。此处先在每行乘法前作多项式展开，再在 $E=0$ 对整函数取系数，$w$ 包含全部行。所用输入为

* 每个 $w=w_{l,q,d}$ 经偶质量窗 $\chi(M)$ 后是普通向量。若 $\chi$ 的光滑 Fourier 原像支在 $[-h,h]$，有 $\exp(-c M^\alpha)$ 型上盖，则 $\chi(M)w$ 支在 $\Lambda\le h$。偶部见 [横变换 (2)][trans]，奇部用[奇部 (1)][odd]。
* 在任一上述时空测试后，(3) 逐项绝对收敛于 Hilbert 空间。正频项和按
$w_{l,q,d}\mapsto (-1)^{q+d+l}\mathfrak j w_{l,q,d}$
替换的伴随项都如此。单项绝对上盖在加上模至多一的标量质量或外动量乘子后仍可用。

说明第二条的估计。换长度单位可先取 $\lambda=1$。每行 $F_j(E)$ 在 $|E'|\le 2E$ 的模由 [横变换 (3)][trans] 上盖为
$$
             C\, e^{C\sqrt E}\|f_j\|_{L^2_E(M,\infty)}/(2n)!
$$
于 $M\le E$，测度和重数先固定，$\|f_j\|$ 指该重数方向的径向二次范数或向量值范数。Taylor 绝对和至多多付二。代回 $k^2$ 后，用 $\zeta M^2,\ \zeta M|k|\le C E$ 和
$\zeta^2 M^2(4b(E+b)+M^2)\le C E^2$，故多项式的绝对和至多 $(C E)^n$。逐 $q$ 可以保留 $2^{-q'}$，$q'$ 是 $F_j$ 的 Taylor 次数。使 $\sum_n (C E)^n/(2n)!\le e^{C'\sqrt E}$，即得结论。严格按范数求和时先在 $E$ 的单位带计算，行上用 $\|f_j\|$ 的平方和及数列的一次和，单位带体积用 $dE\,d\varphi$。随后再求单位带之和，因 $\alpha>1/2$ 收敛。加 $E^k$ 对任意固定 $k$ 不影响。对一般 $\lambda$，以 $E'=\lambda E$ 及共同单位变换回到一，谱上端变为一，证明 (2) 的数值估计。此估计不要求 $z^\natural$ 属于 $\mathcal B_\lambda$。

多项式在同时变 $(E,b,k)\mapsto(-E,-b,-k)$ 再取内部共轭后，$P_j$ 变为 $-P_j$。$M^2$ 的代入关系在此变换下不动。故上述逐项实结构确给 $z^\natural$，尤其这份伴随波也有空间转动不变性。

## 单侧原函数与共轭图

只须取实 $f$，把 $z$ 与 $z^\natural$ 的系数按下式分成两份
$$
                w^+=(w+(-1)^a\mathfrak j w)/2,\qquad
                w^-=(w-(-1)^a\mathfrak j w)/(2i),\qquad
                                  a=q+d+l .
$$
两份均满足 $\mathfrak j w^\pm=(-1)^a w^\pm$ 且有相同长度条件。取其中任一份，故可直接设 $\mathfrak j w=(-1)^a w$。记 $W=\{u<0<v\}$，用光面上的剖面
$$
             g_h(Y)=-4h+Y^2/(4h),\qquad h>0 .
$$
在 $\Lambda\le h$ 取普通内部向量 $w_h=\chi_0(hM)w$，其中 $\chi_0$ 是固定实偶 Gevrey 概率窗的 Fourier 变换，原像支在 $[-1,1]$，衰减指数大于 $1/2$。令 $\epsilon>0$，在 $b^{-l}$ 那一项先换成
$$
                    R_{l,\epsilon}(b)=\frac{b}{(b+i\epsilon)^{l+1}} .
$$
它是上半面全纯函数，且
$R_{l,\epsilon}(-b)=(-1)^l\overline{R_{l,\epsilon}(b)}$。
取实光滑概率窗 $j_h(v),i_h(Y)$，各支在 $(-h,h)$，先不乘 $E^q k^d$。则
$$
       Z=\widehat j_h(b)\widehat i_h(k)R_{l,\epsilon}(b)
                                  i^{-q-d} w_h
                                  \ \in K(W_{g_h}).                \tag{4}
$$
这里 $K$ 表该开域的 Tomita 实空间。先按 $db/b$ 积分，小端由 $R_{l,\epsilon}=O_\epsilon(b)$、大端由纵窗给可积性。在 $Y$ 表示，反移剖面乘
$\exp(ib(4h-(Y^2+\Lambda^2)/(4h)))$。位移减去 $h$ 仍有严格正余量。按 [06 (2)][short] 的 $b$ 半圈验证，$b\mapsto e^{i\theta} b$，$0\le\theta\le\pi$，在该余量下具有共同二次上盖。大端可直接在纵窗分部任意次，小端仍为一阶零。到 $\theta=\pi$ 时，$\mathfrak j(i^{-q-d}w_h)=(-1)^l i^{-q-d} w_h$，恰得标准楔的共轭值。支撑位移只在强交换的 $Y,\Lambda$ 坐标上逐点使用，故标准楔模公式给 (4)。复常数 $i^{-q-d}$ 亦可换成 $i^{q+d}$。

令 $p$ 为 $f$ 支撑中一点。取 $R_0<R'<R$，使测试支撑落在 $Q_{R_0}$。固定两截锥外区
$$
        O_+=\{t-x>R',\ |\mathbf x|>|t+R'|\},\qquad
        O_-=\{t+x<-R',\ |\mathbf x|>|t-R'|\}.
$$
对 $4h<R'-R_0$，有 $O_+\subset(p+W_{g_h})'$。确实 $W_{g_h}$ 在 $u<0$ 侧，按[剖面对偶][profile]其对区要求相对 $p$ 的 $u>0$，且不入顶点 $p-4he_0$ 的闭未来锥。此顶点在 $-R'e_0$ 的严格未来。对 $Z$ 以实的 $f$ 的时间 $q$ 阶和横向 $d$ 阶导数作平移卷积，所得向量属于 $K(O_+)'$。这里撇号表示辛补。微分给出 $E^q k^d$ 及一个与 $i^{-q-d}$ 合乘后为实的相位，符号按需用实负号补齐。若只取时间窗或有空间点导数，先取实光滑空间小窗再撤去。多一个固定实导数只需把它也放到 $f$ 上。

先令两枚光面窗收缩至零，或直接与 $h\downarrow0$ 一起做，最后撤 $\epsilon$。确实在 $b>0$ 上
$$
           |R_{l,\epsilon}(b)|\le b^{-l},\qquad
                     R_{l,\epsilon}(b)\longrightarrow b^{-l} .
$$
所以每份极限有 (3) 的逐项范数支配。特别在撤 $\epsilon$ 时没有单独对 $db/b$ 积 $b^{-2l}$，必须同时保留该行的 $M$ 因子和实壳条件。这在 $l=0$ 时也适用。故
$$
               \widehat f(P) E^q k^d \zeta^l w\ \in K(O_+)' .         \tag{5}
$$
反侧将 $i\epsilon$ 改为 $-i\epsilon$ 并使用反向剖面 $-g_h$ 和对楔，得到反向的开零区 $\{t-x<-R',\ |\mathbf x|>|t-R'|\}$。两次撤去正则化后是同一普通向量。

## 从同一轴移到反轴

对 (3) 的全部项按实结构求和。在上述两个开零区各有
$$
             \widehat f(P)(z+z^\natural)/2,\qquad
             \widehat f(P)(z-z^\natural)/(2i)
$$
与其代数实空间辛正交。对第二份开区做空间半周转动，**只在此处换轴**。$z$ 和 $z^\natural$ 的总角均为零，测试先取半周转动后的实窗，转回来仍是原窗。故两枚向量也属于 $K(O_-)'$。06 [双截锥实交 (3)][intersection] 与[菱形实空间][wedge]给它们同时落在稍大盘的 $V_R$。Tomita 图为 $x+i y\mapsto x-i y$，$x,y\in V_R$，故得到 (1)。只用向量图，没有从此断言存在有界局域算子或全域点场。

[band]: ../../20261211-scale-rigidity/traceprobe/band.md
[trans]: ../../20261211-scale-rigidity/sphere/transverse.md
[odd]: ../../20261211-scale-rigidity/sphere/odd.md
[hankel]: ../../20261211-ising-c4-02-entropy/front/hankel.md
[profile]: ../../20261211-ising-c4-02-entropy/review/orbit.md
[short]: ../../20261211-c4-06-exterior-response/disk/short.md
[intersection]: ../../20261211-c4-06-exterior-response/disk/intersection.md
[positive]: ../../20261211-ising-c4-07-radial-comparison/massless/energy.md
[wedge]: ../modular/wedge.md
