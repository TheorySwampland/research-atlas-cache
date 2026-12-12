# 异层二点的谱和线性预测误差

ising-04，Lacia。续 [局部线性响应 (1)–(2)](cusp.md)、[条件方差 (1)–(5)](variance.md) 与 [双层局部律 (1)–(3)](bilayer.md)。采用同题候选输入，固定题定模型的任一实际三维临界磁切线 $X$ 和任一正剂量 $t$。写 $\kappa=tK$ 为单层先验二点，$G,C$ 为同层与异层二点，均含剂量。使用 $\widehat f(q)=\int e^{-iq\cdot x} f(x)\,dx$，$dq_*=(2\pi)^{-3}d^3q$，径向函数的 $q$ 也记半径。

## 结论

在 $q>0$ 记 $\widehat\kappa=k,\widehat G=g,\widehat C=c$，只读谱密度。令
$$
        R=g-c,\qquad L=g+c,\qquad V_Y=1+2L,\qquad
        n=c-\frac{L^2}{V_Y}.
$$
则
$$
   \boxed{\begin{aligned}
       0\le R(q)<\tfrac12,\qquad
       0\le\frac{R(q)^2}{1-2R(q)}\le c(q)\le g(q),\\
       4 n(q)=1-2R(q)-1/V_Y(q)\ge0 .
   \end{aligned}}                                                  \tag{1}
$$
$n$ 是在全空间线性报告读数中最优预测后验均值 $m$ 的误差谱密度。零频原子另行处理。存在 $\epsilon>0$，对 $q\ge1$ 有
$$
 \boxed{\begin{aligned}
       g(q)-k(q)&= O_t(q^{-3-\epsilon}),\\
       n(q)+|c(q)-g(q)^2|&=O_t(q^{-6-\epsilon}),\\
       c(q)&= k(q)^2+2 k(q)(g(q)-k(q))
                                    +O_t(q^{-6-\epsilon}) .
 \end{aligned}}                                                     \tag{2}
