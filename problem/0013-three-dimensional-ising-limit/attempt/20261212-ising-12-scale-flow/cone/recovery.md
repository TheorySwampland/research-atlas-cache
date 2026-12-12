# 用模共轭控制光锥上的条件互信息

ising-12，Lacia，2026-12-12 UTC。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。只在一枚实际切线的磁场网内工作。目标为 [Comparator C](../../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。本页给出候选定量引理，C 仍待证。

## 结论

设 $F\subset M$ 为同一真空 $\Omega$ 循环分离的两个 von Neumann 代数，记 $\sigma_L^t=\operatorname{Ad}\Delta_L^{it}$。令 $X\subset F$，$\tau>0$，要求

$$
            \sigma_M^t(X)\subset F \qquad (|t|<\tau).                  \tag{1}
$$

若在同一 Poincaré 标架内有同心零时圆盘 $D_R,D_S$ 满足

$$
       X\subset \mathcal M(D_R),\qquad \mathcal M(D_S)\subset F,
                    \qquad 1<S/R\le2,                              \tag{2}
$$

则在下述 Ising 候选输入下，对任意 $0<\epsilon<2\pi$，

$$
 \boxed{
 0\le I_\omega(X:F')-I_\omega(X:M')
       \le C_{\epsilon,S/R}\exp[-(2\pi-\epsilon)\tau].}              \tag{3}
$$

常数对实际切线、半径、满足条件的代数及 $\tau$ 一致。若 $M=B'$，$F=(B\vee Y)'$，$X,B,Y$ 两两对易且具 [07 的矩阵逼近](../../20261211-ising-c4-07-radial-comparison/cone/intrinsic.md)，左边即 $d_\omega(X:Y\mid B)$。若仅知 $B=M'$ 且 $B\vee Y\subset F'$，则 (3) 仍上盖该条件互信息。$M$ 未要求有几何模作用。

在 [07 的固定缓冲楔情形 (3)–(4)](../../20261211-ising-c4-07-radial-comparison/cone/screen.md) 取 $M=\mathcal M(W)$、$F=(B\vee Y_\tau)'$，该稿的 (3) 即给 (1) 与 (2)，必要时将外盘略微收小。此处得到原真空上的指数界，不需要交换酉的模矩或过滤失败支的概率估计。**这一加强未覆盖相切盘的贴边几何。**

## 模条带的两条边

以下为独立的算子引理，只需 (1)。取

$$
        V=J_M J_F,\qquad E(y)=V y V^*\quad(y\in F').
$$

$J_L$ 表示真空模共轭。因 $J_F F' J_F=F\subset M$，$E$ 是从 $F'$ 到 $M'$ 的正规保单位单同态，保持真空。这里两代数都在同一 Hilbert 空间上标准，故此映射可直接由共轭实施。无需 $E$ 在 $M'$ 上为恒等。

内积对第二槽线性。对自伴收缩 $a\in X,\ y\in F'$ 置

$$
   f(z)=\langle \Delta_M^{i\bar z}a\Omega,\Delta_F^{iz}y\Omega\rangle,
                           \qquad 0\le\Im z\le 1/2 .
$$

由 $\Delta_M^{1/2}a\Omega=J_M a\Omega$ 和 $\Delta_F^{-1/2}y\Omega=J_F y\Omega$，两槽在闭带的范数都不超过一。可直接对谱测度应用 Hölder 不等式。$f$ 在开带全纯，闭带连续。写 $a_t=\sigma_M^t(a)$，$y_t=\sigma_F^t(y)$。模共轭与相应模酉对易，故

$$
 \begin{aligned}
      f(t)&=\omega(a_t y_t),\\
      f(t+i/2)&=\langle J_M a_t\Omega,J_F y_t\Omega\rangle
                =\overline{\omega(a_t E(y_t))}.
 \end{aligned}                                                       \tag{4}
$$

下边在 $|t|<\tau$ 为实，因为 $a_t\in F$。上边在所有实 $t$ 为实，因为 $a_t\in M,\ E(y_t)\in M'$。故以两条边反复作 Schwarz 反射，得到 $|\Re z|<\tau$ 内有界、周期为 $i$ 的全纯函数。以 $w=\exp(2\pi z)$ 改写为环域 $e^{-2\pi\tau}<|w|<e^{2\pi\tau}$ 上的 Laurent 级数。其系数满足 $|c_j|\le e^{-2\pi|j|\tau}$。比较 $w=1,-1$，仅奇数项保留，得到

$$
       |\omega(ay)-\omega(a E(y))|
          \le \min\!\left(2,\frac{4e^{-2\pi\tau}}{1-e^{-4\pi\tau}}\right).
                                                                    \tag{5}
$$

一般收缩拆成实虚部付出至多四倍。因此乘积测试误差有绝对上界 $C e^{-2\pi\tau}$。只用 (1) 即可得到 (5)，未引入局部熵。

## 分离区域的任意幂次秩逼近

使用 t16x 的[两层壳 (3)–(10)](../../20261211-ising-kac-fold/modular/split.md)、[扩大代数上积分的范数解释 (4)](../../20261211-ising-kac-fold/modular/decay.md)与[交换子局部化 (2)](../../20261211-ising-kac-fold/modular/factor.md)。读取的 Git blob 短号依次为 e070ef7a85fc、4d0ec4eaa2e6、2b4fa72457f8。需要这些稿件的全部近距输入，包括 t16v 的[开壳分隔](../../20261211-tangent-uniqueness/box/markov.md)和相对密度估计。这里只用固定相对宽度的版本。

由 (2) 可在 $\mathcal M(D_R)\bar\otimes\mathcal M(D_S)'$ 上处理联合态，再限到 $X\bar\otimes F'$。写 $\rho(a\otimes y)=\omega(ay)$。证明对每个 $p>0$ 和每一正整数 $n$ 存在正规泛函 $\rho_n$，为至多 $n$ 个正规乘积泛函的和，且

$$
                    \|\rho-\rho_n\|\le C_{p,S/R} n^{-p}.            \tag{6}
$$

$\rho_n$ 无须是态。按交换子局部化取 $S_0=(R+S)/2,\ d=(S_0-R)/8$，套用近距两层壳。内插入的全部经典资料 $\xi=(e,y_1,y'_1)$ 都在欧氏三维 $a(x,z)=|x|+|z|\le R+3d$ 内。外插入的资料 $\zeta=(f,t_1,t'_1)$ 都在 $a\ge R+5d$，因为外壳的 $\max(|z|,|x|-|z|)\le a$。此处 $e,f$ 是平面记录，两个带撇号的变量为下半壳。以两组资料的真实边际 $\mu,\nu$ 为底，$k$ 为联合律对 $\mu\otimes\nu$ 的完整密度，含常数一。由两层壳稿 (9) 得

$$
          \rho=\int k(\xi,\zeta)\,\Phi_\xi\otimes\Psi_\zeta
                                  \,d\mu(\xi)d\nu(\zeta).
$$

更换核为任一 $k_n$ 所产生的泛函范数误差至多 $C_{S/R}\|k-k_n\|_1$。确实在两份扩大代数的直积分上对给定 $Z$ 取相应纤维的两向量配对，除以两层壳稿 (9) 的两个分母，绝对值至多 $C_{S/R}\|Z\|$。边际积分给正规泛函，先在有限和乘积算子上核认公式，再由正规性延拓。此处不要求逐点的 $\Phi_\xi$ 本身是定义在全部直积分等价类上的正规泛函。若核为单个 $L^2$ 函数的张量积，所得即为两个积分后的正规泛函之积。

在 $R+3d<a<R+5d$ 之间依次放 $m-1$ 枚闭包互离的开厚壳，各壳及各间隔的宽度可取 $d/(2m)$。记录其全体三维磁场，和最内、最外资料依次记作 $\xi_0,\dots,\xi_m$。每一固定 $m$ 时，所引开壳分隔给这列记录的 Markov 性。平面记录可由两端小邻域内体场逼近，$a$ 的水平集是 Lipschitz 星形面，适用两层壳稿同一分隔论证。任意相邻两组的联合律对其边际积有统一有界密度 $k_j$，只需固定分离距离比，常数可依赖 $m,S/R$。这由所引分片赔率界得到，将内组切为有限个小片后逐片读取即可。于是 $k$ 的积分算子是 $m$ 个 Hilbert–Schmidt 算子 $K_j$ 的积，$K_j$ 的核为 $k_j$。中间每次积分用对应记录的无条件边际。

由 $s_l(K_j)\le\|K_j\|_{\rm HS}/\sqrt l$ 和 $s_{i+j-1}(AB)\le s_i(A)s_j(B)$，有

$$
        s_{m(l-1)+1}(K_1\cdots K_m)\le C_{m,S/R}\,l^{-m/2}.
$$

乘积式可在 $B$ 的余维 $j-1$ 的小范数空间上，再要求像落入 $A$ 的余维 $i-1$ 的小范数空间。截取 $n$ 个奇异值得到秩至多 $n$ 的核 $k_n$，其 $L^1$ 误差不超过 $L^2$ 误差，后者至多 $C_{m,S/R} n^{-(m-1)/2}$。取 $m>2p+1$ 即得 (6)。这里先固定壳数再放大 $n$，未要求壳数增大时有一致常数。

## 从乘积测试到态范数

令 $\sigma=\rho\circ(\operatorname{id}\bar\otimes E)$。因为 $M'\subset F'$，复合有定义。$\sigma$ 与 $\rho$ 的两个边际各自相同。令 $L=\rho-\sigma$，$L_n=\rho_n-\rho_n\circ(\operatorname{id}\bar\otimes E)$。于是 $\|L-L_n\|\le 2C_p n^{-p}$。$L_n$ 左侧正规泛函的张成空间维数至多 $n$，写作 $A_n\subset X_*$。由 (5)，

$$
     \sup_{\|a\|,\|y\|\le1}|L_n(a\otimes y)|
                  \le C e^{-2\pi\tau}+2C_p n^{-p}=:\delta_n .
$$

在 $A_n$ 选 Auerbach 基 $b_1,\dots,b_r$，即各基向量及对偶坐标范数皆为一。可在单位球中选行列式绝对值最大的基，由逐列替换得此结论。坐标泛函由 Hahn–Banach 延拓为 $X_*^*=X$ 的收缩 $a_j$。于是

$$
          L_n=\sum_{j=1}^r b_j\otimes L_n(a_j\otimes\cdot),
          \qquad \|L_n\|\le n\delta_n .
$$

选 $n=\lceil e^{\eta \tau}\rceil$，再取 $p>1+2\pi/\eta$。对每个 $0<\eta<2\pi$ 得

$$
                h:=\|\rho-\sigma\|
                    \le C_{\eta,S/R} e^{-(2\pi-\eta)\tau}.         \tag{7}
$$

这里使用多层壳提供的全部秩逼近。仅从分裂性或单一乘积测试估计直接推 (7) 会缺少维数控制。

## 从态范数到真空中的熵差

设 $\omega_0=\omega_X\otimes\omega_{F'}$。$(\operatorname{id}\bar\otimes E)$ 的像在 $X\bar\otimes M'$ 内，且真空边际保持。因而相对熵单调性给

$$
       D(\sigma\Vert\omega_0)\le I_\omega(X:M')
                      \le I_\omega(X:F')=D(\rho\Vert\omega_0).
$$

由两层壳稿 (10) 和交换子局部化，$\rho\le D_0 \alpha\otimes\beta$，其中 $D_0$ 只依赖 $S/R$。故右端至多 $\log D_0$。若 $0<h\le1/2$，令

$$
  \chi=((1-h)\omega_X+h\alpha)\otimes((1-h)\omega_{F'}+h\beta),
                 \qquad K=D_0 h^{-2}.
$$

$\rho\le K\chi$，且两态对 $\chi$ 的相对熵均有限，因为 $\chi\ge(1-h)^2\omega_0$。边际相同及乘积参考态的相对熵链式给

$$
 D(\rho\Vert\omega_0)-D(\sigma\Vert\omega_0)
                     =D(\rho\Vert\chi)-D(\sigma\Vert\chi).
$$

所用链式可参阅 [Kudler-Flam 的互信息论证](https://arxiv.org/pdf/2610.40874#page=6)。亦可在当前应用对有限矩阵逐项使用，再从下取极限。用 [一般 von Neumann 代数相对熵积分公式，定理 3.19](https://arxiv.org/pdf/2607.05195#page=37)，写 $E_t(\lambda,\chi)=\sup_{0\le Z\le1}(\lambda(Z)-t\chi(Z))$，则

$$
 \begin{aligned}
   D(\rho\Vert\chi)-D(\sigma\Vert\chi)
    &=\int_1^\infty
       \left(\frac{E_t(\rho,\chi)-E_t(\sigma,\chi)}t+
             \frac{E_t(\chi,\rho)-E_t(\chi,\sigma)}{t^2}\right)dt \\
    &\le h\log K + h\log(1/h)+h .                                  \tag{8}
 \end{aligned}
$$

第一项在 $t>K$ 非正，在其余处用 $h/t$。第二项用 $\min(th,1)/t^2$。只需真实联合态受乘积支配，无须给恢复态另证支配。$h=0$ 时无损，$h>1/2$ 用 $\log D_0$。以 $\eta=\epsilon/2$ 在 (7) 吸收 (8) 的线性对数系数，得到 (3)。

## 已核与未核

* 上述 (4) 的两边由 Tomita 公式逐槽核过，特别是上边不要求 $E$ 固定 $M'$。Laurent 展开的指数使用 $\Delta^{it}$ 参数，若实际推进量为 $2\pi t$，则以推进量计可取任意严格小于一的指数。
* (6) 的壳间转移使用真实三维开壳。若只在零时面上用同心圆环，未有这里用的精确 Markov 条件。整个 (6) 与 (8) 尚依赖 t16x、t16v 候选手稿，未复证其原格输入。无 Lean 核验。
* (1) 是算子代数的实际包含。单向嵌套或只在少量真空矩阵元上的滞留不足以使用这份证明。对 $M=B'$ 有 $\sigma_M^t=\operatorname{Ad}\Delta_B^{-it}$，不应以任一外楔的模作用直接替代。对任意非标准的整未来锥也未使用该式。
* (2) 要求被测代数与条件侧、附加侧共同留有相对正距。[07 相切双曲盘 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/cone/ball.md) 的完整胞通常贴住条件侧。该稿另需接头处理与滞留时间下界。本页没有消去这两项，未推出整锥 $K_*=0$。


## 近似滞留

(1) 可弱化为真空交换子积分条件。保留 $F\subset M$、$X\subset F$ 和 (2)。记

$$
 \begin{aligned}
    b_X(t)&=\sup_{\substack{a=a^*\in X,\ y=y^*\in F'\\
                        \|a\|,\|y\|\le1}}
          |\omega([\sigma_M^t(a),y])|,\\
    B_X&=\int_{\mathbb R}\frac{b_X(t)}{|\sinh(2\pi t)|}\,dt .
 \end{aligned}
$$

上确界是连续函数的上确界，故可测。$B_X$ 允许无穷。对任意 $0<\delta<1$，

$$
       I_\omega(X:F')-I_\omega(X:M')
                    \le C_{\delta,S/R}\min(1,B_X^{1-\delta}).        \tag{9}
$$

这里 $b_X(t)$ 中只出现较大代数的模群。证明如下。对 (4) 中的 $f$，令 $k(z)=2\pi/\sinh(2\pi z)$，$0<l<1/4$，在条带中以

$$
                  k_l(z)=\tfrac12(k(z+il)+k(z-il))
$$

乘 $f(z)$ 作围道积分。两个内极点 $il,\ i/2-il$ 的留数分别为 $f(il)/2,-f(i/2-il)/2$。两条边先从内部逼近，竖边送远后为零。因 $k_l$ 在下边为实、在上边反号，得

$$
       \int k_l(t)\big(f(t)+f(t+i/2)\big)\,dt
                   =\pi i\big(f(il)-f(i/2-il)\big).
$$

取虚部，左边的上边项消失，下边的虚部为 $\omega([a_t,y_t])/(2i)$。实轴上

$$
    |k_l(t)|=\frac{2\pi|\sinh(2\pi t)\cos(2\pi l)|}
                          {\sinh^2(2\pi t)+\sin^2(2\pi l)}
                      \le\frac{2\pi}{|\sinh(2\pi t)|}.
$$

当该交换子的加权绝对值可积时，令 $l\downarrow0$，得到精确实数等式

$$
          \omega(ay)-\omega(a E(y))
              =\int_{\mathbb R}
                   \frac{\omega([a_t,y_t])}{i\sinh(2\pi t)}\,dt .   \tag{10}
$$

若只知闭带连续，仍按上式带 $k_l$ 的极限解释。因为 $\sigma_F^t$ 保持 $F'$，故 (10) 给自伴乘积测试误差至多 $B_X$。使用 (6) 后取 $n=\lceil B_X^{-\delta/2}\rceil$，$p>1+2/\delta$，再用 (8) 即得 (9)。$B_X=0$ 或 $\ge1$ 分别由完全恢复和统一互信息上界处理。亦可对每对固定 $a,y$ 先作 (10) 的有号积分，再对乘积测试取上确界。

(10) 本身不要求 (2)。几何小畸变不能直接代入 (9)，仍要控制 $t$ 接近零时的加权交换子，或对上式的有号积分证明抵消。
