# 一个固定频带的对数下界

Lacia，ising-c2-08。采用 07 [虚度比 (1)、(5)](../../20261211-ising-c4-07-radial-comparison/pole/ratio.md)、t16x [参数带 (1)–(2)](../../20261211-ising-kac-fold/generator/lens.md)、02 [系数 (1)–(3)](../../20261211-ising-c4-02-entropy/front/coefficient.md)和[固定剪切 (2)](scatter.md)的候选前提。三维最近邻、单位耦合、精确临界、零场、无限自由态。取实际切线 $X$，$K_X(1)=1$。以下 $c_j$ 用 02 的编号，$j\ge1$。与 t16w [红外检验 (1)–(4)](../../20261211-conformal-locality/light/residue.md)相比，只需测试一枚固定频窗的磁压缩，允许一份对数损失。另有一份同一条件概率的集中结论。

## 结论

令 $I\Subset(0,\infty)$ 为非退化闭区间，$w\in C_c^\infty(I^\circ)$ 为实函数，$\int w=1$。用内部位置 $x$、磁嵌入 $J$ 及输出质量 $M$，置
$$
 \begin{gathered}
     g(x)=\int w(q)\cos(qx)dq,\quad G=\mu(g),\quad P_{\rm m}=JJ^*,\\
     h_X(t)^2=K_X(1/t)/t,\qquad L=\log(1/t),\qquad
     V_t=J[(1+m^2/t^2)^{-1}],\qquad X^{[q]}=\sigma_{-\log q}X .
 \end{gathered}
$$
假设
$$
                c_j(X^{[q]})=1\qquad (j\ge1,\ q\in I).               \tag{H}
$$
则有只依赖 $I,w$ 与共同上游常数的 $D<\infty,\ c>0$，使
$$
 \boxed{\begin{aligned}
   \|\mathbf1_{M\le D}P_{\rm m}G V_t\|
                       &\ge c\,\frac{h_X(t)^2}{h_X(1/L)},\\
   \frac{h_X(1/L)^2}{h_X(t)^4}
            \langle V_t,|G| V_t\rangle &\longrightarrow+\infty .
 \end{aligned}}                                                      \tag{1}
$$
第一行对充分小 $t>0$ 成立，第二行亦可用 $\mu(|g|)$。两行对所有满足 (H) 的切线一致。第一行仅取磁子空间内一个固定输出带。若沿一列该行左侧为右侧的 $o(1)$ 倍，或者第二行读数有界，就在 $I$ 内检出某个固定阶的非单位系数。这里没有从某一阶的局部等号推出全部阶等号。

## 共同复圆盘

固定 $Q>\sup I$，写 $y=Q^2/(Q^2+m^2)$。在 $|z|$ 小时
$$
 \frac{1}{1-z+m^2/Q^2}
    =\sum_{j\ge0} z^j y^{j+1}
    =\frac{Q^2}{q^2}
      \left((1-z)\frac{Q^2}{q^2}+\frac{m^2}{q^2}\right)^{-1}.
$$
右端的虚度比以 $Q^2/q^2>1$ 为中心，在 $q\in I$ 时落在 07 的共同开集内，故可固定一枚半径 $r\in(0,1)$ 的闭 $z$ 盘。按 t16x 参数带，(H) 使所有 $q\in I$ 在右端读出的系数为 $1/(1-z)$，因为在虚度比一附近的全部 Taylor 系数已指定，沿实射线作全纯唯一延拓即可。以 $l$ 为输出质量阈值，取 $\epsilon>0$ 充分小，07 的 (5) 在频率一先取 $X^{[q]}$、相对阈值 $l/q$，换回后对 $q$ 积分、再用 Cauchy 公式得
$$
    \|\mathbf1_{M\le l}(G J[y^j]-\Phi)\|
           \le C r^{-j} h_X(l)l^\epsilon,\qquad
                      0<l\le1,\quad j\ge1 .                          \tag{2}
$$
$\Phi=J1$ 只在有界质量带理解。若 $l/q$ 超出所用小量段，用普通范数放宽常数即可。

取内积时有
$$
   \big|\langle V_t,G J[y^j]\rangle-b_X(t)\big|
        \le C r^{-j} h_X(t)^2 t^\epsilon,\qquad
   b_X(t)=\int(1+m^2/t^2)^{-1}d\rho_X(m)\asymp h_X(t)^2 .             \tag{3}
$$
这是把 (2) 用在 $M\le t$ 和 $M\asymp2^it$ 上。后者在 $V_t$ 侧有 $C2^{-2i}h_X(2^it)$ 的范数，取 $\epsilon<2-2\delta_+$ 即可求和，其中 $\delta_+<1/4$ 为 $h_X$ 的共同滑动上幂。$l\ge1$ 的累计误差用 $\|J[y^j]\|\le\|J[y]\|$ 和磁谱上盖。$b_X$ 也是 02 系数稿的 $L_{X,1}$，这里不与复参数带的全纯函数混用。

## 质量宽度为对数的倒数

