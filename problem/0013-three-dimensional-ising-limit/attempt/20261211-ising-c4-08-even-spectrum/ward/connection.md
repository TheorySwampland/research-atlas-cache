# 真长度上的径向联络型

取[有界饱和](saturation.md)、[02 内部质量型](../../20261211-ising-c4-02-entropy/review/internal.md)及[径向表示](../radial.md)。这些仍依赖前述候选上游。本页在 $\lambda=\sqrt\kappa>0$ 的开半轴上工作，允许 $\lambda=0$ 另有谱空间，未要求正长度空间约化质量。令 $\mathsf M$ 为内部非负质量，$\mu$ 为内部位置测度。采用
$$
   \mathcal K_+=L^2((0,\infty),d\lambda;\mathcal N),\quad
   U_a f(\lambda)=a^{-1/2} f(\lambda/a),\quad
   \mu(g)(\lambda)=\nu(g(\lambda\,\cdot\,)).
$$
$\nu$ 为与 $\lambda$ 无关的交换正算子值测度，$\nu(1)=I,\nu(y)=0,\nu(y^2)=I$。用楔反射给出的实结构平凡化 $\mathcal N$，则实剖面和 $\mathsf M$ 均保持实结构。$U_a\mathsf M U_a^{-1}=a\mathsf M$。

## 结论

写 $x=\log\lambda,\ p=-i\partial_x$，
$$
        (\mathcal T v)(\lambda)=\lambda^{1/2} v(\log\lambda).
$$
此处的幂是 $+1/2$，使质量能量型在对数长度上平移不变。设 $v$ 在 $x$ 有紧支撑且 $\mathcal T v\in\operatorname{Dom}\mathsf M$。存在 $\mathcal N$ 上非负自伴 $A$ 及 $\mathcal V_A=\operatorname{Dom}\sqrt A$ 上连续的 Hermitian 型 $C$，使
$$
 \boxed{\quad
  \|\mathsf M\mathcal T v\|^2
       =\int_{\mathbb R}P(\xi)(\widehat v(\xi),\widehat v(\xi))\,d\xi,\qquad
  P(\xi)=\xi^2 I+2\xi C+A \ \ge0 .\quad}                             \tag{1}
$$
Fourier 取酉规范，$p$ 对应 $\xi$。$A$ 在型式中指 $\sqrt A$ 的平方型。$A$ 在实结构下不变，$C$ 则变号，且
$$
                 |C(v,v)|\le \|v\|\,\|\sqrt A v\| .                   \tag{2}
$$
这里不把 $C$ 预设为稠密定义的自伴算子。特别是 (1) 的全局闭型域未必包含于单独的 $p$ 型或算子域。

对 $f,g\in C_c^\infty(\mathbb R)$ 实，$\nu(g)$ 保持 $\mathcal V_A$，且在此域按型
$$
 \boxed{\begin{aligned}
   [C,\nu(g)]&=0,\\
   \tfrac12[\nu(f),[A,\nu(g)]]
      &=\nu(f'g')-\nu(f')\nu(g')-\nu(y f')\nu(y g').
 \end{aligned}}                                                      \tag{3}
$$
若另能证明 $C=0$，则 [helicity 径向稿 (1)](../helicity/radial.md) 对应的角算子为 $A-I/4$。本页不将这一条件当成已证。

## 对数长度上的闭型

采用 [02 内部质量型 (1)–(5)](../../20261211-ising-c4-02-entropy/review/internal.md) 的
$$
       U(c)^*\mathsf M^2 U(c)=\mathsf M^2+4c\,d+4c^2\kappa,\qquad
       U(c)=e^{ic\kappa},\qquad
       \tfrac12[\kappa,[\mathsf M^2,\mu(g)]]=2\mu(zg'(z)).
$$
最后一式在紧长度带测试上读。由两参数共轭和 Fourier 反演，对实 Schwartz 函数 $F,G$ 在正长度紧带上有
$$
 \begin{aligned}
 \tfrac12[F(\kappa),[\mathsf M^2,G(\kappa)]]
                      &=4\kappa F'(\kappa)G'(\kappa),\\
 \tfrac12[F(\kappa),[\mathsf M^2,\mu(g)]]
                      &=2 F'(\kappa)\mu(z g'(z)).                   \tag{4}
 \end{aligned}
