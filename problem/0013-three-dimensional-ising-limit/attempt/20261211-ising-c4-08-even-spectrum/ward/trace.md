# 从径向联络到二阶域

沿用[联络型](connection.md)、[循环压缩](cyclic.md)及[全输出范数](../norm.md)。以下是内部谱的条件结论，未从实际网证明本页的两个额外联络前提。取真长度 $\lambda=\sqrt\kappa$，$\mathsf M\ge0$ 为内部质量，径向形状 $A$ 的型域记为 $\mathcal V_A$。

## 结论

假设 $d=u_t(1)\ne0$，并且
$$
        Cd=0\text{ 于 }\mathcal V_A^*,\qquad
        |C(w,v)|\le c_0\|w\|\,\|v\|_{\mathcal V_A}
                              \quad(w,v\in\mathcal V_A).           \tag{1}
$$
下文将 $Cv\in\mathcal N$ 用于第二式给出的连续映射。条件 (1) 可由 [helicity 联合谱](../helicity/joint.md) 的联合可分解性推出，因为此时 $C^2\le A$ 且 $d$ 只在 $c=0$ 支持。这里允许一般不强对易的 $A,C$。记 $d_0=d/\|d\|$，$P$ 为正长度上按点向 $d_0$ 的投影，在零长度上取零。则
$$
 \boxed{\begin{gathered}
    P\text{ 约化 }\mathsf M,\qquad
      PJ_t=\|d\|\,d_0\mathcal H,\qquad PJ_w=0,\\
          (I-P)Y\in\operatorname{Dom}\mathsf M^2,\qquad Y=\kappa Z_1 .
 \end{gathered}}                                                    \tag{2}
$$
第一行只需 (1) 中的 $Cd=0$。设再有[全输出范数 (2)](../norm.md)的逐质量等式，质量零无分量。对 $\rho(dy)=\langle d_0,\nu(dy)d_0\rangle$ 有如下改进，$\delta_0>0$ 为某个固定小常数，
$$
 \boxed{\quad \int |y|^{3-\delta_0}\rho(dy)<\infty
                    \quad\Longrightarrow\quad
                \int |y|^3\rho(dy)<\infty .\quad}                   \tag{3}
$$
未由上游验证 (3) 的左端。这个结论不要求长度传递只有有限种角度，也不要求 $d$ 在自旋方向有半阶正则性。

## 正长度上的微分与约化

由 [connection (8)](connection.md)，$Ad=9d/4$。对每个 $\chi\in C_c^\infty((0,\infty))$ 按 [connection (1)](connection.md) 有
$$
        \mathsf M^2(\chi d_0)=(-\chi''+2\chi/\lambda^2)d_0 .          \tag{4}
