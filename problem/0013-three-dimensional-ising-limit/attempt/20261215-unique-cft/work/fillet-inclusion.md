# 半侧模包含与截锥的局部重叠

[两角模比][relative]把单个非负剖面的模平移暂列为前提。此处给出由标准实子空间和半侧不变推出它的证明，并在去射线的最后一步反向利用解析条带。半侧构造的原型是 [Araki–Zsidó 定理 2.1 的第 7 节](https://arxiv.org/pdf/math/0412061#page=31)。这里只处理共享真空的情形。连续谱、非标准相对交换子都允许。

## 含一个缺口的条带

记 $N\subset M$ 为作用在同一 Hilbert 空间的 von Neumann 代数，真空 $\Omega$ 对二者均循环分离。$K_L$ 是 $L$ 自伴部分作用在 $\Omega$ 上的闭实空间。用

$$
 D_L(t)=\Delta_L^{-it/(2\pi)},\qquad
 K_L^\sigma=J_L K_L,\qquad
 \operatorname{Ad}D_M(t)(N)\subset N \quad(t\ge0).
$$

最后一项是唯一的半侧假设。先只在实子空间上使用 $K_N\subset K_M$ 及 $D_M(t)K_N\subset K_N$。

实轴上的 $W(t)=D_N(-t)D_M(t)$ 有解析延拓到 $0<\Im z<\pi$，闭条带上强连续、范数不超过一，且 $W(t+i\pi)=J_NW(t)J_M$。具体实现如下。

* 令 $P_L$ 为 $K_L$ 的实正交投影，$C_L=(P_L+P_{iK_L})/2=(1+\Delta_L)^{-1}$。取关于 $r\leftrightarrow1-r$ 对称、避开 $0,1$ 的连续窗 $L_n$，作用于 $C_L$。它们均为自伴压缩，强趋恒等。$F_{L,n}(z)=D_L(z)L_n(C_L)$ 是整算子族。其在两边取值满足 Tomita 图关系 $(F_{L,n}(t)x,J_L F_{L,n}(t+i\pi)x)\in\operatorname{Graph}(S_L)$。
* 在闭条带上取 $W_n(z)=F_{N^\sigma,n}(-\bar z)^*F_{M,n}(z)$，这里 $N^\sigma$ 表对偶实空间。下沿给 $L_n(C_{N^\sigma})W(t)L_n(C_M)$，上沿给相同两窗夹住 $J_NW(t)J_M$。得上沿时，把第一窗在上沿的向量转到 $N$ 的 Tomita 图，再用 $S_N\subset S_M$，把正平方根移过内积。全过程可用图的有界方程完成。
* 两沿都是压缩，每一档内部有界。由条带极大原理得每档都是压缩。对固定向量，两沿局部一致收敛于预期酉算子作用的向量。对 $e^{-z^2}(W_n-W_m)x$ 再用极大原理，高斯因子控制大实部，得闭条带上一致 Cauchy。去因子即给 $W$ 的强延拓。

现在设

$$
 \psi(z)=i\pi/2-\log\big((1-e^z)i\big),\qquad V(z)=W(\psi(z)).
$$

括号落在闭右半面，只在下沿原点为零，故主支对数即够。下沿 $s<0$ 映到实数 $-\log(1-e^s)>0$，$s>0$ 映到 $-\log(e^s-1)+i\pi$，上沿 $s+i\pi$ 映到实数 $-\log(1+e^s)<0$。于是

$$
 V(s)K_N\subset K_N\quad(s\ne0),\qquad
 V(s+i\pi)K_N^\sigma\subset K_N^\sigma .
$$

第一条在 $s<0$ 用半侧性，在 $s>0$ 用 $J_M K_N\subset K_M^\sigma\subset K_N^\sigma$。第二条是半侧性的对偶。

对 $K_N$ 中的两枚光滑实测试向量 $x,y$，考虑

$$
 F(z)=\langle J_N D_N(z)x,\ V(z)D_N(z)y\rangle .
$$

这里内积第二槽线性。两沿均为实数。按实轴反射，有界的孤立缺口可去，周期延拓与 Liouville 定理得 $F$ 常数。以光滑实测试的复张成稠密性，取 $U_1=J_N V(i\pi)J_N$，就有

$$
 V(s)=D_N(s)U_1D_N(-s)\quad(s\ne0),\qquad
 V(s+i\pi)=D_N(s)V(i\pi)D_N(-s).
 \tag{1}
$$

## 不用无穷模时间的群律

对 $x>0$ 写 $U(x)=D_N(\log x)U_1D_N(-\log x)$。由 (1)，

$$
 U(x)=W(-\log(1-x))\quad(0<x<1).
$$

取 $x,y>0,\ x+y<1$，置 $s=-\log(1-x/(1-y))$、$t=-\log(1-y)$。恒等式

$$
 W(s+t)=D_N(-t)W(s)D_N(t)W(t)
$$

立即给 $U(x+y)=U(x)U(y)$。用共同缩放延至全部正数，再用取逆延至实数。于是

$$
 \begin{aligned}
 D_N(-t)D_M(t)&=U(1-e^{-t}),\\
 D_L(t)U(x)&=U(e^t x)D_L(t)\quad (L=M,N),\\
 J_L U(x)&=U(-x)J_L\quad (L=M,N),\\
 J_N J_M&=U(2),\qquad J_N U(1)=U(1)J_M .
 \end{aligned}
 \tag{2}
$$

第一式在 $t<0$ 用相反参数的余循环，第二式对 $L=M$ 由第一式。反射负轴在 $L=N$ 时取 (1) 上沿，$J_NJ_M=U(2)$ 则是下沿 $s=\log 2$。这些等式给其余结论。真空固定及群在零处的强连续性可直接读第一式。

对每个 $x<1$，第一式和模自同构给 $\operatorname{Ad}U(-x)N\subset M$。取 $x\uparrow1$，得 $N\subset\operatorname{Ad}U(1)M$。由最后一个反射关系，取模共轭得到 $N'\subset\operatorname{Ad}U(1)M'$，故

$$
 \boxed{\operatorname{Ad}U(1)M=N.}
$$

正能延拓先在上半面 $\Re\zeta<1$ 用 $W(-\log(1-\zeta))$，再平移实部并乘已构造的实轴酉算子。公共负实射线保证不同平移在交集上相等。

## 从正剖面到有下界的剖面

$M=M_0$，$f\ge0$ 有正二次上盖，故 $M_f$ 含小菱形且在普通楔内，两侧循环。普通楔伸缩给 $D_M(s)M_fD_M(-s)=M_{e^sf}\subset M_f$ 对 $s\ge0$。以上构造即给 $E_f$。常数一的路径与物理光向平移 $T$ 同一，由[模比唯一性][relative]。对 $f+1$ 也有单独路径，故 $T$ 与 $E_f$ 在所有参数对易。

若 $g=c+f$ 仅有常数下界，取 $f\ge0$，则 $T(ct)E_f(t)$ 为一参数群，满足 $g$ 的全部路径及反射要求。这个步骤不能预先调用负剖面的半侧包含。配合浅平面切口与[二次包络][relative]即接任意有界连续剖面。

## 反向条带与截锥

设 $M$ 为[去射线][raycut]的 $T(a,b)$ 的代数，$U(t)$ 是正能光向平移，且已证明 $D_M(s)U(t)=U(e^st)D_M(s)$。固定 $c=b/2$，令 $V(z)=U(e^z c)$。对 $K_M$ 光滑实向量取前节相同的 $F$，实轴上常数由伸缩直接给出。只需下沿的解析唯一性，故上沿在 $i\pi$ 的值等于下沿的值。去掉光滑化得到

$$
 \langle J_M x,U(c)y\rangle=\langle x,U(-c)J_M y\rangle,\quad x,y\in K_M.
 \tag{3}
$$

若 $y\in K_M$ 且 $U(c)y\in K_M$，(3) 左侧实。故 $U(c)y=J_MU(-c)J_M y$。小管 $T(a,b/2)$ 的实空间及其 $c$ 向平移均在 $K_M$ 内，复张成稠密，于是这个有界算子等式在全空间成立。再代回 (3)，得 $U(c)K_M\subset K_M$。

这里回到真代数有一条更短的路。设 $L=\mathcal M(C_a)$，则 $M,\operatorname{Ad}U(c)M\subset L$，且 $\Omega$ 对 $L'$ 循环。任一 $\operatorname{Ad}U(c)M$ 中的自伴算子 $A$ 满足 $A\Omega\in K_M$，故有自伴 $B_n\in M$ 使 $B_n\Omega\to A\Omega$。对任意 $Y,Z\in L'$，$B_nY\Omega\to AY\Omega$ 和 $B_n^* Z\Omega\to A^*Z\Omega$。在 $Y\Omega,Z\Omega$ 上取交换子矩阵元极限就得到 $A\in M$，不需 $B_n$ 一致有界。由自伴分解得 $\operatorname{Ad}U(c)M\subset M$。伸缩把单个正参数扩到全部正参数。上移开管覆盖 $C_a$，由加性给 $\mathcal M(T(a,b))=\mathcal M(C_a)$。因此无需另外构造远端开菱形，也不用对每个平移参数分别恢复 Tomita 域。

## 形式化接口

下游 [Analysis/Modular/Inclusion][analysis] 给出条带及 (1)。[Conformal/Modular/Inclusion][conformal] 给出一参数群、代数等号、正能及普通楔运动到剖面平移的接口。具体的普通楔几何作用、广义极限场的局部循环、浅平面切口等仍是上游前件，未在本页假定真实 Ising 原格已满足。

[relative]: fillet-relative.md
[raycut]: ../../20261214-fixed-point-subtraction/work/raycut.md
[analysis]: https://github.com/TheorySwampland/three-dimensional-ising--lean/tree/main/research/unique-cft-lean/output/UniqueCFT/Analysis/Modular/Inclusion
[conformal]: https://github.com/TheorySwampland/three-dimensional-ising--lean/tree/main/research/unique-cft-lean/output/UniqueCFT/Conformal/Modular/Inclusion
