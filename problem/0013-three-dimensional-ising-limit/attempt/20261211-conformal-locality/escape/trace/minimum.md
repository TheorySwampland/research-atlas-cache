# 规定每张球面的得分时的最小方差

沿用[方向得分 (1)–(9)](current.md)的前提及符号。记 $\mathcal V\subset L^2(P)$ 为所有单时刻 $\xi_t$ 的二次读数所张成的闭线性子空间。取 $h\in C_c^2(\mathbb R)$，则
$$
 \boxed{\begin{aligned}
       Z(h)&=\lim_{\delta\downarrow0}
                     \big[\Theta(h_\cdot)+K_\delta(h')\big]
                                 \quad\text{存在于 }L^2(P),\\
       Z(h)&\in\mathcal V,\qquad
           E_P[Z(h)\mid\xi_s]=h(s)(A_s+B_s),\\
       \|Z(h)\|_2^2&=m\int_{\mathbb R^3}h_x^2\,dx
                                   +\int_{\mathbb R}\phi'(s)h'(s)^2\,ds .
 \end{aligned}}                                                     \tag{1}
$$
因此它是所有具有指定单面条件均值的读数中唯一的最小二次范数解。等价地，若 $F_j$ 是任意时刻 $s_j$ 上的二次读数，则
$$
 \boxed{\quad
     m\int h_x^2\,dx+\int\phi'h'^2
        =\sup\frac{|\sum_j h(s_j)E_P[F_j(A_{s_j}+B_{s_j})]|^2}
                        {E_P|\sum_j F_j|^2} .
 \quad}                                                            \tag{2}
$$
上确界取所有有限组，跳过分母为零的组，可只用有界实读数。这里的 $F_j$ 可以各自读取一张完整球面。没有把不同半径上的乘积也放进 $\mathcal V$。

## 单面读数逼近

先看 $\Theta(h_\cdot)$。把支撑区间切成宽度 $\delta$ 的小段，各段的积分用给出本段左端球面后的条件均值代替。误差恰为一列向外的鞅差，因球面分隔。其二次范数平方和至多为原各段积分的二次范数平方和，后者趋零如[方向得分稿末节](current.md#双线性配对)。故 $\Theta(h_\cdot)\in\mathcal V$。

以下写 $Y_s=\log(g_s/h_s)(\xi_s)=y_s(\xi_s)$。由[大跳分解](split.md#排除大跳的贡献)，
$$
 \ell_i=\Delta_i Y+
             (\log h_{u+\delta}-\log h_{u-\delta})(\xi_v)
                                      +O_{L^p(Q)}(\delta)
                    \quad(u=t_i,\ v=t_{i+1}).
$$
余项是环势差。上式的后两项之和记为 $R_i$，在每个固定有限阶空间都为 $O(\delta)$，按大球密度矩在 $P$ 下亦然。记 $\mathcal E_i$ 为给出 $\mathcal F_u^-$ 后在 $P$ 下作条件均值。由[方向得分 (4)](current.md)有 $\mathcal E_i J_i=0$，且
$$
    \sum_i E_P\left|J_i-\tfrac12(1-\mathcal E_i)\Delta_iY\right|^2
                                                        \to0 .      \tag{3}
$$
因为可以先从 $J_i-\tfrac12\ell_i$ 开始，绝对值平方至多 $C\ell_i^4e^{2|\ell_i|}$，由[方向得分 (8)](current.md#对角方差)及 Hölder 总和趋零。再去掉 $R_i$ 只花 $O(\delta)$ 的平方和，最后取条件中心化。故乘 $h'(t_i)$ 相加后的误差亦在二次空间趋零，因各差仍是鞅差。$\mathcal E_i\Delta_iY$ 只读左面，所以 (3) 给出到 $\mathcal V$ 的距离趋零。

## 二次变差的极限

为证明强收敛，需知道 $\sum_i h'(t_i)(\Delta_iY)^2$ 有极限。先在 $Q$ 下用[球面半群](../../radial/space.md)。在固定紧段 $I$ 上，
$$
        \int_I\|D^{1/2}y_s\|_2^2\,ds<\infty .                        \tag{4}
$$
确实 $s\mapsto y_s$ 在 $L^2(\sigma)$ 中连续可微，[方向得分 (8)](current.md#对角方差)给 $\sum_i E_Q(\Delta_iY)^2\le C_I$。将每段两端函数同时换成该段任一 $s$ 所对应的 $y_s$，增量误差的平方和为 $O(\delta)$。每段按 $s$ 平均，由平稳性得到
$$
          \int_I \langle y_s,(1-S_\delta)y_s\rangle
                                      \,\frac{ds}{\delta}\le C_I' .
$$
谱定理即给 (4)。

令 $y_s^\epsilon=S_\epsilon y_s$、$Y_s^\epsilon=y_s^\epsilon(\xi_s)$。$y^\epsilon,Dy^\epsilon,\partial_s y^\epsilon$ 在紧段有界于二次空间。因而
$$
       Y_t^\epsilon-Y_a^\epsilon
         -\int_a^t(\partial_s y_s^\epsilon-Dy_s^\epsilon)(\xi_s)\,ds
$$
是二次鞅，由 Markov 性和半群微分。积分可在二次空间定义，也可用联合可测版本按普通时间积分。由[连续鞅 (1)](continuous.md)，$Y^\epsilon$ 有连续半鞅版本。故其带权增量平方和有依概率极限。也可在二次鞅加有限变差的分解上逐项应用鞅二次变差。

再如 (4) 的分段平均，按 $1-e^{-x}\le x$，
$$
     \limsup_{\delta\downarrow0}\sum_i E_Q|\Delta_i(Y-Y^\epsilon)|^2
                    \le 2\int_I\|D^{1/2}(1-S_\epsilon)y_s\|_2^2ds
                               \longrightarrow0 .
$$
于是 Cauchy 给出原带权增量平方和在 $Q$ 下依概率收敛，从而由局部等价在 $P$ 下也依概率收敛。这里不需要证明 $y_s$ 属于 $D$ 的算子域。

## 从似然到强极限

在 $P$ 下，
$$
       \sum_i h'(t_i)J_i
          =\tfrac12\sum_i h'(t_i)\ell_i
                    -\tfrac14\sum_i h'(t_i)\ell_i^2+o_{L^1}(1).
                                                                    \tag{5}
$$
余项按方向得分稿 (8) 及 Hölder。第二和可用 $(\Delta_iY)^2$ 替换，因为余量 $R_i$ 的平方和趋零。第一和中的 $\Delta_iY$ 用分部求和，$Y$ 在 $L^2(P)$ 连续。端点对数之差为 $2\delta A_v+o_{L^2(P)}(\delta)$，使用[双向选择](split.md#密度的连续导数)的连续导数和 $v=u+\delta$。环势之差在紧段上的测试高度为 $O(\delta)$，还限制在宽度 $\delta$ 的球环内。除以 $\delta$ 后，其 $Q$ 下的二次范数趋零，由本征二点积分或恒等项的体积。与任意固定高阶矩界插值再换至 $P$，仍一致趋零。故所有环势误差之和也在二次空间趋零。这证明 (5) 依概率收敛。

由方向得分稿 (8) 及大球密度矩，$\sum_i J_i^2$ 在略高于一次空间一致有界。离散鞅平方函数不等式因此给 (5) 左边在略高于二次空间一致有界。故得到二次收敛。扣除的 $\sum_i \delta h'(t_i)B_{t_i}$ 已按二次连续性收敛，因而 $K_\delta(h')$ 有强极限。再用 (3) 即得 $Z(h)\in\mathcal V$，范数由[方向得分 (9)](current.md#双线性配对)之后的计算给出。

## 全部单面投影

任取 $s$，以 $F\in L^2(P|_{\xi_s})$ 测试。在第 $i$ 段先于 $s$ 时，[方向得分 (5)](current.md#离散方向得分)给 $E_P K_i F=\delta E_P A_v F+o(\delta)$，在后时为 $-\delta E_P B_u F$。跨 $s$ 的至多一项由该稿 (7) 可忽略。所以
$$
      E_P[K(h')F]=\int_{-\infty}^s h'(t)E_P[A_tF]dt
                       -\int_s^\infty h'(t)E_P[B_tF]dt .
$$
第一项中 $A_t$ 可还原为 $t$ 以前的体积分，第二项中 $B_t$ 还原为 $t$ 以后的体积分。外端先截断再用[体场远尾 (5)](volume.md)即可。交换积分，得
$$
           E_P[K(h')F]
              =E_P[(h(s)(A_s+B_s)-\Theta(h_\cdot))F] .
$$
这就证明 (1)。任一满足投影条件的读数减去 $Z(h)$ 与整个 $\mathcal V$ 正交，故有最小性。由 Hilbert 空间对偶和稠密性得 (2)。
