# 任意偶图样之间的热首项

在三维最近邻精确临界零场自由态，采用[分区稿](../box/sector.md)的全尺度输入，特别是 $a_r^+\lesssim g_r$ 以及
$$
 c(r/R)^\beta\le g_R/g_r\le C(r/R)^\alpha,\qquad
               1/2<\alpha\le\beta<3/4,\quad g_r=\sqrt{G(0,re_1)}.
$$
记 $q_r=g_r^2$。用[两端乘积稿](product.md)的 $P(r,R)$，即两份独立自旋的分歧域、一致域中，由 $0,re_1$ 各出一枚不同域实臂同时走到半径 $R$ 的概率除以 $q_r$。$R<2r$ 时取 $P=1$。记 $\varepsilon_z=\sigma_z\sigma_{z+e_1}$，协方差自动去掉均值。

**结论。** 存在一个平移和格对称不变的局部函数线性泛函 $L$，对常数、奇函数为零，对任意最近邻自旋积等于一。固定 $o$，取 $f$ 支撑于 $B_r(o)$，$g$ 支撑于 $B_{R-1}(o)^c$，至少一项为偶，$R/r$ 充分大。存在统一的 $\gamma>0$ 使
$$
 \boxed{\quad
 \left|\operatorname{Cov}(f,g)-L(f)\operatorname{Cov}(\varepsilon_o,g)\right|
       \le C P(r,R)(r/R)^\gamma E|f|\,E|g| .
 \quad}                                                             \tag{1}
$$
两端系数满足
$$
          |L(f)|\le\frac{C E|f|}{P(1,r)},\qquad
          |\operatorname{Cov}(\varepsilon_o,g)|
                                  \le C P(1,R) E|g|.               \tag{2}
$$
$P$ 准乘，且与[任意偶图样最优相对偏差](even.md)同阶。因此 (1) 给出的算子余项比首项尺度再低一个严格幂，允许图样极稀有。若读两组内部的普通 FK 边，对各组函数先给定自旋分别取 Edwards–Sokal 条件均值，即得到同式。未要求边事件单调。

对另一处小端，令 $g$ 支撑于 $B_l(z)$，$R=|z-o|_\infty$，$r,l\le R/C_0$，则有
$$
 \begin{aligned}
 &\left|\operatorname{Cov}(f,g)
        -L(f)L(g)\operatorname{Cov}(\varepsilon_o,\varepsilon_z)\right|\\
 &\qquad\le C P(r,R)P(l,R)
                   \big[(r/R)^\gamma+(l/R)^\gamma\big]E|f|\,E|g| .  \tag{3}
 \end{aligned}
$$
特别地，任意两条最近邻边的能量协方差有同一首项，换向或把端点平移有界距离时相对误差为 $O(R^{-\gamma})$，因为[两端乘积比较](product.md)给 $\operatorname{Cov}(\varepsilon_o,\varepsilon_z)\asymp P(1,R)^2$。

## 远端标准窗所定的泛函

先固定中心 $o=0$，沿用[双副本正锥](cone.md)和[奇奇收缩定理 (1)](contraction.md)中的 $a_i,b_i,T_{ij},\ell_i^N$，面半径 $r_i=D^i$。将标准外窗在格点对称群下平均以取得格对称性，所有正性与比较仍在。记对应单副本外窗变量为 $B_N$，其 $\mathcal I$ 投影到面上为 $b_N$。可取 $B_N$ 是[正锥稿](cone.md)中的外体窗乘积，也可把它替换为给定该面的单副本条件均值。后者有统一上确界。

将 $f$ 换成其偶部，不增绝对一阶矩。取 $i\ge i_0$ 是满足 $r_i\ge K r$ 的首个尺度，$K$ 为充分大固定常数。记
$$
 x_i=E[\mathcal I f\mid\Sigma_i],\qquad
 w_i=E[\mathcal I\varepsilon_0\mid\Sigma_i].
$$
这里条件取两份自旋在格面上的记录。由[任意图样密度比](../fk/mixing.md)和[偶响应上盖](even.md)，
$$
       \|x_i\|_\infty\le C E|f|,\qquad
       \|w_i\|_\infty\le C P(1,r_i).