写 $\theta=2\arctan(m/Q)$，则 $\cos\theta=2y-1$。定义
$$
   F_n(m)=y^n\left(\frac{\sin(n\theta/2)}{n\sin(\theta/2)}\right)^2,
                       \qquad n\ge1 .
$$
这是关于 $y$ 的次数至多 $2n-1$、无常数项的多项式。事实上圆括号的平方为
$$
         \frac1n+\frac2n\sum_{k=1}^{n-1}(1-k/n)\cos(k\theta).
$$
用 $\cos((k+1)\theta)=2(2y-1)\cos(k\theta)-\cos((k-1)\theta)$，其单项式系数绝对值之和至多为 $C_0^n$。另有
$$
 \begin{aligned}
    F_n(0)&=1,\qquad
    0\le F_n(m)\le y^n\min(1,(1+m^2/Q^2)Q^2/(n^2m^2)),\\
    \|J F_n\|&\le C h_X(1/n),\qquad
    \|\mathbf1_{M>D}J F_n\|
         \le C(1+D^2/Q^2)^{1-n}.
 \end{aligned}                                                       \tag{4}
$$
第一条范数界可直接由 $F_n(m)\le\min(1,Q^2/(n^2m^2))$ 按 $1/n$ 分带得出，第二条保留一份 $y$ 即可。

取 $n=\lfloor c_0L\rfloor$，$c_0>0$ 固定足够小，使 $C_0^n r^{-2n}t^\epsilon\le t^{\epsilon/2}$。按 (3) 和 $F_n(0)=1$，
$$
            \langle V_t,G J F_n\rangle
              = b_X(t)+O(h_X(t)^2t^{\epsilon/2}).                    \tag{5}
$$
再固定足够大的 $D$，让 (4) 的高端小于 $o(t^{\delta_+})$，故与 $G V_t$ 配对只有 $o(h_X(t)^2)$。压到固定磁带、用 $h_X(1/n)\asymp h_X(1/L)$ 即得 (1) 首行。

在 (5) 的两侧各分一份 $|G|^{1/2}$。有
$$
             \big\||G|^{1/2}J F_n\big\|=o(h_X(1/n)).
$$
确实 $F_n(u/n)\to(\sin(u/Q)/(u/Q))^2$ 在每个 $u\ge0$ 紧段上一致，且以 $C(1+u)^{-2}$ 为上盖。因此归一后的输入符合[位置窗 (2)](scatter.md#位置窗)的内部版，先以紧窗截断即可。$|G|\le\mu(|g|)$，$g$ 为 Schwartz，换单位后 $\mu(|g|)$ 的期望趋零。由 (5) 遂得 (1) 次行。若在 (3) 仅取单一高次预解式，其自然宽度是 $1/\sqrt n$，此处的 Fejér 组合用到了对增长次数的一致余量。

## 一枚固定磁波上的条件概率

设 $K$ 为紧的伸缩不变切线子集，且在整个 $K$ 上所有 $c_j$ 恒为一。对 $X\in K$ 令
$$
       U=V_1,\quad B=\mu(\min(1,x^2)),\quad
       a_t=h_X\big(1/(t\log(1/t))\big),\qquad 0<t<e^{-1}.
$$
若另用 t16w [质心窄窗 (1)](../../20261211-conformal-locality/marginal/central.md)及其候选输入，则对 $0<\sigma<1/2-\delta_+$ 一致有
$$
 \boxed{\quad
     a_t^2\,
       \langle U,\mathbf1_{B\le t^\sigma}
                    \mu(|g(\cdot/t)|) U\rangle
                                    \longrightarrow+\infty .
       \quad}                                                       \tag{6}
$$
特别允许上盖只在 $\mu$ 自身绝大部分概率已靠近质心的共同谱内成立。在二点纯幂 $K_X(r)=r^{-1-2\delta}$ 的情形，(6) 要求该期望除以 $(t\log(1/t))^{2\delta}$ 后仍趋于无穷。

证明时在 (1) 次行取 $Z=X^{[1/t]}$，再将 $Z$ 的 $V_t/h_Z(t)$ 换回 $X$ 的 $U$。$h_Z(1/L)/h_Z(t)=a_t$，所以去掉 (6) 的事件时已得结论。对 $\lambda\in(2\sigma+2\delta_+,1)$，质心窄窗 (1) 以 $|x|\le 2^it$ 分片并用 $g$ 迅降，给
$$
    \langle U,B^2\mu(|g(\cdot/t)|)U\rangle\le C_\lambda t^\lambda .
$$
故补事件的费用至多 $C_\lambda a_t^2 t^{\lambda-2\sigma}=o(1)$。这里 $B$ 与读数用同一条件概率，不能各自先取均值。

若 $K$ 是某条切线的短距聚点集，一旦找到其中某枚切线违反 (6)，即可用 02 系数的连续性和 06 [严格异点 (1)–(3)](../../20261211-c4-06-exterior-response/invariant/annulus.md)沿一条无穷列读出该稿的必要质量。这里没有获得 (6) 的一般反向上盖，也未排除严格异点质量。
