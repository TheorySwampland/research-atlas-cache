# 双软交换确定八边形核解

在 [第一幂的三种支撑和谱输入](corner.md) 下，本节证明 [FFOPE III 的式 (Gf5f6) 所给标量 CDD 因子](https://arxiv.org/pdf/2112.10569v2) **逐圈满足 $[uv]R_3$ 的完整交换对称**，包含任意低对数项与谱中的超越常数。与 [有限反演](thermal.md) 合用，有如下结论。

> 若物理第一幂由这三种配对给出，采用下文明确的 BSV 核、测度、色散、同快度处方，且物理标量终端 $G$ 逐阶为有限热多项式，则 $G$ 的弱耦合级数必等于八边形核方案。此推导不使用任何高圈形状因子自举数据，也不需要证明完整余项属于某个给定函数空间。

这里仅要求物理余项有 [双软展开](soft.md) 与交换对称。候选本身无需事先在整个正三角形上延拓。反演的两次第一幂计算只比较 $[uv]$ 多项式。理论输入仍包括状态完备性与物理 $G$ 的函数类，未从局域场论导出这两项。结论不涉及耦合常数的非微扰部分。

## 约定

取 $q=g^2,a=\log u,b=\log v$，提取 $uv$ 时 $\ell=-a$。剥去由裸能量与裸相位给出的 $uv$ 后，一对同快度胶子的传播因子为

$$
\exp\left(b(E-1)-ia(p-i)\right),
\tag{1}
$$

每个独立标量有一半指数。上方移线时大费米子无 $u$ 一次项。标量两腿和胶子一腿都只需 $r=i/2+x$ 的形式留数，理由见 [角点留数](thermal.md)。下文标量用 $s=i/2+y$ 表示第二腿。设 $\mathcal C_\phi(a,b)$ 和 $\mathcal C_F(a,b)$ 是包括 $q$ 在内的两种 $[uv]\log\mathcal W_3$ 贡献。待证的精确公式是

$$
\begin{aligned}
\mathcal C_\phi(a,b)&=\mathcal C_\phi(b,a),\\
\mathcal C_F(a,b)-\mathcal C_F(b,a)&=2(a-b)\,\Gamma_{\rm cusp}/4 .
\end{aligned}
\tag{2}
$$

由 [归一化换算](soft.md)，$[uv](\log\mathcal W_3-R_3)=(2a-3)\Gamma_{\rm cusp}/4$。因此 (2) 恰给目标交换律。

### 核与正弦号

用 $O,P$ 分别投影到奇模与偶模，$D_{nn}=n$，$J=O-P$，$Q=JD$。以下 Bessel 函数 $J_n$ 的自变量均为 $2gT$。置

$$
\begin{aligned}
U_{nm}&=2m\int_0^\infty\frac{dT}{T(e^T-1)}J_n J_m,\qquad
K=UP+JUO,\\
R&=(1+K)^{-1},\qquad R'=JRJ,\qquad
M=QR,\qquad M'=QR',\\
N&=1+2(PUP+OUO).
\end{aligned}
\tag{3}
$$

$K_{nm}=(-1)^{nm+m}U_{nm}$，$DU,M,M'$ 都对称，$N^{-1}$ 是八边形解所需的分块逆核，$\Gamma_{\rm cusp}/4=qR_{11}$。$U_{nm}=O(g^{n+m})$，以下只作形式运算。

用两个列向量 $A,B$ 表示标量源，

$$
A_n=\int_0^\infty\frac{dT}{T(e^T-1)}J_n(e^{T/2}\cos rT-J_0),
\quad
i B_n=\int_0^\infty\frac{dT}{T(e^T-1)}J_n e^{T/2}\sin rT .
\tag{4}
$$

胶子 $A_F,B_F$ 只把 $A$ 的奇模和 $B$ 的偶模中的 $e^{T/2}$ 换成 $e^{-T/2}$。约定 $\kappa=-A,\tilde\kappa=iJB$，胶子同式。两种粒子均取

$$
E-1=-4g(RA)_1,\qquad p-2r=-4ig(R'B)_1 .
\tag{5}
$$

这里的 $J$ 必须明确。[1407.1736v1 附录 A](https://arxiv.org/pdf/1407.1736v1) 给出胶子源、色散及二次型，[1306.2058v2 附录 E](https://arxiv.org/pdf/1306.2058v2) 给出两物种通用的正弦交错号和尖点归一化，[1402.3307v1 附录 C](https://arxiv.org/pdf/1402.3307v1) 也说明正弦源要作奇偶变号。余弦源在配 $E=1+4g(R\kappa)_1$ 时用 $J_0-\cos$ 的方向，见 [单粒子注记](string.md)。FFOPE III 源式的正弦向量没有这个交错号。其八边形项仅用奇模正弦的平方，因而无影响。对标准 BES 的完整 $f_3$，本节固定采用 BSV 的带交错号收缩，即裸正弦配 $M'$。把未变号的正弦在两个物种都直接配 $M$ 是另一组公式，不能把本节的恒等式直接移去。最高齐次结论不受这一差别影响。

### 密度输入

记 $\langle V,H V\rangle=V^t H V$，普通转置不取共轭。用 $\Sigma,\Delta$ 标记双腿取和、取差。初等测度指数为

$$
I_\pm(r)=\int_0^\infty\frac{dT}{T(e^T-1)}
(J_0-1)(2e^{\pm T/2}\cos rT-J_0-1).
$$

在 [Born 密度](thermal.md) 上，标量的修正指数为

$$
\begin{aligned}
I_+(r)+I_+(s)+\mathcal D+\mathcal G,\qquad
\mathcal D&=-\langle A_\Sigma, M A_\Sigma\rangle
            -\langle B_\Sigma, M' B_\Sigma\rangle,\\
\mathcal G&=2\langle P A_\Delta, D N^{-1} P A_\Delta\rangle
            -2\langle O B_\Delta, D N^{-1} O B_\Delta\rangle.
\end{aligned}
\tag{6}
$$

其中 $\mathcal G=\log G_{\rm oct}$。这是 FFOPE III 式 (25) 与 BSV 直接五边形相乘后的对称形式。具体地，创建五边形含逆直接五边形，Watson 比的平方根消去其反对称相位，剩下两测度各半与对称直接五边形之逆。对称直接五边形的初等指数为 $-(I_+(r)+I_+(s))/2$，交叉二次型恰补成源之和的平方。$G_{\rm oct}$ 是两种投影源之差的平方。各投影源的含快度部分逐阶是 $\tanh(\pi r)$ 的导数或它本身，见 [局部源推导](corner.md) 中的 $M_nd$，其余为常数。因此 $G_{\rm oct}$ 的每阶是有限热多项式，对角为一。

记大根 $X(\xi)=(\xi+\sqrt{\xi^2-4q})/2\sim \xi$。令 $z=X(x),z'=X(x+i)$。胶子在 $-q\pi^2/\cosh^2\pi r$ 上的乘子为

$$
\left(\frac{x(x+i)}{zz'}\right)^2
\exp\left(2I_-(r)-4\langle A_F,M A_F\rangle
                       -4\langle B_F,M' B_F\rangle\right).
\tag{7}
$$

这是同快度 $\mu_F/P_{F\bar F}$。直接取 [1402.3307v1 附录 C](https://arxiv.org/pdf/1402.3307v1) 的共轭前因子，亦与 [1407.1736v1 附录 A.3](https://arxiv.org/pdf/1407.1736v1) 的 Born 号相合。

## 通用局部展开

写 $z=gZ$，则 $x=g(Z+Z^{-1})$。星号表示 $Z\mapsto -Z^{-1}$，对多个变量同时作用。定义

$$
v_n=\frac{(-i)^n Z^{-n}}{2n},\qquad
v_n^*=\frac{i^n Z^{n}}{2n},\qquad
c=v+v^*,\qquad d=v-v^* .
$$

这里 $v_n$ 为谱模，与外部变量 $v$ 区分。下列分解保留全部 BES 项，

$$
A=v+UPc,\qquad B=v+UOd .
\tag{8}
$$

事实上
$e^{T/2}\cos rT/(e^T-1)=\cos xT/(e^T-1)+e^{-ixT}/2$，
正弦同式将末项换成 $i e^{-ixT}/2$。无热分母部分给
$\int J_n e^{-ixT}dT/T=(-ig/z)^n/n$，先加 Laplace 阻尼再按 $x$ 的大根展开。其余部分用 Jacobi–Anger 展开

$$
\cos xT-J_0=\sum_{n\ {\rm even}\ge 2}2n\,c_n J_n,\qquad
\sin xT=i\sum_{n\ {\rm odd}}2n\,d_n J_n.
$$

同一分解给出

$$
\begin{aligned}
I_+(r)&=I_0(x)+\log(x/z),\\
I_-(r)&=I_0(x)-\log((x+i)/z'),\\
I_0(x)&=\int_0^\infty\frac{dT}{T(e^T-1)}
  (J_0-1)(2\cos xT-J_0-1).
\end{aligned}
\tag{9}
$$

符号 $I_0(x)$ 在此仅指上述热积分。无热分母的等式来自 $\int(J_0-1)e^{-ixT}dT/T=\log(x/z)$。所有无阻尼变换都作系数的解析延拓，不把发散实轴积分逐项当作通常积分。

## 标量的双常数项

### 传播子

由 (8) 可得 $A+A^*=(1+2UP)c$，$A-A^*=d$，$B+B^*=c$，$B-B^*=(1+2UO)d$。矩阵恒等式为

$$
R(1+2UP)=2P+RJ,\qquad R'(1+2UO)=2O-R'J .
\tag{10}
$$

故 $(RA^*-R'B)_1=-d_1=ix/(2g)$。式 (5) 立即给

$$
(E-1)^*=-i(p-i).
\tag{11}
$$

这是一条局部形式镜像等式，直接核算了穿过收缩割时两根的交换。

### 密度

由 (10) 的转置和 $JR=R'J$ 得

$$
(1+2UP)^t M+M'(1+2UO)=2Q.
$$

故 $\mathcal D-\mathcal D^*=-2c_\Sigma^t Qd_\Sigma$。同理用 $P(A+A^*)=NPc$，$O(B-B^*)=NOd$，得 $\mathcal G-\mathcal G^*=-2c_\Delta^t Qd_\Delta$。两者合并后的变化是 $-4\sum c^t Qd$，按单腿求和。

这个计算应对收敛阶数作如下理解。把 $U=0$ 的自由值先分离。此时 $\mathcal D+\mathcal G=-4\sum v^tQv$，每腿的指数是 $-\log(1-Z^{-2})$。先在外侧 $Z^{-1}$ 幂级数求和。**只对减去自由值后的差**使用星号。因为 $U_{nm}=O(g^{n+m})$，差的每个 $g$ 系数是有限 Laurent 多项式，以上矩阵等式可逐个有限截断证明后取稳定值。总变化与自由值的变化相同，所以差严格不变。无需把两个不相交收敛环域的对数相减。

在每腿 Born 热因子中剥出 $dx/x$。它乘 (9) 中的 $x/z$ 及自由指数因子 $(1-Z^{-2})^{-1}$ 后正好为 $dZ/Z$。余下只含 $I_0(x)$、$\pi x/\sinh\pi x$、相对有理因子和上述不变差。星号同时作用使 $x,y\mapsto-x,-y$，故余下密度不变。双留数即两个 $Z$ 常数项，系数在星号下保持。配合 (11)，证明了 (2) 第一行。

换元与按 $g$ 重排的合法性也可从原 Laurent 展开看出。去自由值前，固定总次数只可能有向负方向无界的幂。先在大根上以 $Z^{-1}$ 展开，再取常数项，每个所需外部阶只用有限多项。去掉自由指数和 Jacobian 后，传播子及剩余因子逐阶均为有限 Laurent 多项式。

## 胶子的局部代数曲线

胶子不能直接照搬标量的双常数项。出现的两条轮廓由一条光滑化的平面曲线联系，差额是原点的二阶极点留数。

### 两个变量

置 $L=z,H=-q/z'$，因而

$$
L+\frac qL=x,\qquad H+\frac qH=-x-i,\qquad
F(L,H)=LH(L+H+i)+q(L+H)=0.
\tag{12}
$$

令 $w_n=i^n(g/z')^n/(2n)=(-i)^n(H/g)^n/(2n)$。在 (8) 的余弦奇模中减去 $v+w$，正弦偶模中减去 $v-w$，即

$$
A_F=Pc+KPc-\alpha,\qquad
B_F=Od+JKJOd+\beta,\qquad
\alpha=Pv^*+Ow,\quad \beta=Ov^*+Pw .
\tag{13}
$$

这是因为两种热因子相差 $e^{-T/2}\cos rT$ 或 $e^{-T/2}\sin rT$。例如前者等于 $(e^{-ixT}+e^{i(x+i)T})/2$。交换 $L,H$ 使 $(\alpha,\beta)\mapsto(-J\beta,-J\alpha)$。再用 $d_1=-ix/(2g)$ 和 (5)，得到

$$
E-1=\mathcal E(L,H):=4g(R\alpha)_1,\qquad
-i(p-i)=\mathcal E(H,L)=-4g(R'\beta)_1 .
\tag{14}
$$

### 密度化简

定义

$$
\mathcal V(L,H)=-4\left[
\langle\alpha,(M-Q)\alpha\rangle+
\langle\beta,(M'-Q)\beta\rangle
\right].
$$

显然 $\mathcal V$ 交换对称。由于 $(M-Q)_{nm}=O(g^{n+m})$，$(R-1)_{1m}=O(g^{1+m})$，$\mathcal E,\mathcal V$ 都在 $\mathbb C[[q,L,H]]$ 内。奇偶性来自每个核元仅有 $g^{n+m+2j}$。特别是

$$
\mathcal E(L,H)=-2iR_{11}H+O((L,H)^2),\qquad
\mathcal V(L,H)=O((L,H)^2).
\tag{15}
$$

将 (13) 代入 (7) 的二次型。分出 $\alpha,\beta$ 的自由项后有

$$
\begin{aligned}
&-4\langle A_F,M A_F\rangle-4\langle B_F,M' B_F\rangle\\
&\quad=-4v^tQv-4w^tQw+\mathcal V(L,H)
 +4\big[(Pc)^t D U(Pc)-(Od)^t D U(Od)\big].
\end{aligned}
\tag{16}
$$

为检查交叉项，将未乘 $-4$ 的两个平方展开。来自 $1+K,1+JKJ$ 的无核部分连同交叉项是
$-(Pc)^tD(Pc)+2(Pc)^tDv^*+(Od)^tD(Od)+2(Od)^tDv^*=v^tQv-(v^*)^tQv^*$。
两个剩余平方的自由值补回 $(v^*)^tQv^*$ 并给 $w^tQw$。这些抵消可逐模先做，故不要求在大 $Z$ 时对 $v^*$ 的平方求和。

(16) 末项由 Jacobi–Anger 给出

$$
2\int_0^\infty\frac{dT}{T(e^T-1)}
 \left[1-2J_0\cos xT+J_0^2\right].
$$

加上 $2I_0(x)$ 后即 $4\int(1-\cos xT)dT/(T(e^T-1))=2\log(\sinh(\pi x)/(\pi x))$，末步由 $\sinh$ 的 Euler 乘积。又 $-4v^tQv=-\log(1-q/L^2)$，$-4w^tQw=-\log(1-H^2/q)$。在 (7) 中，$2I_-(r)$ 的另一个对数消去 $(x+i)^2/(z')^2$，Born 密度、$x^2/L^2$ 和 $dx=(1-q/L^2)dL$ 于是给出完整微分

$$
\boxed{
\omega\,\exp\left(\mathcal V(L,H)+b\mathcal E(L,H)+a\mathcal E(H,L)\right),
\qquad
\omega=\frac{q\,dL}{L^2(1-H^2/q)}
      =-\frac{q^2}{LH}\frac{dL}{F_H}.
}
\tag{17}
$$

这里 $F_H=\partial_H F$。交换 $L,H$ 将 $\omega$ 变为 $-\omega$，因为在曲线上 $dL/F_H=-dH/F_L$。指数中只需同时交换 $a,b$。

### 轮廓与唯一剩余极点

在 $|L|=\epsilon$ 取 $H=-q/(i+L)+O(q^2)$ 的支，$\epsilon$ 固定充分小。定义 $\mathcal I_L$ 为在此逆时针环上积分 (17) 后除以 $2\pi i$。对应的大根换元与原 $x$ 围道相同，故 $\mathcal C_F=i\mathcal I_L$。定义 $\mathcal I_H$ 为在 $|H|=\epsilon$ 的小 $L$ 支逆时针积分同一个微分。交换给出 $\mathcal I_H(a,b)=-\mathcal I_L(b,a)$。

先将指数因子替换为 $q,L,H$ 的任一多项式。对充分小 $q\ne0$，(12) 在双圆盘中光滑，边界只有上述两环。事实上在 $|L|=\epsilon$ 时另一根趋于 $-i-L$，在盘外，交换变量亦然。可能的奇点须有 $(H-L)(L+H+i)=0$，即 $H=L$。代入 $F=F_L=0$，在小盘内与 $q\ne0$ 矛盾。$\omega$ 上 $F_H=0$ 只是投影分歧，换用 $dH/F_L$ 即可。唯一真正的极点为 $L=H=0$。故两环积分之和等于原点留数。

这个结论逐项适用于 (17) 的形式因子。在第一环，$H$ 由
$H=-q/(i+L+q/L+H)$ 递推，$[q^j]H$ 在 $L=0$ 的极阶至多 $j-1$。因此取固定 $q$ 次的留数时，$H$ 的幂有界，$L$ 的正幂也只有有限多可贡献。第二环相同，原点的留数只读一次 Taylor 数据。按多项式截断稳定取极限即可，无须假设 BES 无穷矩阵在有限耦合下一致收敛。

在原点用 $L$ 作参数有

$$
H=-L+\frac{i}{q}L^2+O(L^3),\qquad
\omega=\big(q/L^2+O(1)\big)dL .
$$

据 (15) 指数因子为 $1+2iR_{11}(b-a)L+O(L^2)$。所以

$$
\mathcal C_F(a,b)-\mathcal C_F(b,a)
=i(\mathcal I_L+\mathcal I_H)
=i\,2iqR_{11}(b-a)
=2(a-b)\Gamma_{\rm cusp}/4.
$$

这完成 (2)。若漏掉原点极点，得到的会是错误的 $\log\mathcal W_3$ 交换律，甚至与一圈不符。

## 结论的强度

(2) 与 [首差反演](thermal.md) 合起来，给出所列物理假设下全部热多项式系数的唯一解。第一幂的其它对数、较高扭度和六点振幅均未用来拟合本解。它可替换旧单元 work/first-power-conditional-closure.md 假设 1 中对标量 CDD 具体公式的指定，改用热多项式类与双软相容条件。未证明所有可允许的镜像面函数都属于这个类，亦未建立两端完整符号的反序关系。

## 来源与辨号复核

本次由另一求解进程独立重推 (2)、(10)、(15)–(17)、主部及热反演，2026-12-12 04:07 UTC 核对通过。来源差异如下。

* [Basso v2](https://arxiv.org/pdf/1010.5237v2) 的两条 BES 源方程（源码 EQN）分别是 $1+K$ 与 $1+JKJ$，空穴源（KH）为 $-A,-iB$，而 BPi 的动量为 $2r+4g\tilde\gamma_1$。这直接给出 (5)。采用偶模展开中的偶 Bessel 函数，与其偶性及弱耦合式一致。
* [1306.2058v3 附录 E](https://arxiv.org/pdf/1306.2058v3) 的两条向量比本节各差整体负号，交错号与二次型相同。标量正弦源的整体号按 1402.3307v1，胶子两个源按 1407.1736v1。1407.1736v1 前部的异号 Gamma 比与其弱耦合栏互逆，(7) 选 1402.3307v1 与 [1508.02987v2 附录 A](https://arxiv.org/pdf/1508.02987v2) 一致的方向。
* 这里的 $G$ 始终相对于**同一套 BSV 度量和 Watson 相位**定义，八边形解仅指定其中的额外因子。FFOPE III 文字中不带交错号的向量直接用于分块核没有问题。本证明未将一组未统一约定的公式拼接后宣称它们逐项相等。

还可从软角直接区别约定。固定谱 (5) 及八边形 $G$，仅在已经对称化的 (6)、(7) 中把两处 $M'$ 都换成 $M$。由 (3)，$(M-M')_{12}=-8\zeta(3)g^3+O(g^5)$。标量在首极点有 $B_1\sim-ig/(2x),B_2\sim-g^2/(4x^2)$，故首差指数最奇异项为

$$
2i\zeta(3)g^6(x^{-1}+y^{-1})(x^{-2}+y^{-2}).
$$

双留数给 $[q^4uv\,a^3]$ 的差 $8\zeta(3)$。胶子 $B_{F,2}$ 在 $i/2$ 正则，无法贡献 $a^3$。此阶首差没有 $b$，因此这组替换破坏交换。这个检验只针对所述替换，未同时改变色散或 Watson 相位。
