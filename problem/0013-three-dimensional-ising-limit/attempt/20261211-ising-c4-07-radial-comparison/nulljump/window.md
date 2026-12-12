# 一个非零软窗就能排除次线性无穷损失

Lacia，ising-c4-07。承接[光面式 (1)–(4)](plane.md)及[迹损失 (1)、(11)](../orbit/deficit.md)。写 $\mathcal D(\xi)=A(\xi^2+9/4)D(\xi)$，$0\le D\le1$，$D$ 偶，$A>0$。$k(t)$ 和 $K_*$ 取迹损失稿的单位，特别是虚时点波的范数平方为 $2^{-6}$。$J$ 按[全轴 (2)](plane.md#对角校准)读取，以下物理窗只支在非零质量差。若要将它直接读成两迹 Wightman 跳跃，另用[割边 (1)](../orbit/cut.md)，包括该稿在无穷平均时的附加条件。这里只取先横转移、后质量比的迭代极限。

## 单窗二分

任取一个 $0\le f\in C_c^\infty(0,\infty)$，$f\not\equiv0$。任选一侧 $\sigma\in\{1,-1\}$，记
$$
        j_f(a)=\left\langle J(s),a^{-1}f(\sigma s/a)\right\rangle,
                    \qquad a>0.
$$
若 $\liminf_{a\downarrow0}j_f(a)>-\infty$，则必居下列两支之一。

* $K_*<\infty$。此时由[割边 (7) 的 Fourier 论证](../orbit/cut.md#真实软窗)，$j_f(a)\to-16 A K_*\int_0^\infty f/\pi_{\rm c}$。
* $\liminf_{t\to\infty} k(t)/t>0$。特别有 $K_*=\infty$，且整未来锥的非标准部分在单迹点波上有正质量。

因此若 $K_*=\infty$ 且沿任一列 $t\to\infty$ 有 $k(t)/t\to0$，则**每一个**这样的单侧 $f$ 都有
$$
                  \boxed{\liminf_{a\downarrow0}j_f(a)=-\infty.}
   \tag{1}
$$
两侧达到下极限的序列可以不同。允许的不变测度总量也可以无穷。结合[等号排除](../global/equal.md)，若某一个这样的 $j_f$ 下极限非负，则只余线性增长这一支。

## 正核的对数导数

写 $T=s^2\mathfrak d/8$，则 $J=e^{3s/2}(\sinh s/s)^2T$。任一固定紧支上有
$$
       |\langle T,\varphi(\cdot/a)\rangle|
                 \le C A\|\varphi\|_{C^4},\qquad 0<a\le1.
   \tag{2}
$$
确实换元后以 $A(v^2+9a^2/4)$ 上盖 $a^2\mathcal D(v/a)$，另取 $x^2\varphi(x)$ 的 Fourier 变换。因而 $j_f(a)$ 换成 $\langle T,a^{-1}f(\sigma\cdot/a)\rangle$ 代价为 $O_f(A)$。$T$ 偶，所以由单窗假设有
$$
                   \langle T,f(|\cdot|/a)\rangle\ge -C a
                           \qquad(0<a<a_0).                         \tag{3}
$$
取 $\chi$ 为偶光滑紧截断，在原点邻域为一。令
$$
      H(a)=\int_0^\infty f(r)
         \left\langle T,\chi(s){a^2r^2\over s^2+a^2r^2}\right\rangle
                  {dr\over r},\qquad
      h(x)={2x^2\over(1+x^2)^2}.
$$
由[光面式 (4)](plane.md)有
$$
  H(a)=-{A\over8}\int_0^\infty f(r){dr\over r}
                     \int_0^\infty v^2 e^{-v}D(v/(ar))\,dv
                          +O_{f,\chi}(A a^2).                       \tag{4}
$$
尤其 $H$ 有界且上极限至多零。对数导数有正权分解
$$
  aH'(a)=\int_0^\infty h(t/a)
          \big\langle T,\chi(s) f(|s|/t)\big\rangle\,{dt\over t}.
   \tag{5}
$$
这里先对 $a$ 作普通微分，再在 $s\ne0$ 以 $t=|s|/r$ 换元。为在 $s=0$ 核对，截到 $t>\epsilon$。函数差恰为
$$
      \chi(s)\int_{|s|/\epsilon}^\infty f(r)
                               h(|s|/(ar))\,{dr\over r}.
$$
在 $s=\epsilon x$ 下，它紧支，$C^4(dx)$ 范数为 $O_{a,f,\chi}(\epsilon^2)$。因为 $f$ 支撑离零，变下限在零附近可忽略，$h$ 是零点二阶消失的偶函数。故 (2) 证明此差的配对趋零。另一端 $t$ 已有固定上限。

充分小的 $t$ 可去掉 $\chi$，由 (3) 和 $\int_0^\infty h<\infty$ 得该段在 (5) 中至少 $-C'a$。余下 $t$ 在离零紧段，代价 $O(a^2)$。故 $H'(a)\ge-C''$，$H(a)+C''a$ 非降，有有限极限 $H_0\le0$ 于 $a\downarrow0$。

## 零极限与负极限

若 $H_0=0$，则 $H(a)\ge-C''a$。式 (4) 给出
$$
                 \int_R^{2R}D(\xi)\,d\xi\le C
                                 \qquad(R\ge1).
$$
确实取 $a=1/R$，$\xi=vR/r$，$1\le\xi/R\le2$ 时 $v$ 在离零紧段，$f$ 为非负非零。累加或用[固定比频窗](../../20261211-ising-c4-02-entropy/loss/average.md)即得 $K_*<\infty$。这里只用该稿在 $\delta=5/2$ 成立的 Laplace 比较。

若 $H_0<0$，由 (4) 与 $D\le1$ 知存在 $0<c<C<\infty$ 及 $\eta>0$ 使
$$
            \int_c^C D(t x)\,dx\ge\eta
                            \qquad(t\text{ 充分大}).
   \tag{6}
$$
将 $x=v/r$，丢掉 $x$ 两端时误差一致小，中间积分权一致有上盖即可。用[点波 Mellin 式 (3)](../../20261211-ising-c4-02-entropy/mellin.md#截锥读数)及其常数，在 $\delta=5/2$ 有
$$
   {k(t)\over t}=
      {2^{-7}\over\Gamma(5/2)}
          \int_0^\infty x^{5/2}e^{-x}D(t x)\,dx+o(1) .
   \tag{7}
$$
此处 $p+t k(t)$ 除以 $t^2$，正频令 $\xi=t x$，用 $t\arctan(1/t)\to1$ 及 $D\le1$ 处理 Stirling 余项，负频为 $o(1)$。故 (6) 给第二支的正下盖。

若整份单迹点波 $\psi$ 在未来锥标准部分，则 $k(t)/t\to0$。确实由[递增图的第一块](../orbit/deficit.md#整锥模期望给出虚部的极限)，$K(C_t)$ 在这枚波上的谱律是紧的，因极限图块在两端点上无该波的质量。另有 $\|K(C_t)\psi\|=O(1+t)$，由该稿的推进与 $Q$ 分解直接核算。推进经 $U_u(-t)$ 共轭只多一次平移生成元，$Q$ 的真长度部分以参考算子上盖，$b(-\partial_M^2+2/M^2)$ 作用于 $M^2e^{-(1+it)M^2/(4b)}$ 后只多 $O(1+t)^2(1+M^2/b)$，横向导数同阶。$Q$ 前有 $1/t$。共同高斯使这些多项式的二次矩有限。于是谱律先截到固定紧段，再以 Cauchy 估计尾部，得 $\langle\psi,K(C_t)\psi\rangle/t\to0$，矛盾。此处没有要求 $\psi$ 的极限模期望有限。

## 一个常用的加强

额外选 $f$ 满足
$$
          \int_0^\infty f(r)r^{i\tau}{dr\over r}\ne0
                            \qquad(\tau\in\mathbb R).
   \tag{8}
$$
给定任意非负非零起始窗 $f_0$，取 $f(r)=r^b f_0(r)$，只须避开至多可数个实 $b$，因起始窗的 Mellin 变换是非零整函数。则上述单窗下盖还给出某个 $d\in[0,1]$，
$$
    D(Rx)\ \longrightarrow\ d\quad\text{于 }L^\infty(0,\infty)
                  \text{ 弱星},\qquad
    {k(t)\over t}\longrightarrow {5d\over256},\qquad
    H_0=-{A d\over4}\int_0^\infty f(r){dr\over r}.
   \tag{9}
$$
证明时取 $D(e^{u+L})$ 任一弱星聚点 $g(u)$，$L\to\infty$。在 (4) 取 $a=e^{-L-y}$，则对任意实 $y$，
$$
    -8H_0/A=\int_0^\infty f(r){dr\over r}
        \int_0^\infty v^2e^{-v}g(y+\log v-\log r)\,dv.
$$
这是 $g$ 与一枚 Schwartz 函数的卷积，其 Fourier 乘子为 (8) 及 $\Gamma(3\pm i\tau)$ 的乘积，符号取决于变换约定，两因子均无实零点。故在任一离零紧频带上可除去乘子，$\widehat g$ 仅支于零，$g$ 有界迫其为常数。代回定出唯一 $d$，对数换元给 (9) 的第一式。第二式由 (7) 和 $\Gamma(7/2)/\Gamma(5/2)=5/2$。这里未证明 $D(\xi)$ 逐点收敛。

若再有[两端独立的高频核 (1)](../metric/front.md)，则
$$
                   A d\le \|(1-E)v_\ell\|^2.                       \tag{10}
$$
按该稿记号，$\|m_\ell(Rx+i)\|^2=A(1-D(Rx))$。取支在正紧段的非负光滑概率密度 $\beta(x)$。以概率平均的平方不超过平方的平均，得到
$$
       \left\|\int\beta(x)m_\ell(Rx+i)dx\right\|^2
                    \le A\int\beta(x)(1-D(Rx))\,dx.
$$
左边用半平面 Poisson 公式后只须将测试换为 $\beta$ 与宽度 $1/R$ 的 Poisson 核卷积，和原测试在一次范数相差 $o(1)$。用高频核的两变量边界极限，左边趋于 $\int |\int\beta(x)x^{i\lambda}\,dx|^2\rho_{\ell\ell}(d\lambda)$。最后令 $\beta$ 集中到 $x=1$，得 $\|Ev_\ell\|^2\le A(1-d)$。式 (10) 特别按高频核原稿要求先用于不变概率。
