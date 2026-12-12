# 实时间能量场的本质自伴性

取[临界能量场 (1)](operator.md)及[空间能带 (1)](band.md)，写 $p=d-1<1$。以下不需要最优增长的下盖。则对于任意 $m\ge0$ 及 Schwartz 测试 $f$，
$$
    \boxed{\qquad
          \|N^m\epsilon(f)\xi\|
               \le C_m q_m(f)\,\|N^{m+p}\xi\|,
          \qquad N=1+H .
          \qquad}
 \tag{1}
$$
这里 $q_m$ 为有限 Schwartz 半范数，$\xi\in\mathcal D_\infty$。实 $f$ 下 $\epsilon(f)$ 在此域本质自伴，其自伴闭包的全部有界谱函数在支撑包含 $f$ 的开区磁代数内（局部结论取紧支 $f$）。此断言与[时间零能量型](form.md)不同，(1) 不要求连续热核可积。

## 在全时空涂抹后

对 $P_j=\mathbf1_{[j,j+1)}(H)$，按空间单位方块分割 $f$。每一时刻 $t$ 的空间型 $V(f(t,\cdot))$ 在 $P_i,P_j$ 间至多花费
$$
           C (1+i+j)^p\sup_x (1+|x|)^4 |f(t,x)| ,
$$
由[能带 (1)](band.md)逐块求和。时间导数亦同。对这份有限带矩阵元沿实时间涂抹，提出 $e^{it(i-j)}$，用分部积分再得任意阶 $(1+|i-j|)^{-1}$ 的增益。带编号上的可和卷积给 (1)。因此可以在 $\operatorname{Dom}N^p$ 上连续读出该算子，且谱切断表明这个延伸包含在原算子的闭包中。

## 预解式对易

下面列出 t13v [磁场的预解式证明](../20261211-ising-kac-fold/modular/energy.md#实时间测试及自伴性)在此处需要的估计。令 $T=\epsilon(f)$，$f$ 实，$R_\lambda=(1+\lambda N)^{-1}$。在共同光滑域上 $[H,T]=i\epsilon(\partial_t f)$（时间演化取 $e^{isH}$）。故
$$
        \|[R_\lambda,T]\|\le
           \lambda\|R_\lambda[N,T]R_\lambda\|
                    \le C_f\lambda^{1-p}\longrightarrow0 .
$$
若 $T^*v=\pm i v$，$R_\lambda v\in\operatorname{Dom}\bar T$。由对易式取伴随，
$\|(\bar T\mp i)R_\lambda v\|\le C_f\lambda^{1-p}\|v\|$。对称性使左端至少为 $\|R_\lambda v\|$，送零得到 $v=0$。两个亏空间都为零。闭包从属已由[局部从属](operator.md#局部从属)证明，得断言。特别[同一有界磁窗的实时平滑](operator.md)不仅在光滑域上趋于 $T$，而且对实紧支窗有强预解式收敛，由在 $\mathcal D_\infty$ 上的收敛和刚证的核性质。

## 时间零的警告

[两端能带增长 (1)](strength.md)控制有限谱带内的矩阵元。实时间平滑抑制能量转移，在 (1) 中只按输入能量收费。但对**瞬时**非零空间表 $b$，真空腿一般不是 Hilbert 向量。事实上分离二点给
$$
          \|e^{-sH}V(b)\Omega\|^2=W_{bb}(2s)\asymp_b s^2 P(s)^2 ,
                                   \qquad s\downarrow0 ,
$$
见[时间层判别 (3)](alternate.md#连续热核的平面判别)。因 $P(s)\ge c s^{-2\alpha-\gamma}$，右侧发散。用平移后热点的正间隙配对即可识别左式。进一步由谱定理，
$$
       \|N^{-1/2} V(b)\Omega\|^2
             =\int_0^\infty e^{-s}W_{bb}(s)\,ds ,
$$
可为无穷。它恰在[连续热核可积支](density.md)有限。这给时间零型与体热核的直接联系。
