# 两周期比趋零时的紧核心估计

2026-12-12 UTC，端 `atlas-81`。本节把 [紧核心](compact.md) (1) 推广至任意长短比。所需改动在长周期所产生的模变换级数。其系数有一个可能任意大的因子 $|\tau/\sigma|$。这里先按列剥去场在等分点上的值，再在辅助复参数上用最大模原理，使每份长周期场的代价多出 $|\sigma/\tau|^{1/2}$。一对场正好抵消前述因子。

## 范围与结论

角势加性周期 $\sigma,\tau$ 的辐角在 $2\pi/3$ 的充分小固定邻域，先设 $|\sigma|\le|\tau|$，记
\[
  s=\sqrt{\sigma\tau}=i|s|e^{i\vartheta},\quad
  \xi=\sqrt{\sigma/\tau},\quad
  R=|\xi|^{-2},\quad B=|\tau|,\quad A=|\sigma|=B/R.
\]
选靠近正实轴的 $\xi$，$s=\tau\xi$。$B$ 充分小。$\sum\Delta_i=1+\sigma+\tau$，三个标量加性势实部靠近 $1/3$，虚部为 $O(B)$。保留 [紧核心](compact.md) 的区间 $I$、超平面测度及归一化 $\mathscr C_n[V]$。对在距 $I$ 至多 $A_0B$ 的复域内全纯且 $|V|\le e^H$ 的一体插入，$H\ge0$，以 $\mathcal A$ 表示 (11) 的非零全纯因子。结论为
\[
 \begin{split}
 |\mathcal A^{-1}e^{-(n^2-1)\mathcal F}\mathscr C_n[V]|&\le C e^{nH},\\
 \mathcal A^{-1}e^{-(n^2-1)\mathcal F}\mathscr C_n[1]&=1+O(e^{-c/B})+O(e^{-cn}).
 \end{split}                                                     \tag{1}
\]
$A_0,C,c$ 及长周期的小量阈值均固定，不随 $R$ 变。秩只需对每个固定 $R$ 充分大，下文允许 $n\ge C(1+\log(2+R))$。使用参数圆时按 [紧核心](compact.md) 同样要求覆盖参数圆的全纯性与上界。下文取 $R\ge c_0>0$ 即可，以包括圆上的小幅改变。若 $V$ 的对数上界为负，可先除以其上界常数再应用。

## 模变换级数

直接沿用 [紧核心](compact.md) (2)–(4)，将该文的 $b$ 改记为 $\xi$。在 $\log\xi$ 平面取中心在实轴的小圆，半径介于两个固定正常数之间，包住所需的参数。两实端点的 $\xi^{-2}$ 记为 $T_\pm$，可以取成满足
\[
       \operatorname{dist}(kT_\pm,\mathbb Z)\ge c/k,\quad k\ge1
\]
的数。对大 $R$，可在两个长度 $\gtrsim R$、分别位于 $R$ 两侧的窄比例区间内取整数加一个固定二次无理数。对有界 $R$ 用有限覆盖。端点的倒数满足 $\operatorname{dist}(k/T_\pm,\mathbb Z)\ge c/(Rk)$，看最近整数为零或非零两种情形即可。设 $v=|\Im\log\xi|$，在圆上靠近端点时，$\xi^{\pm2}$ 的实部相对端点的变化为 $O(v^2)$。于是整个圆上有
\[
 \frac{|1-e(k\xi^{-2})|}{\max(1,|e(k\xi^{-2})|)}\ge c/k,\qquad
 \frac{|1-e(k\xi^2)|}{\max(1,|e(k\xi^2)|)}\ge c/(Rk).
\]
第一式按 $kRv$ 是否大于一个足够小的常数分开，第二式按 $kv$ 分开。模长已分离时只用虚部的界，其余用端点实部。取圆时保持 $s,\Delta_1,\Delta_2$ 固定。$\Delta_3$ 随平衡改变，三个实部的余量仍在，$R,A,B$ 均只变固定倍数。