$$
确实在紧带的 $\mathcal T$ 坐标测试时，左边对应的 Fourier 型由 $P(\xi)d_0=(\xi^2+9/4)d_0$ 作用。这对紧带上任意质量型域测试成立，用局部化可在全空间读作算子等式。为说明零端无漏项，取一枚光滑长度窗在 $\operatorname{supp}\chi$ 附近恒一、在正轴紧支。把 $\mathsf M$ 型中另一端的测试乘该窗不会改变值，由 [connection (4)](connection.md) 的第一条二重对易式，同一窗可取在两份分离支撑分别恒零和一。该二重对易式的全空间版本只需对 $\kappa$ 取 Schwartz 函数，由 [02 反向稿 (5) 前](../../20261211-ising-c4-02-entropy/review/reverse.md#两个单参数群的共同型域) 的延拓即得。

半轴算子 $-\partial_\lambda^2+2/\lambda^2$ 的紧支光滑域在三半阶变换 $\mathcal H$ 定义的质量平方图中稠密。取任意质量正紧带的光滑输入，变换后在零处为 $O(\lambda^2)$、一阶导为 $O(\lambda)$，无穷处两者迅降。在 $[\epsilon,2\epsilon]$ 去零的截断给二阶交换误差 $O(\sqrt\epsilon)$，无穷端同样可去。原输入在质量平方图中稠密，故结论成立。由 (4) 的自伴限制，$P$ 的像约化 $\mathsf M$。令 $J_d=d_0\mathcal H$。$J_d^*J_t,J_d^*J_w$ 同时与输入质量和伸缩对易，故均为常数倍恒等。第二个由横向反射为零，第一个由 $u_t(1)=d$ 为 $\|d\|$。得 (2) 第一行。

## 余向量的零端

令 $z=(I-P)Z_1$，先只在正长度上定义，在零长度上取零。由 [02 接触项 (1)–(3)](../../20261211-ising-c4-02-entropy/contact.md)，
$$
           z=-\mathbf 1_{\lambda>0}(I-P)v_1,\qquad
                z,\ (\lambda\partial_\lambda)z,\ \lambda^2 z\in L^2.
                                                                    \tag{5}
$$
第二项由 $v_1$ 在几何伸缩生成元域中得到，质量波 $1/(1+M^2),M/(1+M^2)$ 的 Euler 导数平方可积，正长度投影及 $P$ 均与几何伸缩对易。第三项用接触稿的大端尾界。

在任意紧正长度带上 $\mathsf M^2 z=-z$，按局部质量型读。具体地，取 [02 接触项 (1)](../../20261211-ising-c4-02-entropy/contact.md) 的 $H_0(\epsilon M)$ 乘
$$
     J_t[M^2/(1+M^2)]+J_w[M/(1+M^2)]
$$
的输入波。对该近似作用 $\mathsf M^2+1$ 的结果，由三半阶与正弦的支撑比较只在 $\lambda\le C\epsilon$。近似在正长度紧带上强收敛到 $Z_1$，因 $J_t H_0(\epsilon M)$ 是稳定值，其余两项在质量平方可积空间中用支配收敛。对任一紧支光滑窗 $h$，在两份近似之差 $u$ 上有
$$
        \|\mathsf M(hu)\|^2+\|hu\|^2=\|h'u\|^2 ,
$$
由 [connection (4)](connection.md) 及窗支撑离开源项。先取实窗，复窗可分开。因此近似在局部质量型图中收敛，保持局部方程。$P$ 约化 $\mathsf M$ 且与长度窗对易，故同一结论适于 $z$。

取 $h=\lambda\chi_j(\lambda)$，其中 $\chi_j$ 光滑紧支于正轴，逐点趋一，$|\chi_j|+|\lambda\chi_j'|+|\lambda^2\chi_j''|$ 一致有界，例如两端分别作二幂截断。由上式及 (5) 得 $\|\mathsf M(\lambda\chi_j z)\|\le C\|z\|$。按 [connection (1)](connection.md) 中的 Fourier 公式和 $\sqrt{A(w)}\le\sqrt{P(\xi)(w)}+|\xi|\|w\|$，有
$$
   \int_0^\infty \big\|\sqrt A \chi_j z\big\|^2d\lambda
       \le 2\|\mathsf M(\lambda\chi_j z)\|^2
          +2\int_0^\infty
               \big\|(\lambda\partial_\lambda+1/2)(\chi_j z)\big\|^2d\lambda .
$$
右端一致有界，第二项只需 (5)。故 $z\in L^2(d\lambda;\mathcal V_A)$，由 (1) 得 $Cz\in L^2$。

对实光滑紧支于正长度的 $f$，局部方程及 (1) 给全空间算子式
$$
     (\mathsf M^2+1) fz=
           -f'' z-2 f'\partial_\lambda z-2i(f'/\lambda) C z .         \tag{6}
$$
用 $\mathcal T$ 坐标即计算 $[p^2+2Cp+A,f]$，$p=-i\partial_x$，$x=\log\lambda$，恢复质量平方时除以 $\lambda^2$。对局部测试先取光滑 $\mathcal V_A$ 值函数，再在 $x$ 上卷积逼近任一紧支质量型域向量，此卷积在 $\mathfrak q$ 图中收敛且有单独的一阶 $x$ 导数界，因而在 $L^2(dx;\mathcal V_A)$ 中。对更一般测试仍用 (4) 的分离支撑论证。取 $f=\lambda^2\chi_j$，右侧由 (5) 与 $Cz\in L^2$ 支配收敛，左侧以算子闭性取极限，得 (2)。

(6) 的证明实际只需上式所得这一枚 $z$ 上的 $Cz\in L^2$，其中 $Cz$ 可先按 $\mathcal V_A^*$ 值定义。这里还可把此项换成 $M^2(I-P)Y$ 的存在性，二者在 $Cd=0$ 下由 (6) 互推，反向只在正长度开带用分布微分即可。

## 三阶矩的证明位置

式 (3) 可取 $\delta_0=0.47$。见[角梯度提升](lift.md)与[逐质量比较](gain.md)。若另有 [helicity 联合谱排除](../helicity/exclude.md)的全部前提，该稿已从较低阶的范数和式直接给 $d=0$。
