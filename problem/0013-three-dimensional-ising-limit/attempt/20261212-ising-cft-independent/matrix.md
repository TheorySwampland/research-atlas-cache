# 热磁二点的有限动量差

沿用[有限比热 (1)](excess.md)，实参数取 $\mathcal U$，不要求 D、E 或连续旋转。$e_1$ 指任一格轴。对 $u\ge0$ 定义
$$
     \mathcal D(u)=\int_{\mathbb R^3}(1-\cos(\sqrt u\,z_1))
                    \mathcal K(z)\,d^3z,\qquad
     L(v)=\int_{\mathbb R^2}\mathcal K(v,x)\,d^2x,\quad v>0 .
$$
近零用[点型 (1)–(2)](point.md)、$d<2$，远处用其 (3)。$\mathcal D$ 对应真实格上零动量与轴向动量 $\sqrt u$ 的截断响应之差。近零的额外权还保证格距收敛。同一矩阵在热、磁场的局部导数展开中出现，无需给任一单点另赋接触值。

存在矩阵值正测度 $\rho$ 支于 $[c,\infty)$，使
$$
 \boxed{\quad
     L(v)=\int e^{-v\mu}\,d\rho(\mu),\qquad
     \mathcal D(u)=2u\int\frac{d\rho(\mu)}{\mu(\mu^2+u)} .
          \quad}
 \tag{1}
$$
这里正指半正定矩阵测度。实际在 $u\ge0,\ j\ge1$ 有
$$
            \boxed{\quad
               (-1)^{j-1}\mathcal D^{(j)}(u)
                    =2 j!\int\frac{\mu\, d\rho(\mu)}{(\mu^2+u)^{j+1}}
                      \ \succ 0 .
                     \quad}
 \tag{2}
$$
$\succ0$ 指每个非零实线性组合严格正，特别 $\mathcal D(u)\succ0$ 对 $u>0$ 成立。这一命题不把截断后的零动量有限部分误当作协方差。

## 半轴谱

任意 $v_i>0$，块矩阵 $L(v_i+v_j)$ 半正定。先在横向大方形上以其面积平方根归一作平面平均，格上把时间反射后的键起点按其实际位置取，使用齐次有限自由图站镜的反射正性。减均值及线性组合均允许。固定方形和一组正间隙送格距，错开一格的方向误差由[移点 (1)](point.md)消去。再送方形至全平面，指数尾允许取极限。面平均只在反射配对中作此操作，同一面上的热键平方不必在格距下一致有界。

给出单一谱测度的细节。在符号 $[v,a]$，$v>0,\ a\in\mathbb R^2$ 上以 $a^t L(v+w)b$ 作内积，模去零并完备化。平移 $S_d[v,a]=[v+d,a]$ 对称且形式为正，因可把 $d$ 平分。对任一有限组合 $\xi$，$\|S_d\xi\|^2\le\|\xi\|\|S_{2d}\xi\|$。由 $L$ 的指数尾，$\|S_{2^n d}\xi\|\le C_\xi e^{-c\,2^n d}$，故商上定义良好且 $\|S_d\|\le e^{-c d}$。连续性给强连续半群，生成元谱在 $[c,\infty)$。在时间 $v_0>0$ 的两个基向量上取矩阵谱测度，再乘 $e^{2v_0\mu}$ 即得 $\rho$，由半群关系与 $v_0$ 无关。送 $v_0$ 至零得 (1) 第一式。对任意实线性组合先用非负积分，再极化，由
$$
        2\int_0^\infty (1-\cos(\sqrt u\,v))e^{-\mu v}\,dv
                    =\frac{2u}{\mu(\mu^2+u)}
$$
得第二式，包含在 $\mu=\infty$ 方向的可积性。由谱下界得在复平面去掉 $(-\infty,-c^2]$ 后的全纯延拓。

## 两个通道都看得到

$L(v)$ 的磁磁项在 $v\downarrow0$ 有一致上盖。近区用横向积分 $\int_0^1 r^{1-2\beta}\,dr$，远区指数小。磁项在某个正时间严格正，由[截断二点下盖 (1)](massive.md)及零场升温下盖。热热项有
$$
        L_{11}(v)\ge c v^2 K_X(v e_1)
               \ge c' v^{2-2(2\alpha+\gamma)}
                      \longrightarrow\infty .
 \tag{3}
$$
这里积分横向半径 $v$ 的盘，用[两键 (3)](strict.md)、[滑动幂](input.md)。负场用翻号。因 $L(v)$ 自身半正定，任一非零热系数都使相应二次型随 $v\downarrow0$ 发散，磁系数任意固定。纯磁的二次型亦非恒零。因此无非零方向的谱测度恒零，得 (2)。

## 体方差有限与无限

若 $K_X$ 在零附近可积，则[校正压 (4)](excess.md)有
$$
     \operatorname{Hess}\Pi_X^{\rm int}
          =2\int\frac{d\rho(\mu)}{\mu}\succ0,\qquad
     \operatorname{Hess}\Pi_X^{\rm int}-\mathcal D(u)
          =2\int\frac{\mu\,d\rho(\mu)}{\mu^2+u}\succ0 .
 \tag{4}
$$
特别在非零场，其混合偏导的平方严格小于两对角偏导之积。由 (1) 沿 $u\uparrow\infty$ 的极限亦可读出 (4) 首式。反之若 $K_X$ 不可积，则 (3) 或[近距热比较](strict.md)给 $\mathcal D_{11}(u)\uparrow\infty$，并有精确的有限部读法
$$
   \boxed{\quad
    \lim_{u\to\infty}\left[
       \mathcal D(u)-e_t e_t^t\int_{|z|_\infty\le1}
                       (1-\cos(\sqrt u\, z_1)) K_X(z)\,d^3 z
                        \right]=\operatorname{Hess}\Pi_X .
                 \quad}
 \tag{5}
$$
此式在可积支同样成立。用[比热有限差 (1)](excess.md)的绝对收敛及 Riemann–Lebesgue 即得。只减临界的去心二点积分即可，未用微观方差极限。

## 两侧振幅

当 $K_X$ 可积，(3) 给任意紧参数区间中 $\mathcal U$ 内的热偏导二阶**一致**正下界，直接在小固定壳上用 (4) 的实空间热积分即可，GKS 使其它壳也非负。这里不要求离开 $\kappa\ge0,s=0$ 有统一正距。于是 $\kappa\mapsto\Pi_X^{\rm int}(\kappa,0)$ 也局部强凸，固定小正场先减去同一小正二次函数再送场至零。若同列还满足 D 且 $\Delta_\epsilon<3/2$，则 $\Pi_X^{\rm int}=\widehat\Pi$，因为单位立方内 $K_X$ 的积分为 $b/p$。由[温度两支 (3)](anomaly.md)与原点值、原点斜率均为零，得
$$
                         C_+>0,\qquad C_->0.
$$
$\Delta_\epsilon>3/2$ 时 (4) 不存在，不能用这个理由给有限部的振幅定号。