由原模变换公式得到
\[
        |a_{\tau,k}|\le C R e^{-ck/B},\qquad
        |a_{\sigma,k}|\le C e^{-ck/A}.                          \tag{2}
\]
有些变换后的 $A_\omega=e(\omega'/\omega)$ 可能很大，分母估计正含 $\max(1,|A_\omega|^k)$，可先同除。端点如前取连续极限。全纯域的实部宽度 $D$ 要比这些几何衰减常数小，保证有限截面上级数正规收敛。只需在好圆上证 (1)。

## 场与尺度

先不含模变换余项。用 $u=\xi x$，原物理坐标为 $-i\tau u$。引入 Laurent 多项式场
\[
   g(u)=\sum_{j\ne0}g_j e^{2\pi j u},\qquad
   k(z)=\sum_{j\ne0}k_j e^{2\pi j z}.
\]
逐点插入 $\exp(g(\xi x)+k(x/\xi))$，记
\[
 h_1=c_1/B,\quad h_2=c_1/A,\qquad
 X=\sum_{j\ne0}\bigl(|\xi g_j|e^{h_1|j|}+|k_j|e^{h_2|j|}\bigr).
\]
$c_1$ 小于 (2) 的衰减常数的四分之一。下证归一化后的模长至多
\[
                         C e^{nH+C X^2}.                        \tag{3}
\]
可令 $D\ll c_1$，使得在原区间和下面的全部小变形上，$2\pi|\Re u|<h_1/2$，$2\pi|\Re(u/\xi^2)|<h_2/2$。所需误差率固定后再把 $B$ 取小。场的粗对数代价是每个坐标 $C\sqrt R X$。若 $X>n\sqrt R$，直接取模已有 (3)。确实归一化、Gaussian 与行列式的粗代价为 $e^{C n^2R}$，由严格实衰减 $-cn\sum |x_i|^2$ 吸收 $\sum C n\sqrt R |x_i|$ 得到，积分长度无须收费。以下假设
\[
                            X\le n\sqrt R.                       \tag{4}
\]

沿用 [紧核心](compact.md) 的迹 Fourier 变量 $\ell$，$L=e^{i\vartheta}\ell$，$r_j=j-(n+1)/2$。高频 $|\ell|\ge\Lambda n\sqrt R$ 时，在实参数方向平移 $\operatorname{sgn}(\ell)i\eta_0\sqrt R$，端点的原距离为 $\asymp D\sqrt R/B$。每个矩阵元的模长至多
\[
 e^{H+C\sqrt R X+CnR}
 \left(e^{-\pi\eta_0\sqrt R|\ell|}
 + e^{-c nRD^2/B^2}\min(2\eta_0\sqrt R,2/(\pi|\ell|))\right).
\]
其中 $\eta_0$ 为固定正常数。若至少半数取平移段，积分后损失 $c\Lambda n^2R$。若至少半数取端点，$|\ell|^{-j}$ 可积且有 $cn^2RD^2/B^2$ 损失。可取 $\Lambda$ 充分大后取 $B$ 小，使这部分在 (4) 下至多 $e^{nH-cn^2 R}$，包括阶乘和归一化。下面只考虑低频，特别有 $|\xi L|/n\le C_\Lambda$。

如 [紧核心](compact.md) 剥去 Gaussian 相位、行列纯二次与线性因子。把矩阵元记为 $M_{ij}$，无场且 $V=1$ 时目标矩阵为
\[
     F_{ij}=n^{-1/2}e^{-2\pi i r_i r_j/n}.
\]
剥去的相位在行列式层面只留下已知归一化及可积的 $e^{\pi i L^2/4}$。以下允许任一行列指标在扩展区 $|r_i|,|r_j|\le 2n$。去掉快场 $k$ 后，慢场矩阵记为 $M^g$。令
\[
     C_j=-i r_j/n+\xi L/(2n),\qquad D_j=e^{g(C_j)},\qquad G=\xi g.
\]
$D_{j+n}=D_j$。对连续 $n$ 列，
\[
       \left|\log\left|\prod_jD_j\right|\right|
         \le C n\sqrt R X\,e^{-c n/B}.                          \tag{5}
\]
因仅有 $n$ 的倍数留存。这里可先令 $n\ge C(1+\log(2+R))$，使右边至多 $C X$。秩极限先在每个固定参数上进行。

## 慢场的全纯缩放

先证如下矩阵界。$\mathcal M_{ij}=M^g_{ij}/D_j$ 在原方块上满足
\[
 \|\wedge^{n-j}\mathcal M\|\le
 \exp\big((n-j)H+C(1+X^2+j+jX)\big),\quad 0\le j\le n .          \tag{6}
\]
当 $X\le n$，在扩展区任意连续 $n$ 行、$n$ 列的方块上还有
$\|\mathcal M\|\le C e^{H+C X}$。

为证此界，引入独立复参数 $z$，不改变原来的 $G,C_j,\tau,V$。取大固定数 $T$，定义
\[
 \begin{split}
 U_{ij}(z,y)&=C_j-i z^2 r_i/n+ z e^{-\pi i/4} y/\sqrt n,\\
 Q_{ij}(z)&=F_{ij}\int_{-T\sqrt n}^{T\sqrt n} e^{-\pi y^2}
    V(-i\tau U_{ij})\exp\!\left(\frac{G(U_{ij})-G(C_j)}{z}\right)dy .
 \end{split}                                                     \tag{7}
\]
取 $|z|\le Z_0$，$Z_0$ 是大于所需 $|\xi|$ 上界的固定常数。$V$ 只需在半径 $O(B)$ 的固定盒内，先取 $T$ 后取 $A_0$。被积式在 $z=0$ 全纯，这正是剥去列因子的作用。

在实际 $z=\xi$ 上，(7) 和 $\mathcal M$ 还差 Gaussian 尾。这里必须注意尺度。先按 [紧核心](compact.md) 的轮廓移动，在 $x$ 坐标中取长 $2T\sqrt R$ 的陡降直线，中心在 $-i(\xi r_i+\xi^{-1}r_j)/n+L/(2n)$，对应 (7) 截到 $T\sqrt{nR}$。端部误差可取 $e^{H-\Omega nR}$，$\Omega$ 足够大。因为连接段和原尾有 $-c T^2nR+C_\Lambda T nR+C_\Lambda nR$ 的实损失，场与除去列因子至多花费 $C\sqrt R X$，由 (4) 吸收。为使 (7) 的固定截断适用，可将 $T$ 预先放大，使上述物理长段至少覆盖 $|y|\le T\sqrt n$，两处固定大常数可不同。在中间余尾上，
\[
 |(G(U_{ij})-G(C_j))/\xi|\le
        C X\bigl(R^{-1/2}+|y|/\sqrt n\bigr)
\]
仅凭此式在 (4) 下不一定能由 $y^2$ 吸收。以下给出对这一余尾的处理。

分成以下两种情形。

* 当 $X\le n$，取 $T$ 足够大，$|y|\ge T\sqrt n$ 时上式至多 $\pi y^2/2$，故 $\mathcal M-Q(\xi)$ 的算子范数可取 $e^{H-\Omega n}$。
* 当 $n<X\le n\sqrt R$，直接在物理长段上配方，$\mathcal M$ 每个矩阵元至多
  $C n^{-1/2} e^{H+C X+C X^2/n}$。故对任意连续方块，Frobenius 范数至多 $C\sqrt n e^{H+C X+C X^2/n}$。前 $n-j$ 个奇异值的几何均方界以及 $nX\le X^2$ 给出 (6)。这一情形不需要单独的算子范数界，快场部分也将直接用逐元素界。

下面只对 $X\le n$ 证明两项矩阵界。只需估计 (7) 在 $|z|=Z_0$ 上的对应外幂和算子范数，用最大模原理即给盘内结论。这里对矩阵的每对单位向量所给标量函数应用最大模原理，外幂矩阵也是全纯的。参数 $z$ 仅用于 (7)，不要求这条大圆对应可取的物理周期。

在圆上先乘回 $D_j(z)=\exp(G(C_j)/z)$。写
$\exp(G(u)/z)=\sum_m c_m e^{2\pi m u}$，则 $\sum_m |c_m|e^{h_1|m|}\le e^{C X}$。记 $P_{ij}$ 为 (7) 去掉整个场后的矩阵元。对 $|m|<n$，Gaussian 配方使第 $m$ 个模式给出平移行
\[
  c_m\exp\!\left(-\pi i z^2((r_i+m)^2-r_i^2)/n+
                        \pi m\xi L/n\right)P_{i+m,j}.           \tag{8}
\]
事实上 $e^{2\pi mC_j}$ 的 Fourier 部分把 $F_{ij}$ 改为 $F_{i+m,j}$，具体地令 $a_m=z m e^{-\pi i/4}/\sqrt n$，$y'=y-a_m$，则 $U_{ij}(z,y'+a_m)=U_{i+m,j}(z,y')$，新增常数指数 $\pi a_m^2$ 恰给 (8) 中的 $m^2$ 项。截断端点的连接误差为 $O(e^{H+C X-\Omega n})$，选 $T$ 大于圆上所需的固定平移尺度即可。$|m|\ge n$ 的原积分尾按加权系数和估计，代价 $e^{H+C X-(h_1-C_T)n}$。一步扩展所需的无场指标可取到 $3n$。$P$ 在任意连续 $n$ 行列上具有
\[
 \|P\|\le C e^H,\qquad
 \|\wedge^{n-j}P\|\le e^{(n-j)H+j/2}.
\]
理由是 [紧核心](compact.md) (5) 后的光滑双 Fourier 展开和 Frobenius 范数。此处无场振幅即 $V$ 的截断 Gaussian 平均，$V$ 在更大固定盒内全纯，所需导数常数一致。

按 [紧核心](compact.md) 同样的行移位分解，对原 $n$ 行将 (8) 的二次相位指标和平移行一起按 $n$ 周期读，线性指数仍用实际 $m$。所得算子 $S$ 是循环移位的指数经对角共轭，$\|S^{\pm1}\|\le e^{C X}$。行列式模长的对数绝对值至多 $C n X e^{-cn}$。这些性质来自跨端点时两居中平方的差仍然是 $O(n|m|)$，以及只有 $n$ 倍频在周期移位中有迹。实际与循环移位差在 $|m|\le l$ 时只占两端至多 $2l$ 行，大于 $l$ 的尾则有 $C e^{H+C X-cl}$ 的算子界，使用连续移位块的范数。先剥去 $S$ 得
\[
 Q(z)=S(P+C_1+R_1)\operatorname{diag}(D_j(z)^{-1}),\qquad
 s_{2l+1}(C_1)\le C e^{H+C X-cl},\quad
 \|R_1\|\le e^{H+C X-\Omega n}.
\]
$R_1$ 可使 $\Omega$ 足够大。因 $\|S^{-1}\|,\|\operatorname{diag}D_j(z)\|\le e^{C X}$，两侧矩阵的 $n-j$ 次外幂成本至多 $e^{C X(j+n e^{-cn})}$。中间矩阵按秩一奇异项展开 $n-j$ 次外幂。选 $l$ 个扰动奇异项时，余下 $P$ 的外幂代价至多 $e^{(n-j-l)H+(j+l)/2}$，在两侧外乘单位向量的算子范数至多一。故扰动的总对数代价由
\[
 C\sum_{l\ge0}\log(1+C e^{C X-cl})
         +n\log(1+C e^{C X-\Omega n})\le C'(1+X^2)
\]
控制。这样证明圆上的 (6)。扩展区任意连续 $n$ 行列的算子范数只需将 (8) 直接按实际移位求和，乘上 $D_j(z)^{-1}$，至多 $C e^{H+C X}$。传回 $z=\xi$ 时，前述 $e^{H-\Omega n}$ 的截断误差也可按外幂展开吸收，因即使改用 $j+l$ 仍仅增加 $C l(1+X)$，此时 $X\le n$。取 $\Omega$ 先于大 $T$ 固定，(8) 的移位代价与 $T$ 无关，所需的无场算子常数可用固定余量的 Cauchy 界。由此得到 (6) 与实际需要的算子界。

## 快场和投影

再写 $\exp(k(z))=\sum_l b_l e^{2\pi l z}$，$\sum_l|b_l|e^{h_2 |l|}\le e^X$。仍在实际参数上。对完整归一化矩阵的第 $j$ 列除以 $D_j$。快场的 $|l|<n$ 项恰为
\[
  b_l\exp\!\left(-\pi i\xi^{-2}((r_j+l)^2-r_j^2)/n
                      +\pi l L/(n\xi)\right)
      \frac{D_{j+l}}{D_j}\,\mathcal M_{i,j+l}.                   \tag{9}
\]
这是原有限轮廓上直接平移列指标的恒等式。比值满足
\[
 \left|D_{j+l}/D_j\right|\le
       \exp(C\sqrt R X |l|/n)\le\exp(C R|l|),
\]
用 $g$ 的一致一阶导数界和 (4)。二次及线性相位比也至多 $e^{C R|l|}$。$|l|\ge n$ 在原有限段上先按加权系数取尾，再剥去 Gaussian、列因子和其它归一化，至多 $e^{H+C\sqrt R X+C_\Lambda nR-h_2 n/2}$。由 (4) 及 $h_2=c_1R/B$ 可取为 $e^{H-\Omega n R}$。

若 $X>n$，对 (9) 用上述逐元素估计，求和后逐元素界仍为 $C n^{-1/2}e^{H+C X+C X^2/n}$，Hadamard 及 (5) 立即给 (3) 所需的行列式界。若 $X\le n$，把 (9) 换为周期列移位。$D_j$ 本来周期，故算子等于通常周期算子再经 $\operatorname{diag}D_j$ 共轭。正逆的范数仍至多 $e^{C X}$，这里直接用正、负场的移位系数和上述比值，不能分别取两个对角阵的范数。行列式的对数模长至多 $C n X e^{-c nR}$。剥去此周期算子后，实际与周期的差由扩展块算子界得到奇异值
\[
       s_{2l+1}\le C e^{H+C X-clR}
\]
以及 $e^{H+C X-\Omega nR}$ 的余项。选 $j$ 个扰动奇异项时，用 (6) 替换中间矩阵的外幂。新增 $CjX$ 可按每个选中项乘 $e^{CX}$ 处理，求和仍只需 $C(1+X^2)$ 的对数代价。乘回 (5)，并积分 $e^{\pi i L^2/4}$ 的实线参数，得到 (3)。

无场 $V=1$ 时对每个矩阵元直接以完整 Gaussian 代替长截断，无场归一化矩阵为 $F+O(e^{-\Omega nR})$，投影后振幅 $1+O(e^{-cn})$。最后对模变换余项乘辅助权 $z_0$，用 [紧核心](compact.md) 最后一节的复 Gaussian 线性化。按 (2) 有
\[
 \sum_{j\ge1}\left(
   |\xi| e^{h_1j}\sqrt{|a_{\tau,j}|}
            +e^{h_2j}\sqrt{|a_{\sigma,j}|}\right)
      \le C e^{-c/B}.                                          \tag{10}
\]
故 $|z_0|\le e^{c'/B}$ 时 $\mathbb E e^{C X^2}$ 一致有界。还要处理每一项中来自平凡表示扣除的 $e^{-z_0 a_{\omega,j}}$。其对数模长之和可达 $O(R e^{-c/B})$，并无 (10) 的 $|\xi|$。这点在下一节单独处理。

## 精确保留平凡表示因子

定义
\[
 D_*=\sum_{\omega,j\ge1} a_{\omega,j},\qquad
 \mathcal A=\exp(-D_*)=
 \frac{\exp[\mathcal F+\pi i(\xi^2+3+\xi^{-2})/12]}
                 {(-is)\,E(1)} .                               \tag{11}
\]
求和仍指两个周期。在好圆上，(11) 第二式直接由 [紧核心](compact.md) 的单个对角手征乘积与一个 Cartan 乘积给出，亦即单粒子 $U(1)$ 的未扣除因子。它把 $\mathcal A$ 延拓为参数盘内无零点的全纯函数，因为三手征的实相位有固定余量，任何能接近模长一的低项也有此余量。具体地，若某个 $p^j q^k x_i$ 或 $p^j q^k pq/x_i$ 的模达到一，其 $jA+kB$ 至多 $O(B)$，角偏移也至多 $O(B)$，故不可能等于一。$\mathcal A$ 可以依赖实际物理参数，独立于秩。

先把 (11) 的因子完全提出，只对含两个幂和乘积的部分引入 $z_0$。这样没有 $e^{-z_0 a}$ 的成本。(10) 与 (3) 给这个新泛函在 $z_0$ 圆盘上的一致界，有限模截断在每个固定秩收敛。用 Cauchy 比较 $z_0=1$ 和 $0$，无插入时误差 $O(e^{-c'/B})$。对原紧积分除以 $\mathcal A$ 后用参数圆的最大模原理，得到精确适用的结论
\[
 \boxed{\begin{split}
 |\mathcal A^{-1} e^{-(n^2-1)\mathcal F}\mathscr C_n[V]|&\le C e^{nH},\\
 \mathcal A^{-1} e^{-(n^2-1)\mathcal F}\mathscr C_n[1]
                          &=1+O(e^{-c/B})+O(e^{-cn}).
 \end{split}}                                                    \tag{12}
\]
实际提取只需 (12)。原 $SU(N)$ 的平凡表示扣除始终存在。对每个固定参数和足够小的闭相位盒，$\mathcal A$ 及其逆有有限上界。在最后的固定维 Gaussian 提取中它是无零振幅。在极大点按 $1/n$ 缩放后可由连续性取其中心值，归一化误差与主项带同一个该值。