$$
又由[分离稿 (1)](separation.md)对外体窗逐对求和，
$$
        \operatorname{Cov}(\varepsilon_0,B_N)\asymp P(1,r_N),
        \qquad \ell_i^N(w_i)\asymp P(1,r_i) \quad(N\ge i).
$$
第二式还用 $\langle T_{iN}a_i,b_N\rangle\asymp P_{iN}$ 和准乘性。定义
$$
       L_N(f)=\frac{\operatorname{Cov}(f,B_N)}
                         {\operatorname{Cov}(\varepsilon_0,B_N)}
                    =\frac{\ell_i^N(x_i)}{\ell_i^N(w_i)} .
$$
这些比值满足 (2) 的第一个上界，因为 $r_i/r$ 一致有界，允许把固定初始尺度计入常数。

现在对 $i<j\le N$ 将[奇奇收缩定理](contraction.md)用于 $x_i-L_N(f)w_i$。它被 $\ell_i^N$ 消去，故
$$
 \|T_{ij}(x_i-L_N(f)w_i)\|_2
                  \le C E|f|\,P_{ij}\,e^{-\gamma_0(j-i)}.          \tag{4}
$$
两端与 $b_j$ 配对，除以 $\operatorname{Cov}(\varepsilon_0,B_j)$，便有
$$
          |L_j(f)-L_N(f)|
               \le C E|f|\,e^{-\gamma_0(j-i)}/P(1,r_i).
$$
因此有极限 $L^{(0)}(f)$，且 (4) 对极限也成立。取 $j$ 为 $r_j\le R/K$ 的最后一面，将 $\mathcal I g$ 投影到此面，其二次范数至多 $C E|g|$。按最近邻 Markov 性和两份独立样本的等距嵌入，(4) 的配对正好给出 (1)，其中 $L$ 暂为 $L^{(0)}$。指数改为半径比的固定幂即可。若只有一项为偶，可先把另一项也取偶部。第二个 (2) 由[最优偶混合](even.md)直接得到。若因固定初始尺度而没有足够长的环带，$R/r$ 只有固定上界，可由 (2)、准乘与[最优偶混合](even.md)调整常数补齐。

## 与中心无关

对任意固定中心 $o$ 同样构造 $L^{(o)}$。外窗平均保证经过 $o$ 的任一最近邻边 $e$ 满足 $L^{(o)}(\sigma_e)=1$，这里 $\sigma_e$ 表两端自旋积。取两相邻中心 $o,o'$，共同边为 $e$。在 (1) 中取 $f=\sigma_e$，$g$ 为以 $o'$ 作中心的第 $N$ 个标准外窗，得到
$$
           \frac{\operatorname{Cov}(\varepsilon_o,g)}
                {\operatorname{Cov}(\varepsilon_{o'},g)}
                              \longrightarrow 1 .
$$
再取任意固定局部 $f$ 和同一系列的 $g$，得到 $L^{(o')}(f)=L^{(o)}(f)$。沿格路即有共同的 $L$，由构造可知平移与格对称不变。

## 在两侧同时使用

先将 $g$ 投影到 $\partial B_{\lfloor R/4\rfloor}(z)$，去掉常数并取偶部，所得上确界至多 $C P(l,R) E|g|$，由[最优偶混合](even.md)得到。对 $f$ 用 (1)，误差即 (3) 的第一项。接着在 $\operatorname{Cov}(\varepsilon_o,g)$ 中把 $\varepsilon_o$ 投影到 $\partial B_{\lfloor R/4\rfloor}(o)$，去掉常数，所得上确界至多 $C P(1,R)$。对 $g$ 用 (1)，乘回 $|L(f)|$，再由 (2) 与准乘性得到 (3) 的另一项。

对图样事件 $A,B$ 只须代入 $f={\bf1}_A/\mu(A)$、$g={\bf1}_B/\mu(B)$。若两项都不为偶，(1) 只处理其中的偶部配对，奇部由[有号磁投影](../higher/signed.md)处理。固定一个热首项及严格幂余项本身尚未确定 $P$ 的正则变化或跨尺度场律的唯一性。
