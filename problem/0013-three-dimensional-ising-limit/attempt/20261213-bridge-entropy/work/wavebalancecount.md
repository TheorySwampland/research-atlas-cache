# 非固定完整切线上，正反热波至多有限次相遇

## 1　结论

继承[一次相遇](wavebalance.md)全部记号、物理条件与候选输入，并使用 02 [零质量方程 (3)][eigen]、[圆盘等号][disk]。以下为纸面候选。

**定理。** 题定实际磁切线 $X$ 若在无穷多互异热时间满足
$$
                N(T)\|W_T\|^2=1,                                \tag{1}
$$
则 $X$ 整场伸缩固定。无须假设相遇的间距有界、相遇集有正密度、沿途有回归或两点幂律。等价地，在每条非固定的完整轨道上，两条单位热波只有有限多个相遇时刻。这里没有全体轨道共用的次数上界。

关键是相遇提供一族**共用一个短距端**的解析函数。相遇往长距逃逸时靠谱矩有界排除多项式漂移。往短距逃逸时，长度的真实双交换子额外给出一条导数数据，消去相同的漂移。

## 2　交叉矩与两种插值

有相遇时，由[前篇 (2)–(3)](wavebalance.md)，短距指数 $\delta$ 唯一，所有相遇处 $U(T)=n(T)e^{-q_T}Z,\ n(T)N(T)=1$。令
$$
 \begin{aligned}
    m_k(T)&=(-1)^k T^k n^{(k)}(T)/n(T),\\
    g_k(a)&=\langle Z,q_a^k e^{-q_a} Z\rangle/N(a),\\
    b_k(a)&=\langle Z,q_a^k U(a)\rangle,\qquad
    \gamma_k=(\delta)_k=\prod_{j=0}^{k-1}(\delta+j).
 \end{aligned}
$$
三列零阶矩都为 $1$。每个固定 $k$ 下，
$$
 \sup_{T>0}m_k(T)<\infty,\qquad
              g_k(a),\,b_k(a)\longrightarrow\gamma_k
                                         \quad(a\downarrow0).      \tag{2}
$$
首项用非负质量谱及 $x^k e^{-x}\le C_k e^{-x/2}$，再用 $n(T/2)/n(T)$ 一致有界。对 $g_k$，其概率的 Laplace 变换
$$
            G_a(x)=N(a/(1+x))/N(a)
$$
在 $|x|\le1/2$ 上以积分定义解析且一致有界，实轴上由前篇 (2) 趋 $(1+x)^{-\delta}$，故各阶导数收敛。对 $b_k$，由前篇 (9)，
$$
        |b_k(a)-g_k(a)|\le
             \|q_a^k V_a\|\|W_a-V_a/N(a)\|
                         =O_k(a^{\eta/2}).
$$
若 $a$ 也是相遇，则 $b_k(a)=g_k(a)$ 精确成立。

记 $F_T(x)=n(T(1+x))/n(T)$。只要 $T$ 相遇，**任意** $a>0$ 在 $x=a/T$ 处都给
$$
      F_T(x)=\langle e^{-xq_a}Z,U(a)\rangle.                      \tag{3}
$$
这来自 $\langle U(T),U(a)\rangle=n(T+a)$。此处仅是一个函数值，随意对 (3) 中的 $x$ 求导会出错。

若 $T,a$ **都**相遇，则在 $x=a/T$ 有
$$
             F_T(x)=G_a(x),\qquad F_T'(x)=G_a'(x).               \tag{4}
$$
第二式需额外计算。由 02 零质量方程 (3) 的极化，
$$
 \begin{aligned}
   -F_T'(a/T)
     &=\frac T{n(T)}\langle M U(T),M U(a)\rangle\\
     &=4T n(a)\left\langle
       \frac{\Lambda}{4T}e^{-q_T} Z,\,
       \frac{\Lambda}{4a}e^{-q_a}Z\right\rangle\\
     &=\frac1{N(a)}\langle Z,q_a e^{-(1+a/T)q_a}Z\rangle
       =-G_a'(a/T).
 \end{aligned}