$$
具体地，两个指数 $e^{ic\kappa},e^{ib\kappa}$ 给第一式右边 $-4cb\kappa e^{i(c+b)\kappa}$，第二式对单指数给 $2ic e^{ic\kappa}\mu(zg')$。这些公式只用连续型与可积的多项式图增长。函数在所测两紧带附近相同即可换用，若需双带取同一延拓。特别 $\mathsf M^2$ 型在两个长度支撑相距正数的紧带间为零，取第一式中同一函数在两带分别为零和一即可。

先在所有紧支 $v$ 且 $\mathcal T v\in\operatorname{Dom}\mathsf M$ 的向量上写 $\mathfrak q(v)=\|\mathsf M\mathcal T v\|^2$。它们在 $L^2(dx;\mathcal N)$ 中稠密，因为可先在物理空间用 $\operatorname{Dom}\mathsf M$ 逼近，再用长度紧带的光滑截断。该截断保持质量型域，可用 [02 反向稿 (5) 前](../../20261211-ising-c4-02-entropy/review/reverse.md#两个单参数群的共同型域) 的双函数计算。为明确所需条件，也可直接用 [02 热核 (1)](../../20261211-ising-c4-02-entropy/heat.md)（$\kappa=h$ 时）对长度带证明。采用内部型输入时，要求 $\operatorname{Dom}\mathsf M\cap\operatorname{Dom}\sqrt\kappa$ 在 $\mathsf M$ 图中为核。其在本模型的验证见下文。

$x$ 的实光滑截断 $f$ 满足
$$
 \mathfrak q(fv)=\Re\mathfrak q(v,f^2v)+\int |f'(x)|^2\|v(x)\|^2dx .
$$
这是 (4) 取 $F(\kappa)=f(\log\sqrt\kappa)$，再用 $\|\mathcal T v\|^2=\int e^{2x}\|v(x)\|^2dx$。把 $f$ 与 $(K^2-f^2)^{1/2}$ 的两式相加，取 $K=2\|f\|_\infty$，得到
$$
  \mathfrak q(fv)\le C\|f\|_\infty^2\mathfrak q(v)+C\|f'\|_\infty^2\|v\|^2 .
                                                                    \tag{5}
$$
零函数单独理解。由此 $\mathfrak q$ 可闭。事实上若 $v_n\to0$ 于 $L^2(dx)$ 且 $\mathsf M\mathcal T v_n\to z$，则对每个紧支 $f$ 有 $\mathsf M\mathcal T(fv_n)\to0$，由 (5) 及 $\mathsf M$ 闭性。与固定初域向量 $\mathsf M\mathcal T w$ 配对时，可选 $f$ 在 $\operatorname{supp}w$ 邻域为一，因异带型为零，故 $z$ 与全部这些像正交。它也在像闭包中，故为零。以后用同一符号表示闭型。在任意紧 $x$ 带上的闭型向量仍在初域中，先将逼近列乘共同紧支截断用 (5)，再用 $\mathsf M$ 的闭性。

核条件可这样验证。回到含 $b,k$ 的空间，紧局域平移光滑向量在能量半阶域图稠密，由小菱形循环性及时间卷积。可取固定楔内的 Poincaré 群卷积，故由 [domain (3)](domain.md) 同时在 $\sqrt Q$ 域，也在 $\sqrt{Q_*}$ 域。在 $b$ 正紧带和有界 $k$ 带上，能量图控制 $\mathsf M$ 图。给定任一内部 $\mathsf M$ 域向量，张量上一个单位外部带波，用上述向量在能量图逼近，再对外部带波作偏内积。收敛保持到内部 $\mathsf M$ 图，且每个偏内积在 $\sqrt\kappa$ 域，因为 $\sqrt{b\kappa}\le\sqrt Q$，二者强对易。这里没有对不保持 $Y$ 域的锐 $k$ 截断断言其保持整个 $Q$ 域。

## Fourier 分解

$x$ 平移 $v(x)\mapsto v(x-s)$ 使 $\mathcal T v$ 变为 $e^s U_{e^s}\mathcal T v$，故 $\mathfrak q$ 平移不变。另由 (4) 取 $x$ 自身，在每个紧支上以光滑截断延拓，得到调制公式
$$
   \mathfrak q(e^{itx}v)=\mathfrak q(v)+2t\mathfrak c(v)+t^2\|v\|^2,
       \qquad |\mathfrak c(v)|\le\|v\|\sqrt{\mathfrak q(v)} .          \tag{6}
$$
这里 $\mathfrak c$ 为一阶 Hermitian 型。二阶交换子是乘子，故三次为零；在紧支上可沿 $t$ 积分，所得式及其图界延至全域。实结构下 $\mathfrak q$ 保持、$\mathfrak c$ 变号。

$\mathfrak q$ 的非负自伴算子与全部平移对易，在 Fourier 表示中可分解为闭型 $q_\xi$。$\mathfrak c$ 亦平移不变，在 $\mathfrak q+I$ 图内由有界算子表示，因而分解为 $c_\xi$。可先以 $(1+\mathfrak q)^{-1/2}$ 作用两侧后分解有界算子，这里 $\mathfrak q$ 按对应算子读。取可数有理 $t$ 的共同满测集，(6) 及其平移版本给
$$
  q_{\xi+t}=q_\xi+2t c_\xi+t^2 I,\qquad c_{\xi+t}=c_\xi+t I
$$
且两域相同。确实右侧的图范数与原图范数等价，由 (6) 的上盖和反向平移即得，闭型分解按点唯一。逐点上盖 $|c_\xi(v)|\le\|v\|\sqrt{q_\xi(v)}$ 也可从全部有理 $t$ 下非负性得到。于是
$$
       A_\xi=q_\xi-2\xi c_\xi+\xi^2 I,\qquad C_\xi=c_\xi-\xi I
$$
在有理平移下不变。前一个为闭非负型，与 $q_\xi$ 图范数等价，后一型满足 (2) 中的相应上盖。对 $(1+A_\xi)^{-1}$ 以及 $C_\xi$ 两侧夹 $(1+A_\xi)^{-1/2}$ 的有界表示使用有理平移不变性即知几乎处处为常数。可测性可在有界 $\xi$ 段先用原图坐标中有统一正下界和上界的 $1+A_\xi$，取逆后还原，或用可数基本截面的图投影求预解。标量矩阵元在所有有理平移下不变，作光滑卷积再去近似单位即得常数。于是得到 (1)、(2)。实结构还将 Fourier 变量 $\xi$ 变为 $-\xi$，给所述 $A,C$ 的实性。

## 无量纲测度

记 $G_g(x)=\nu(g(e^x y))$，在物理坐标即 $\mu(g)$。它与长度乘子对易，保持物理质量型域，由 [02 内部型 (1)–(2)](../../20261211-ising-c4-02-entropy/review/internal.md)。对固定紧 $x$ 段，$G_g$ 保持该段上 $\mathfrak q$ 图域并有界。若 $v\in\mathcal V_A$，取光滑紧支 $\chi(x)$，则 $\chi G_g v$ 及其对 $x$ 的导数在 $L^2(dx)$ 中，且 $\chi G_g v$ 在 $\mathfrak q$ 域中。由
$$
              \sqrt{A(v)}\le\sqrt{P(\xi)(v)}+|\xi|\|v\|
$$
可知 $\chi G_g v\in L^2(dx;\mathcal V_A)$。把 $g$ 依次换成 $(y\partial_y)^j g$ 后同理。因此 $G_g(x)$ 在 $\mathcal V_A$ 上逐点有界并对 $x$ 强光滑。具体用局部一维 Sobolev 估计，右侧各图界由 $\|v\|_{\mathcal V_A}$ 控制。这也证明 $x=0$ 处的 $\nu(g)$ 保持该域。

在 $\mathcal T$ 坐标，(4) 第二式取 $F(\kappa)=x$，给
$$
         \tfrac12[x,[\mathfrak q,G_g]]=G'_g .
$$
在紧支光滑的 $\mathcal V_A$ 值测试上，$\mathfrak q=p^2+2Cp+A$ 按型，故左侧为 $i[p+C,G_g]=G'_g+i[C,G_g]$。这里交换 $x,G_g$ 可先在紧支内，算子 $p$ 只在平移变量作分部。由逐点图连续性得 $[C,G_g(x)]=0$，特别取 $x=0$。再取两枚 $G_f,G_g$ 的二阶交换子，径向微分给 $G_f' G_g'$，联络项为零，余为 $\tfrac12[G_f,[A,G_g]]$。在物理表示按 02 的内部速度等号，同一型为
$$
       e^{2x}\big(G_{f'g'}-G_{f'}G_{g'}\big).
$$
令 $x=0$ 即得 (3)。上述计算只需紧支光滑张量测试，用图连续及在紧段上的光滑性可以直接代入乘子作用后的测试。

## 带联络的长度波

用 [helicity 径向稿](../helicity/radial.md) 的 $j=1,2$ 标签，$\alpha_j=j(j-1)$，$u_j(s)$ 为 $\Re s>1/2$ 上的长度传递。则 $u_j(s)\in\mathcal V_A$ 且在该图范数全纯，满足
$$
 \boxed{\quad
  \big(A+2i(s+1/2)C-(s+1/2)^2 I\big)u_j(s)
      =\big(\alpha_j-s(s+1)\big) u_j(s+2)
                  \quad\text{于 }\mathcal V_A^* .\quad}              \tag{7}
$$
证明。取在零附近光滑截去的 $r^{-s}$ 作输入，离开截断后输出为 $\lambda^{-s}u_j(s)$。输入在质量平方算子图范数中全纯，由两次微分和尾部 $r^{-\Re s}$ 可积于平方范数。输出在局部质量型域中全纯。在 $x$ 紧段上改为 $\mathcal T$ 坐标即 $e^{-(s+1/2)x}u_j(s)$。前节的 Fourier 图界加一阶 $x$ 导数界即给 $\mathcal V_A$ 全纯性。作用于紧支 $\mathcal V_A$ 值测试，$p$ 在该幂波上为 $i(s+1/2)$，输出质量平方的给定值为 $\lambda^{-s-2}(\alpha_j-s(s+1))u_j(s+2)$，由体积权 $e^{2x}$ 还原即得 (7)。无须假设 $\mathcal V_A$ 上存在 $C$ 的算子核。

特别令 $d=u_t(1)$，实结构保持 $d$，于是
$$
     (A-\tfrac94)d=-3iCd,\qquad
     C(d,d)=0,\qquad A(d,d)=\tfrac94\|d\|^2.                           \tag{8}
$$
对每个实的有限乘子多项式 $F$，由 $\nu(g)$ 生成，$C(Fd,d)=0$。确实由交换和自伴性该数为实，由实结构变号它又纯虚。于是 $A(Fd,d)=9\langle Fd,d\rangle/4$。这只给 $Cd$ 在该循环方向上的消失，未将 $F d$ 的图稠密性作为已知。