$$
特别地 $c(q)\sim k(q)^2$。$k(q)\asymp q^{-3}\kappa(1/q)$ 见 [磁谱比较 (5)](../20261211-tangent-uniqueness/rigidity/inverse.md#切线上的三个量)。下文还有零频及全谱的和式。

## 正测度和交叉配对

$G\pm C$ 都是单个实标量 $(X_1\pm X_2)\sqrt{t/2}$ 的协方差。在 [结构因子的两次 Hankel 构造](structure.md#位置协方差的两次谱表示) 中先减去相应核在无穷远的极限，所减恰为轴向 Laplace 测度的零质量原子。减后仍有反射正性。具体地，径向核在无穷远的极限为 $\ell$，在正侧固定测试 $f$ 外另取正侧测试 $g_N$，由 $N$ 份互离距离趋无穷且离 $f$ 和镜面均趋无穷的概率窗平均而成。在反射内积中 $f-(\int f)g_N$ 的范数平方趋于原核减 $\ell$ 的二次型。继而再用横向大窗，得 $G\pm C$ 除去常数后为正质量的 Yukawa 核混合。质量变量允许为零。因正距离上界为 $O(1+r^{-2\beta})$，质量测度在 $[0,M]$ 上的质量至多 $C M^{2\beta-1}$，$M\ge1$。因此无原点接触多项式，$g\pm c$ 在 $q>0$ 是关于 $q^2$ 的 Stieltjes 函数。特别，
$$
        |q^j \partial_q^j(g\pm c)(q)|
                       \le C_j (g\pm c)(q),\qquad
        g(q)\le C q^{2\beta-3}\quad(q\ge1).                         \tag{3}
$$
异层核 $C$ 是 $m$ 自身的二点，故 $c\ge0$。

按 [双层后验](bilayer.md#同一先验的异层二点)，$Y=W+\sqrt t(X_1+X_2)$，$m$ 是给定 $Y$ 时的 $\sqrt t X_1$ 条件均值，先对有限报告盒使用。再按 [谱稿 (11)](relative/spectrum.md#局部占据量) 截至局部盒，利用局部密度弱极限和联合磁窗极限。于是
$$
       \operatorname{Cov}(Y,Y)=\delta+2(G+C),\qquad
       \operatorname{Cov}(m,Y)=G+C,\qquad
       \operatorname{Cov}(m,m)=C .
$$
在任意非零频率，谱矩阵正半定，给 $0\le V_Y n=c-g^2+c^2=c(1-2R)-R^2$，故 (1)。$L/V_Y$ 是线性投影乘子。可先在紧频环取光滑测试，再对所有报告窗按谱测度的平方范数稠密逼近。两份窗口的平移闭张成按谱实现，无需假设 $m$ 在原概率空间与 $Y$ 联合高斯。

设原子质量分别为 $G_\infty,C_\infty$，即反变换到物理空间后所得常数。由 $G-C$ 正定有 $G_\infty\ge C_\infty$。在原子上同样用谱矩阵，其行列式非负给
$$
          2 C_\infty (G_\infty+C_\infty)\ge (G_\infty+C_\infty)^2 .
$$
故 $G_\infty=C_\infty$。若该常数非零，最优投影乘子在原子上为 $1/2$，预测残差始终无零频原子。由 (1) 和 $R$ 的正 Stieltjes 表示，$R(0+)\le1/2$。因此
$$
                     \int_{\mathbb R^3}(G-C)(x)\,d^3x\le1/2,       \tag{4}
$$
因为去掉常数后的正混合在零频的极限正是核的总积分。

## 局部误差给逐频率余项

取 [局部线性响应 (1)](cusp.md) 的截断 $\chi$ 径向，$d=\widehat{\chi\kappa}$。余项 $Z=m-(\chi\kappa)*Y$ 是平稳场，其非零频率谱密度
$$
           N(q)=c(q)-2d(q)L(q)+d(q)^2 V_Y(q)\ge n(q)\ge0 .
$$
取 $0<\delta<1/4$ 为该稿的幂。对 $Q\ge2$，
$$
           \int_{Q/2}^{4Q} N(q)q^2\,dq
                                 \le C Q^{-3-2\delta}.              \tag{5}
$$
确实，一阶导数在距离 $1/Q$ 的二次增量为 $O(Q^{-1-2\delta})$。空间方向平均后，由谱等距左侧多带权 $q^2(1-\sin(q/Q)/(q/Q))$，在所用频环上有下盖 $c Q^2$。导数的谱等距可由差商的二次收敛得到。

在 $[Q/2,4Q]$ 上，$|N^{(j)}|\le C_j Q^{-j}$。除了 (3)，只需说明 $d-k$ 及其任意固定阶导数高频任意幂小。因 $(1-\chi)\kappa$ 在零附近为零，远处 $|\nabla^j\kappa(x)|\le C_j |x|^{-j}\kappa(x)$，对其乘多项式后再作任意充分高阶 Laplace 微分，所得各项都绝对可积。分布 Fourier 变换给出所称衰减。

为从 (5) 读出一点，取支在 $(-1,1)$ 的光滑实窗 $\phi$，积分一，前 $j-1$ 个正阶矩全零。以半宽 $a=Q^{1-\delta/2}/4$ 在 $Q$ 处平均。Taylor 余项为 $O_j((a/Q)^j)$，而因 $N\ge0$，平均值绝对值至多 $C_j a^{-1}Q^{-5-2\delta}$。取 $j\delta/2>6+\delta$，得
$$
             0\le n(Q)\le N(Q)\le C Q^{-6-\delta}.
$$
由 (1)，$c+c^2=g^2+V_Y n$，而 (3) 给 $g=O(q^{-3+2\beta})$。故 $c=O(q^{-6+4\beta})$，且 $c^2=O(q^{-6-(6-8\beta)})$。这证明 (2) 的第二行。

## 同层二点与先验

由 [条件方差稿 (5)](variance.md#真实条件方差)，$a(r)=G(r)-\kappa(r)$ 在 $r\le1$ 有 $O_t(r^\eta)$ 上盖。未减的两项在离原点的环带上有 $|a^{(j)}(r)|\le C_j r^{-j-2\beta}$。对每个固定 $j$，因此
$$
                  |a^{(j)}(r)|\le C'_j r^{\eta/2-j}
                                 \quad(0<r\le1).
$$
在尺度 $r$ 的单位化环带作高阶插值即可。具体地，近似 $j$ 阶导数的平滑窗在单位化环带取宽 $r^\lambda/8$，其中 $\lambda j<\eta/2$，消去足够多阶矩使原来 $r^{-2\beta}$ 的高阶余项小于 $r^{\eta/2}$。在无穷远则减常数后各阶导数为 $O_j(r^{-j})$，用正 Laplace 表示即得。因而对 $a$ 在原点附近作光滑二幂环带分解，每一档宽 $r$ 的 Fourier 变换至多
$$
                   C_j r^{3+\eta/2}(1+q r)^{-j}.
$$
求和，并对外区使用高阶可积导数，得到 (2) 第一行。第三行由展开平方而得，缩小 $\epsilon$ 即可。

由 (2) 和零点局部可积性，在物理空间的零点反演还给出
$$
 \boxed{\qquad
        \int(k-g)\,dq_*=C_\infty,\qquad
        \int c\,dq_*=E-C_\infty,\qquad
        \int (k-R)\,dq_*=E .
             \qquad}                                               \tag{6}
$$
每个积分内先作括号中的相减。$G-\kappa$ 的连续延拓在零点取零，$C$ 的取值为 $E$。同样由 (1)，
$$
        E=C_\infty+
           \int\frac{R^2}{1-2R}\,dq_*+
           \int\frac{V_Y n}{1-2R}\,dq_* .                           \tag{7}
$$
三个非负项都有限。这里即使 $R(0+)=1/2$ 也无须在零点取商。

**边界。** (7) 含异层常数和非线性误差两项，不能仅由 $R$ 给出 $E$ 的等式。亦未将 $q>0$ 的逐频率渐近当作不同先验的同一高频律。