$$
因此两式使用了两条独立的配对信息。

## 3　长距相遇序列

假定相遇集 $\mathcal S$ 无上界。对 $p\ge1$ 归纳证明在**每一个** $T\in\mathcal S$ 都有 $m_p(T)=\gamma_p$。假定 $k<p$ 已成。固定 $T$，按 (3) 两端在参数零点各自展开到 $p$ 阶并代入 $x=a/T$。余项各为 $O_T(a^{p+1})$，用 (2) 及[前篇 (4)](wavebalance.md)的交叉谱总变差界。相减除以 $(-a/T)^p/p!$ 得
$$
 \begin{gathered}
       m_p(T)-b_p(a)=\sum_{k=1}^{p-1} c_k(a) T^{p-k}+O_T(a),     \tag{5}\\
       c_k(a)=(-1)^{k-p}\frac{p!}{k!}
                  a^{k-p}\big(b_k(a)-\gamma_k\big).
 \end{gathered}
$$
当 $p=1$，右侧和为空。其余情形选 $p-1$ 个固定互异相遇时刻，矩阵 $(T_i^{p-k})$ 为非奇异 Vandermonde 矩阵乘可逆因子。据 (2)、(5)，所有 $c_k(a)$ 在 $a\downarrow0$ 时都有有限极限 $c_k$。代回任意其余固定相遇时刻，
$$
           m_p(T)=\gamma_p+\sum_{k=1}^{p-1} c_k T^{p-k}
                  \quad(T\in\mathcal S).
$$
左侧有界，右侧多项式在无界序列上有界，故各 $c_k=0$。归纳成立。此处并未令 $T,a$ 联动取极限。

## 4　短距相遇序列

若有相遇 $a_j\downarrow0$，仍按上段归纳，并在 (5) 仅取 $a=a_j$。此时用 (4) 第二式，Taylor 展开 $xF_T'(x)$ 和 $xG_a'(x)$，系数多一因子 $k$，由 (2) 和矩上盖有相同阶余项。得
$$
      p\big(m_p(T)-b_p(a)\big)
                 =\sum_{k=1}^{p-1} k c_k(a)T^{p-k}+O_T(a).
$$
减去 (5) 的 $p$ 倍。仍选 $p-1$ 个固定互异相遇时刻，线性系统各列多一非零因子 $k-p$。故 $c_k(a_j)=O(a_j)$，再由 (5) 和 (2) 完成归纳。此处不必有任何长距相遇。

## 5　整场刚性

任选一个相遇 $T$。上述两种情形均给 $m_p(T)=\gamma_p$ 对全部 $p\ge0$。于是 $F_T$ 在零点的解析芽为 $(1+x)^{-\delta}$。沿实轴 $x>-1$ 解析延拓，$n(a)=n(T)(a/T)^{-\delta}$ 对所有 $a>0$ 成立。此时在 $T$ 用 (1) 及 $N(T)n(T)=1$，
$$
          \log\|W_T\|^2=\log n(T)
            =\left\langle\log n(T|1-e^{i\theta}|^2)\right\rangle_\theta.
$$
由圆盘等号定理整场固定。若相遇在正热时间内部聚集，则非固定情形下与[前篇第 5 节](wavebalance.md)的严格穿越矛盾。三种聚集位置已穷尽，定理得证。

因此若能证明每一条实际切线都有至少一次相遇，还需要留意换单位只平移同一相遇时刻，不能直接把一次计为无穷次。一个足够输入是每条切线在**未来**都有相遇，逐次换单位即可得到无界相遇集。一般情况下，正反热波间正夹角可能在无限远趋零却始终不取零。本证明未将近似相遇提升到精确相遇，亦未给出迫使它们相遇的跨尺度不等式。

[eigen]: ../../20261211-ising-c4-02-entropy/glancing/eigen.md
[disk]: ../../20261211-ising-c4-02-entropy/glancing/disk.md
