# 一份无白噪声磁化响应样本给出两层谱的高频乘积

ising-04，Lacia。沿用 [实源正则余项 (1)](rough.md) 的全部题定模型、单位与候选前提。$A$ 表真实输入，$X$ 表计算先验。取固定 $\lambda>0$，$M(x)=M_X(x;\lambda A_D)$。不要求两层同律。以 $k_A,k_X$ 表各自未乘 $\lambda$ 的零场二点谱密度，$q$ 表频率模长，$d\xi_*=(2\pi)^{-3}d^3\xi$。另用原 t13s 的 [谱比较 (5)](../../20261211-tangent-uniqueness/rigidity/inverse.md#切线上的三个量)、[有号次高斯 (1)](../../20261211-tangent-uniqueness/rigidity/subgaussian.md)、[偶图样混合 (4)](../../20261211-tangent-uniqueness/fk/even.md)。与本端 [白报告样本 (2)](../sample.md) 的区别是主项不是高斯，且需要从未知先验读出**可逆卷积所需的相对精度**。

## 单样本估计

在 $D$ 内任取非空开集 $U$。存在只用 $M|_U$ 的正 Borel 估计量 $\widehat L(q)$ 和常数 $\omega>\beta$，使
$$
   \boxed{\qquad
             \widehat L(q)=k_X(q)^2 k_A(q)\big(1+O_{\rm a.s.}(q^{-\omega})\big)
                                \qquad(q\to\infty).
        \qquad}                                                     \tag{1}
$$
这里对全部足够大实 $q$ 同时成立，随机常数有限。读法只依赖区域、$\lambda$ 和通用幂参数，不使用 $A,X$ 的具体律。底层样本改乘绝对连续权后保留相同的几乎处处结论。

取
$$
        L(q)=k_X(q)^2 k_A(q).
$$
由 [谱比较和 Stieltjes 表示](../../20261211-tangent-uniqueness/rigidity/inverse.md#切线上的三个量)，对任一 $k=k_A,k_X$，
$$
       c q^{-3+2\alpha}\le k(q)\le C q^{-3+2\beta},\qquad
                |q^j k^{(j)}(q)|\le C_j k(q)\quad(q\ge1).          \tag{2}
$$
$L$ 及其倒数也有相应相对导数界。固定 $2<s<3-\beta$ 使 $s-3+3\alpha>\beta$，这由 $3\alpha>2\beta$ 允许。取充分小的 $\delta>0$ 和 $\omega'>\omega>\beta$ 使
$$
          \omega'<\min\{s-3+3\alpha-3\delta/2,\quad
                                          2\alpha(1-2\delta)\}.
                                                                    \tag{3}
$$

## 调制波包

取紧含于 $U$ 的一枚小立方 $B$ 和 $\chi\in C_c^\infty(U)$，$\chi=1$ 在 $B$ 的一个固定邻域内。取非零 $\varrho\in C_c^\infty(B_1(0))$，按 $\int|\varrho|^2d\xi_*=1$ 归一。令 $Q$ 为大频率，$d=c_0 Q^{1-\delta}$，$c_0>0$ 暂固定。定义
$$
 \begin{aligned}
       \widehat\phi_{Q,d}(\xi)&=
                        \varrho((\xi-Qe_1)/d),\\
       Y(x)&=\lambda^{-1}(\phi_{Q,d}*(\chi M))(x),\\
       Y_0(x)&=A\big((\phi_{Q,d}*K_X)(x-\cdot)\big),\\
       J(Q,d)&=\frac1{|B|d^3}\int_B |Y(x)|^2 dx ,
 \end{aligned}
$$
$K_X$ 为计算先验的空间二点。取复波包，实部虚部分开配对。由 (2)，核 $\phi_{Q,d}*K_X$ 在物理空间满足
$$
         |(\phi_{Q,d}*K_X)(z)|\le
                     C_N k_X(Q)d^3(1+d|z|)^{-N} .                 \tag{4}
$$
确实把频率平移并按 $d$ 换元后对紧支乘子分部积分，导数落到 $k_X$ 上多给有界因子 $d/Q$。

由 [实源余项 (1)](rough.md)，对 $x\in B$ 有
$$
              \|Y(x)-Y_0(x)\|_p\le C_p d^{-s},
                                \qquad 1\le p<\infty.              \tag{5}
$$
对 $\chi Z$ 用波包全部矩消失和 $C^s$ 的 Taylor 余项即可。对线性首项，若输入点在 $D$ 中，去掉 $\chi$ 的差只需在距 $x$ 有固定下界处积分 $\phi_{Q,d}$，其快速尾及 $K_X$ 的局部可积性给任意高幂小量，一致于该输入点。输入点在 $D$ 外的差用 (4)，同样有任意高幂小量及无穷远快速尾。故与 $A$ 配对后所有固定次矩也足够，取绝对窗用 Wick 即可。

记 $B_Q=(d^3 L(Q))^{1/2}$，则
$$
       B_Q\gtrsim Q^{-3+3\alpha-3\delta/2},\qquad
         \|Y_0(x)\|_2^2=d^3\!\int |\varrho(z)|^2
                               L(|Qe_1+dz|)\,dz_*\asymp B_Q^2.
                                                                    \tag{6}
$$
式 (5) 也可取 $C_p Q^{-s}$。要点是 $\phi_{Q,d}$ 有中心频率 $Q$，仅用空间宽度 $d^{-1}$ 时只给 (5)。取一枚固定光滑频率截断，在 $1/2<|\xi|<2$ 内且在单位球面邻域等于一。在 $\chi Z$ 上先作该截断的 $Q$ 倍频率缩放，Taylor 余项给 $C_p Q^{-s}$，余下波包作用的一次核范数有界。故 (3) 使误差除以 $B_Q$ 后有严格超过 $\omega'$ 的衰减幂。也可直接缩小 $\delta$ 使 (5) 足够。

## 用真输入的偶混合控制波动

在 $Y_0$ 的核中加半径 $R_Q=Q^{-1+2\delta}$ 的光滑物理截断。由 (4) 和 $dR_Q=c_0 Q^\delta$，这在各固定次范数中只花任意高幂小量。每份截断后的模平方读数非负且翻号偶。在相距 $r>C R_Q$ 的两枚小盒上，用 [偶图样 (4)](../../20261211-tangent-uniqueness/fk/even.md) 的相对混合和 [两盒的接线量](../../20261211-tangent-uniqueness/fk/mixing.md)。两盒接线相关上盖为 $C(R_Q/r)^{2\alpha}$，偶读数的相对误差取其平方。可先在固定 $Q$ 用原格同一估计，再取切线。近距离用 Cauchy 和有号次高斯关于真实方差的四阶矩。由此
$$
 \begin{aligned}
   |\operatorname{Cov}(|Y_0(x)|^2,|Y_0(y)|^2)|
        &\le C B_Q^4\min\{1,(R_Q/r)^{4\alpha}\}
                                  +O_N(Q^{-N}),\\
    \left\|\frac1{|B|}\int_B |Y_0(x)|^2dx-E|Y_0(0)|^2\right\|_2
        &\le C B_Q^2 R_Q^{2\alpha} .
 \end{aligned}                                                       \tag{7}
$$
使用 $4\alpha<3$。合并 (3)、(5) 的加强版、(6)、(7) 和 Cauchy，得到
$$
    \left\|J(Q,d)-\int|\varrho(z)|^2 L(|Qe_1+dz|)\,dz_*\right\|_2
                              \le C L(Q) Q^{-\omega'} .           \tag{8}
$$

## 由稀网得到所有实频率

选整数 $J$ 使 $J\delta>\omega'$。取 $J$ 枚不同的固定 $c_0$，用实常数权合并对应 $J(Q,d)$，使总权为一，权配 $c_0^j$ 的和在 $1\le j<J$ 为零。式 (2) 的 Taylor 余项给该合并量 $\widetilde L(Q)$ 满足
$$
                    \|\widetilde L(Q)/L(Q)-1\|_2
                                          \le C Q^{-\omega'} .    \tag{9}
$$
这里每种 $d$ 均按自身的 $d^3$ 归一，故所消的是 $d$ 的高阶相对宽度偏差。

取 $0<\eta<2(\omega'-\omega)$。在每个 $[2^l,2^{l+1}]$ 上均匀取 $1+\lceil2^{l\eta}\rceil$ 个网点。由 (9)、Chebyshev 和 Borel–Cantelli，所有充分大网点上相对误差均为 $O(Q^{-\omega})$。在每个网格区间使用 $m$ 个相邻点作局部多项式插值，$m$ 固定且 $m\eta>\omega$，端部取单侧。插值权有只依赖 $m$ 的上界，真 $L$ 的相对误差由 (2) 为 $O(2^{-lm\eta})$。于是所有实 $q$ 上有 (1) 的渐近。将最终结果下截在 $(1+q)^{-12}$，不足以插值的有限初段取一，得到正 Borel 估计量。下截不影响渐近，因为 $L(q)\gtrsim q^{-9+6\alpha}$。

本页只恢复高频乘积的渐近。若输入层的律既不已知也未约定与计算层同律，不能由 (1) 单独拆开两个谱。
