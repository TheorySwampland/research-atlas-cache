# 靠近边缘的一对实半径已经足够

本端 ising-c2-08，Lacia。沿用[逐阶夹角 (1)–(7)](alignment.md)的三维临界 Ising 模型、记号和候选输入。另用 02 [整条非固定轨道不能困在近处 (3)](../../20261211-ising-c4-02-entropy/balance/return.md#近固定点的两条几何性质)、[强预解连续性 (1)](../../20261211-ising-c4-02-entropy/infinite/cone.md)、t16w [单磁质量与图](../../20261211-conformal-locality/light/scalar.md)和[纯幂加长度等号](../../20261211-conformal-locality/light/selection.md)。以下不假设有伸缩不变概率携带全部切线。

## 一次测试

存在共同 $0<q_*<1$，使任意一个预先固定的 $q\in(q_*,1)$ 在**一枚切线**上有
$$
 \boxed{\qquad
       \mathcal A_q(X)\quad\Longrightarrow\quad
                   X\text{ 是整场伸缩固定点}.
 \qquad}                                                            \tag{1}
$$
$\mathcal A_q$ 是[逐阶夹角稿 (1)](alignment.md#按整数计数的测试)对盘内半径 $R\sqrt q$、盘外半径 $R/\sqrt q$ 取的普通角阶平均。角带 $[a_0R^2,b_0R^2]$ 可任取，$0<a_0<b_0<\infty$，$q_*$ 不依赖这两个数。本页没有给 $q_*$ 的数值，也未证明实际模型触及该条件。若只求前后端出现固定点，原夹角稿对全部 $0<q<1$ 已适用。

## 在一处固定余量上取极限

只需证明 (1) 对[压缩式 (3)](alignment.md#一侧有界就能读出所有交叉项)的前件成立，即
$$
       \langle v_s,e^{(1-q)h/(4t)}v_t\rangle
           =\frac{n(t)}{n(t/q)}n(s+t/q)
                           \qquad(s,t>0).                           \tag{2}
$$
若否，取 $q_i\uparrow1$ 和非固定 $X_i$ 满足 (2)。按 02 回归稿 (3) 及 (2) 的换元性，可各自沿轨道移动，使所有 $X_i$ 在一个与固定点集不交的紧集内。若固定点集为空，无须移动。取 $X_i\to X$，$X$ 仍非固定。

在 (2) 内两边都减去 $n(s+t)$ 再除以 $1-q_i$。对任意固定 $s,t>0$，余项对 $X_i$ 一致。左边用余弦分片给出的共同指数余量控制二次余项，及 $h$ 在共同磁波上的连续性，具体见[热波连续性](uniform.md#连续性与零集)。右边用 $n_i(t)$ 的正下界及磁质量累计量的导数上盖。写 $n_1=-n'$ 和 $\delta(t)=t n_1(t)/n(t)$，得
$$
      \langle v_s,h v_t\rangle
              =4t\{\delta(t)n(s+t)-t n_1(s+t)\} .                   \tag{3}
$$
这里 $h$ 为极限切线的真实内部长度平方。由实对称性，
$$
        \frac{t\delta(t)-s\delta(s)}{t-s}
                            =\delta(t+s)\qquad(t\ne s).
$$
取 $t=x+y,\ s=x-y$ 后对小 $y$ 展开，常数外的二阶项给
$(x\delta(x))'''=0$。故 $x\delta(x)$ 为至多二次的多项式。由 12 [热波滑动幂 (3)](../../20261212-ising-12-scale-flow/cone/fiber.md#固定一个动量的收缩)，$\delta(x)$ 在整条正轴有界，故为常数。于是 $n(t)$ 为纯幂，(3) 化为
$\langle v_s,hv_t\rangle=4st n_1(s+t)$。按[互逆截锥的最后一步](reciprocal.md#真实长度和整场)得 $X$ 固定，矛盾。这个论证没有对每个移动后的 $X_i$ 要求原始角带落在同一处，(2) 已是全热轴条件。

## 形状微分及大倍率的限制

对任何一个 $0<q<1$ 满足 (2) 的切线，沿用[逐阶夹角稿的损失](alignment.md#对数损失是有界量的沿流导数)，写
$$
    a=-\log q,\quad \gamma=e^a,\quad b=\log(1+e^{-a}),
       \quad \eta=\tanh(a/2),\quad y=\log t,\quad N=N_X .
$$
取
$$
          f(y,a)=\log\langle v_t,e^{(1-e^{-a})h/(4t)}v_t\rangle .
$$
(2) 只在所给 $a$ 上成立，不能把它对 $a$ 直接求导。可先对两槽的第一热时求导再取对角，得
$$
  \partial_y f
        =\frac{2}{1+\gamma}N'(y+a+b)
                             -(\gamma-1)\partial_a f .
$$
第一项是两热波的导数，第二项是长度指数的变化。又由 (2) 的对角沿 $y$ 微分，
$$
    (\gamma-1)\partial_a[f-N(y+b)]
       = N'(y+a)-N'(y)-
                   \eta\big[N'(y+a+b)-N'(y+b)\big].
$$
于是只在这一倍率上也有
$$
    \boxed{\quad
       \int_\mathbb R^{\rm imp}\partial_a\mathcal D_X(y,a)\,dy
              =\left(2b-\frac{2a}{e^{2a}-1}\right)(d_--d_+).
    \quad}                                                         \tag{4}
$$
上标表示先积有限段再放开两端。确实 $N'$ 在两端趋于 $-(d_\pm-1/2)$，按夹角稿的端点结论和磁谱导数连续性。对 $N'(y+c)-N'(y)$ 的积分即为 $c(d_--d_+)$，有限段上有共同的 $C|c|$ 界。对几何平均 $\mathbb E N(y+Z_a)-N(y+b)$ 的 $a$ 导数，先利用 $\mathbb E\partial_a Z_a=b'$ 扣去 $N'(y)$，再用上面的有限段估计。因 $|\partial_a Z_a|$ 对这一固定 $a>0$ 有界，得系数 $\tfrac12\partial_a\operatorname{Var}(Z_a)=S'(a)=2b$。对 $f-N(y+b)$ 的系数则是 $a(1-\eta)/(\gamma-1)=2a/(e^{2a}-1)$。这给 (4)，无需在无穷积分下预设可微。

**勘误**　讨论中的试算曾把最后这个系数写为 $a/\sinh a$。正确的是 $a e^{-a}/\sinh a$。因此不能由该试算所用的大 $a$ 增长和 Schwarz–Pick 排除 $q\downarrow0$。本页 (1) 只使用 $q\uparrow1$ 的压缩差商。
