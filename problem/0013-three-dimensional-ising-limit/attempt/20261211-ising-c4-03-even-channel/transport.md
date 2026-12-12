# 质量分辨的伸缩增量与原子权重的 Fisher 信息

本端 ising-03，Lacia。条件推导，2026-12-12 UTC。采用[两次采样 (1)–(2)](slope.md)的模型与量词，另用 02 [全轨道角尾与质量比例 (1)–(2)](../20261211-ising-c4-02-entropy/review/joint.md)。这里没有假设存在有限不变概率，不要求真长度的联络作用在一枚波后有普通二次范数。下文的 $\beta$ 是上述 02 稿的标记概率，不是磁上幂。

## 结论

设 $B>0$。在内部质量表示记
$$
    w=\frac1{1+m^2},\qquad K=\frac{-2mS}{1+m^2},\qquad
    U=U_1,\quad A=\partial_p U_p|_{p=1},\quad b=A-U .
$$
以 $|y|/\mathbb E|y|$ 加权，条件位置 **单次** 取样 $y$ 处的原子质量 $\rho(\{y\})$ 的分布就是 $\beta$。确实 02 联合式 (1) 中 $x=\lambda y$，在 $d\lambda/\lambda^2$ 下换元即得此权。$\beta(\{1\})=0$，可保留 $\beta(\{0\})$。写
$$
 \mathcal I(\beta)=\sup_{\varphi\in C^1([0,1];\mathbb R)}
 \left(2\int w(1-w)\varphi'(w)d\beta-\int \varphi^2d\beta\right),
 \qquad m_0=\int w\,d\beta .
$$
这里 $m_0$ 与[比值稿](slope.md)的同点质量相等。对任意实 $a$ 有
$$
 \boxed{\qquad
   \liminf_{h\to0}
    \frac{\|\Delta_h(L-aN_1)\|_{\mathcal V}^2}{2B|h|}
                    \ \ge\ (1-a)^2+\mathcal I(\beta),\qquad
   \mathcal I(\beta)\ \ge\ (\mathbb E|y|)^4 m_0^5 .
 \qquad}                                                           \tag{1}
$$
$\Delta_h$ 为质量轴的对数伸缩增量。因而即使只沿一列趋零步长，$L$ 的增量平方首项若正好为 $2B|h|$，就必须 $m_0=0$，在 $c$ 的角谱下几乎处处条件测度无原子。若上式左端有限，$\beta$ 在开区间内有密度。精确的正则性见末节。

## 幅度与一次导数的联合弱极限

对 $F\in C^1(\mathbb R^\times\times[0,1];\mathbb R)$，支在 $x$ 离零紧带，证明
$$
 \boxed{\quad
  \lim_{R\to\infty}R\,\Re\langle U,F(K/R,w)b\rangle_{\mathcal V}
    =-\frac B\pi\int_{\mathbb R^\times}\int_{[0,1]}
              w(1-w)\partial_w F(x,w)\,d\beta(w)\frac{dx}{x^2}.
       \quad}                                                       \tag{2}
$$
左端只对质量与自旋作联合谱演算。由 02 联合式，有
$$
      \lim_{R\to\infty}R\langle U,G(K/R,w)U\rangle_{\mathcal V}
           =\frac B\pi\int G(x,w)\,\frac{dx}{x^2}d\beta(w)           \tag{3}
$$
对相同支撑的连续 $G$ 成立。

用 $z=\log m$ 和酉坐标 $u(z)=e^{z/2}\sqrt{1+e^{2z}}U(e^z)$。$U_p(m)=U(m/p)$，由[复参数图界](strip.md)有任意固定阶的伸缩图导数。$b$ 在此坐标中恰为
$$
                 -u'(z)+(1/2-w)u(z).
$$
在自旋 $j$ 行上写 $x=K/R=-j/(R\cosh z)$，有 $x'=(2w-1)x$ 及 $w'=-2w(1-w)$。对 $\Re\langle u,F(-u'+(1/2-w)u)\rangle$ 作分部积分，正好得到
$$
       \left\langle u,
         \left[(1/2-w)(F-x\partial_x F)-w(1-w)\partial_w F\right]u
       \right\rangle.
$$
微分后的乘子统一有界，故逐行计算可对所有自旋求和。用 (3)，其中 $\int(F-x\partial_x F)dx/x^2=0$，得 (2)。这里没有把联合收敛对质量或倍率直接求导。

## 平方下盖

取 $g\ge0$ 为 $x$ 的离零紧支光滑函数。对 $b+\varphi(w)U$ 在 $g(K/R)$ 下展开非负平方，代 (2)–(3) 后对 $\varphi$ 优化，得
$$
 \liminf_{R\to\infty}R\langle b,g(K/R)b\rangle_{\mathcal V}
         \ \ge\ \frac B\pi\,\mathcal I(\beta)\int g(x)\frac{dx}{x^2}. \tag{4}
$$
这一步只用同一枚固定测试的联合极限，容许右端无穷。

令 $h=\pm R^{-1}$。在 $|K|\le C R$ 上，按自旋逐行的相位公式有
$$
 \mathscr R(1)(e^h m)\mathscr R(1)(m)
      =\exp\!\left(i\int_0^h K(e^t m)dt\right)
      =e^{ihK(m)}+O_C(|h|).
$$
这里 $\mathscr R(1)(m)=e^{-2i S\arctan m}\mathfrak r$，$\mathfrak r$ 反转自旋。余项用 $|\partial_{\log m}K|\le |K|$。$L-N_1=\mathscr R(1)b$，且 $\|\Delta_h b\|_{\mathcal V}=O(|h|)$。所以在该带上，$\Delta_h(L-N_1)$ 与 $(e^{ihK}-1)\mathscr R(1)b$ 相差 $O_C(|h|)$ 的图范数。取 $g$ 偶且 $0\le g(x)\le |e^{ix}-1|^2$，(4) 给相应下盖，因对称截断和 $g$ 与反射对易。令 $g$ 单调穷尽，$\int_{\mathbb R}|e^{ix}-1|^2 dx/x^2=2\pi$，得 (1) 在 $a=1$ 的情形。一般 $a$ 由[比值稿 (2)](slope.md)和 $\|\Delta_h N_1\|_{\mathcal V}^2\sim 2B|h|$ 展开平方即得。

若 $m_0>0$，取 $\varphi(w)$ 为 $w$ 的实倍数，得
$$
        \mathcal I(\beta)\ge
                \frac{(\int w(1-w)d\beta)^2}{\int w^2d\beta}.
$$
条件于任一概率，其原子 $y$ 若有质量 $w$，则 $w y^2\le 1-w$，由其余位置的一阶矩平方不超过剩余概率乘剩余二阶矩。于是 $\int\sqrt{w/(1-w)}d\beta\le1/\mathbb E|y|$。由 Hölder，
$$
 m_0\le\int w^{2/3}d\beta
       \le\left(\int w(1-w)d\beta\right)^{1/3}
           \left(\int\sqrt{w/(1-w)}d\beta\right)^{2/3}.
$$
结合 $\int w^2d\beta\le m_0$ 给 (1) 末式。

## 对数坐标

把 $\beta|_{(0,1)}$ 经 $s=\log(w/(1-w))$ 推前为 $\gamma$。有
$$
 \mathcal I(\beta)<\infty
       \quad\Longleftrightarrow\quad
       d\gamma=p(s)ds,\quad \sqrt p\in H^1(\mathbb R),\qquad
       \mathcal I(\beta)=4\int |(\sqrt p)'|^2 ds
$$
其中末式在有限时使用。确实对紧支光滑 $\psi(s)$，$\int \psi'd\gamma$ 的平方受 $\mathcal I(\beta)\int\psi^2d\gamma$ 控制，由实倍数优化。故 $\gamma'=a\gamma$，$a\in L^2(\gamma)$。右端局部有限，在每个开有界区间取其原函数，减去后分布导数为零，故 $\gamma$ 是有局部有界变差密度的测度。现在 $p'=ap$ 局部可积，用 $\sqrt{p+\epsilon}$ 在各紧区间求导，支配收敛得 $(\sqrt p)'=a\sqrt p/2$。反向用 $p'=2\sqrt p\,(\sqrt p)'$ 分部积分，对 $\varphi(w(s))$ 可先作大端截断，因 $p$ 有限且 $\varphi,\partial_s\varphi$ 有界。$w=0,1$ 的原子只减去非负平方。零集上 $(\sqrt p)'$ 几乎处处为零，对紧支光滑函数在 $L^2(\gamma)$ 中优化即得等号。

**界限。** 02 的伸缩连续模允许对数损失。这里没有证明 (1) 左侧有限或达到最小值。全无原子的情形 $\beta=\delta_0$ 在本页仍被允许。
