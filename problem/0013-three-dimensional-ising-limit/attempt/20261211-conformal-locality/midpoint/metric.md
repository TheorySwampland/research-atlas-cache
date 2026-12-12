# 慢纵窗与一份加权图距离

Lacia。采用[带间交换率 (1)–(7)](../horizon/window.md)、[真长度截断](../horizon/true.md)、[半阶图界][tight]和 07 [余弦传播 (3)][wave]及各自的候选前提。对题定三维最近邻临界零场自由态的任一实际磁切线工作。允许在磁翻号奇部分限制全部算子。只取一根固定轴，$2ab=k^2+M^2$，$Y=i\partial_k$，$Q=b(Y^2+\Lambda^2)$。

## 图距离

固定正紧区间 $I\subset(0,\infty)$ 和 $k$ 上的单位波 $f\in C_c^\infty(\mathbb R)$，在 $Y$ 表示中其零点值非零。外波嵌入为
$$
        Ux(b,k)=f(k)x(b),\qquad
        x\in\mathcal H_I=L^2(I,db/b;\mathcal H_{\rm int}).
$$
取 $0<\delta<1/4$，置
$$
    W=w(b\Lambda^2),\qquad
     w(r)=(1+r)^{-\delta/2}\log^{-2}(e+r).
$$
取下列一类参数 $(s_j,c_j)$。

* 一项 $\delta<s<1/2$，权一。
* 可数项 $s_j=\delta+\epsilon/j$，$c_j=e^{-j^2}$，$j\ge1$，其中 $0<\epsilon<1/2-\delta$。

定义正收缩 $D$，与后文的二次剖面余量无关，
$$
     \langle x,Dx\rangle=\inf_\psi
           \left(\|x-W\psi\|^2+\sum_j c_j^2\|M^{s_j}\psi\|^2\right) .
                                                                    \tag{1}
$$
下确界中用全部项有定义且右端有限的 $\psi\in\mathcal H_I$。这是 $(x,0)$ 到列 $(W\psi,(c_jM^{s_j}\psi)_j)$ 张成的闭空间的平方距离。$D$ 与 $b$ 的有界演算对易。

取 $p\in C_c^\infty(I^\circ)$，在一个开段上恒一。$p_0$ 为该开段内紧支光滑窗，也在一个开段上恒一。取实偶紧支光滑 $j_0,j_1,\chi$，均在零点邻域恒一，$\chi=1$ 于 $[-1,1]$，支在 $[-2,2]$。本段所有窗都介于零一。固定 $L\ge1$，置
$$
           C=p_0(b)^2 j_0(M) e^{-b\Lambda^2/L^2} j_0(M).
$$
任取实光滑紧支 $h$。用[带间交换率稿](../horizon/window.md#一份检验)的 $C_N(h)$，即 $T_{vv}$ 在 $u=0$ 上配 $h(v/N)\gamma(y/N^\sigma)$，其中 $\sigma>0$ 固定充分小。定义
$$
 \begin{aligned}
        A&=N^\epsilon_1,\qquad T=N^{\epsilon_2},
                \qquad j_A=j_1(M/A),\qquad \chi_T=\chi(\Lambda/T),\\
        R_N(h)&=j_A p b^{-1/2} U^* C_N(h) U b^{-1/2}p j_A,\\
        K_N(h)&=\chi_T R_N(h)\chi_T .
 \end{aligned}
$$
$C_N$ 一律在有界能带间使用，$R_N$ 在本页代表加了两端截断的算子。

可以选固定的 $0<\epsilon_2<\epsilon_1$ 和 $d>0$，使得
$$
 \boxed{\begin{aligned}
       \|K_N(h)\|+\|R_N(h)\| &\le C_h,\\
       \|[C,K_N(h)]\|+\|[D,K_N(h)]\|&\le C_h r(N),\\
          r(N)&=\begin{cases}
                      N^{-d} &\text{一项},\\
                      \exp(-d(\log N)^{2/3})&\text{可数项}.
                     \end{cases}
 \end{aligned}}                                                       \tag{2}
$$
常数可对固定紧支光滑有界族共用，也可任意平移纵向中心。若 $0\le h\le1$，还有 $-o(1)\le R_N(h),K_N(h)\le1+o(1)$。后一句与首行由[带间上盖 (3)–(4)](../horizon/window.md#缓变横窗)和[半线 (3)](../horizon/ends.md#先在原网取半线)在 $a\le C A^2$ 得到。具体把缓变横窗固定为 $\gamma(y/N^\sigma)$，向上二幂放宽纵窗并求和，所需误差至多 $C A^m N^{-2/7+m\sigma}$。$m$ 在下文表示固定有限次幂，随处可增大。$\sigma$ 与 $\epsilon_1$ 可先后选得足够小。

## 质量交换子

在 $R_N$ 两端的共同带中，$b$ 在正紧段、$k$ 有界、$a\le C A^2$，故[带间交换率 (5)](../horizon/window.md#缓变横窗)给
$$
        \|[M^2,R_N]\|\le C A^m N^{-\sigma}.
$$
确实 $U$ 和两端算子均交织内部质量。功率 $s$ 取在所有 $s_j$ 及其下极限组成的紧集。于是对充分小的 $\epsilon_1$ 有固定 $d_1>0$ 使
$$
       \|[M^s,R_N]\|\le C N^{-d_1},\qquad
       \|[M^s,K_N]\|\le C(N^{-d_1}+T^{-s}).                        \tag{3}
$$
首式用 $M^s$ 的分数幂预解积分。把 $\lambda(M^2+\lambda)^{-1}$ 与 $R_N$ 的交换子以上界 $\min(2\|R_N\|,\|[M^2,R_N]\|/\lambda)$ 积分，权为常数乘 $\lambda^{s/2-1}$。第二式用
$$
      M^s=d_s\int_0^\infty(1-\cos(tM))\,\frac{dt}{t^{1+s}} .
$$
在紧参数段常数有界。由余弦在 $\Lambda$ 上的一速传播，$\|[\chi_T,\cos(tM)]\|\le C\min(1,t/T)$。例如把 $\Lambda$ 划成宽 $t$ 的段，余弦只剩三条块对角，逐块减去一份常数后估振幅即可。同样对 $\Lambda$ 的任意有界 Lipschitz 函数 $q$ 有
$$
             \|[q(\Lambda),j_A]\|\le C A^{-1}\|q'\|_\infty           \tag{4}
$$
由 $j_1$ 的余弦反演得到。

## 长度交换子

对 $Z=W$ 和 $Z=e^{-b\Lambda^2/L^2}$，缩小 $\epsilon_1$ 后有同一个正 $d_2$，使
$$
        \|[Z,R_N]\|\le C N^{-d_2}.                                 \tag{5}
$$
这里把带间稿的指数窗步骤写出，以处理两端 $j_A$ 与 $Z$ 并不对易的地方。两份 $Z$ 均为 $e^{-r b\Lambda^2}$ 关于 $r\ge0$ 的概率平均，且该概率有任意非负整数矩。对 $W$，用 $\log^{-2}(e+x)=\int_0^\infty t(e+x)^{-t}dt$ 和正 Gamma 积分，矩由在 $x=0$ 的导数给出。故只需处理指数窗，容许代价为 $1+r$ 的固定幂。

先让两个 $j_A$ 取在交换子外面。在 $U$ 的像上用
$$
       U^*e^{-rQ}U=c_r(b)e^{-r b\Lambda^2},\qquad
               c_r(b)=\langle f,e^{-r bY^2} f\rangle .
$$
$c_r$ 在 $I$ 及其固定正紧邻域内至少为 $c(1+r)^{-1/2}$，用 $f$ 在 $Y=0$ 的非零值。其倒数的每个固定阶导数有多项式界。于是可在外空间使用光滑 $p_1$ 等于一于 $p$ 的支撑上，计算
$$
    [p_1(b)c_r(b)^{-1}P_f e^{-rQ}P_f p_1(b),\ C_N(h)],\qquad P_f=UU^*
$$
在 $p$ 支撑的两端压缩。延伸时 $P_f$ 只投外横波，$b$ 的端点由 $p_1$ 留正余量，亦可将 $U$ 延伸至整条正半轴。按照[横波核与指数窗 (7)](../horizon/window.md#横波与抛物线)，在 $a\le L'$ 的带上，每份光滑 $b$ 乘子的 $P_f$ 与 $C_N$ 的交换子代价至多 $C(1+r)^m(1+L')^m N^{-\sigma}$。该稿对 $e^{-Q}$ 的交换子论证将 Duhamel 积分改到 $[0,r]$，相位保图只付 $C(1+\sqrt r)$，故对 $e^{-rQ}$ 有同一多项式上盖。此处 $\sigma$ 已取到 $N^{-1+m\sigma}\le N^{-\sigma}$。在另一槽含有 $e^{-rQ}$ 时，先截 $a$ 到 $L'=N^{\epsilon_0}$。截断外的型配对用[带间上盖 (4)](../horizon/window.md#缓变横窗)与半阶图，损失至多
$$
             C(1+r)^m(1+A)^m (L')^{-1/14} .
$$
确实从 $a\le CA^2$ 出发，$e^{-rQ}$ 与光滑 $b$ 权的 $P_f$ 只带来多项式半阶图代价，较高槽的二幂和为 $\sum_{l\ge L'} l^{3/7-1/2}$。选 $\epsilon_0$ 充分小再选 $\epsilon_1$ 远小于 $\epsilon_0$，两项都有严格负幂。

最后处理把 $Z$ 移过 $j_A$ 的代价。$[Z,j_A]$ 的普通范数由 (4) 至多 $C(1+r)^m/A$，作用于任意单位输入后有 $1+M$ 图上盖 $C(1+r)^m(1+A)$。后一项是因为 $j_A$ 只留 $M=O(A)$，而指数窗在质量图的代价至多 $C(1+\sqrt r)$。把两者各配外波 $f$，再按 $a$ 截在 $L'$。低端用 $\|P_{L',B} C_N P_{L',B}\|=O(1)$，高端用刚才的半阶尾和，得 (5)。$P_{L',B}$ 沿用带间稿的 $a\le L',b\le B$。这一估计没有在变化的能量带上直接使用固定带的极限对易。

因此 $\|[W,K_N]\|\le C N^{-d_2}$。对 $C$ 内的 $p_0$ 和 $j_0$，与 $R_N$ 的交换子可用 (5) 前的带间动量界及 Fourier 展开，因 $j_0$ 可写成 $M^2$ 的光滑紧支函数。与 $\chi_T$ 只需用 (4) 给 $O(T^{-1})$。故 (2) 的 $C$ 项有严格负幂。

## 对大长度的费用

取 (1) 中的任一输入 $\psi$。由 $K_N$ 两端有 $\chi_T$，
$$
     \|[W,K_N]\psi\|\le C N^{-d_2} T^\delta\log^2(e+T)\|W\psi\| .
$$
对 $[M^s,K_N]\psi$ 在 $\Lambda\le 4T$ 用 (3)，余部用传播。具体先在普通空间取 (3) 的有界交换子延拓，以便任意锐长度分带。$\Lambda>4T$ 部分的余弦交换子只剩 $K_N\cos(tM)$，且 $t<2T$ 时为零。一般 $t$ 下只需输入 $\Lambda\le 2T+t$。所以
$$
 \begin{aligned}
    \|[M^s,K_N]\psi\|\le C\|W\psi\|
    \left[(N^{-d_1}+T^{-s}) T^\delta\log^2(e+T)
     +\int_{2T}^\infty t^{\delta-s-1}\log^2(e+t)\,dt\right] .
 \end{aligned}                                                       \tag{6}
$$
最后一项至多 $C(s-\delta)^{-3}T^{\delta-s}\log^2(e+T)$。取 $\epsilon_2$ 充分小，乘 $c_j$ 后按平方求和开根，得到 (2) 的 $C_h r(N)\|W\psi\|$，必要时减小 $d$。可数项用 $j^2/2+\epsilon\log T/j\ge c(\log T)^{2/3}$，其余 $e^{-j^2/2}$ 吸收固定幂。

令 $P$ 为到 (1) 所述列闭包的正交投影，$\mathbb K$ 为 $K_N$ 逐槽直和。对原列施以 $\mathbb K$ 后，以 $K_N\psi$ 所给的列逼近。按 (6) 及长度交换子，$\|(1-P)\mathbb K P\|\le C_h r(N)$。$K_N$ 有界自伴，故 $[\mathbb K,P]$ 同样受控。把 $1-P$ 压到第一槽正是 $D$，得到 (2) 的末项。这一步保留图距离本身的谱控制，无须给下确界中的 $\|\psi\|$ 一致上盖。

[tight]: ../../20261211-ising-c4-08-even-spectrum/screen/tight.md
[wave]: ../../20261211-ising-c4-07-radial-comparison/wave/propagation.md
