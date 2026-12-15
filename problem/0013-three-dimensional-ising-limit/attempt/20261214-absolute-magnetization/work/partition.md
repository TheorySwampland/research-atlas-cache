# 把方差分到所有反馈水平

沿用[反馈对偶 (1)–(8)](feedback.md)。本篇只需零场有限自由铁磁图或其自由耗尽极限，在有限站点测非负窗 $f$。写 $U_f=\sum_i f_i\sigma_i$，$Q(f,g)=E U_f U_g$，$Q(f)=Q(f,f)$。保留原始振幅。若采用带 $a^3$ 的格窗，就把这一因子并入 $f$。

## 每档都是保序的凸读数

取 $P(h)=\log E e^{U_h}$、$m=\nabla P$、$\Gamma=\nabla^2P$，设
$$
     D(h)=P(h)-\tfrac12 h\cdot m(h),\qquad
     S_c(f)=1/t,\qquad D(tf)=c,\quad c>0 .
$$
对零窗令 $S_c=0$。由 GHS，$D$ 逐项非减，因为 $2\nabla D=m-\Gamma h\ge0$。沿任意非零正射线，$D$ 从零严格增加到无穷。下文使用[有场协方差的矩阵比较](../../20261211-tangent-uniqueness/scale/spectrum.md#非均匀场的矩阵正性)的有限图部分。该推导对两个辅助点的零场四阶型取 Schur 补，由 Ding–Song–Sun 的零场协方差上盖得到 $0\preceq\Gamma(h')\preceq\Gamma(h)$ 于 $0\le h\le h'$。不涉及后续的临界谱估计。于是
$$
    2\nabla^2 D(h)=-\left.\frac{d}{ds}\Gamma(sh)\right|_{s=1}
                        \succeq0 .                                 \tag{1}
$$
故 $S_c$ 是正齐次、凸、逐项非减的函数，其单位下水平集是 $D\le c$。由逐项 GHS，(1) 中每个矩阵元也非负，故 $D$ 有递增差。

## 方差的等距分解

记 $N_c(f)=\mathcal N_c(U_f)$。由[最优射线 (5)](feedback.md#两个互为对偶的磁化单位)的包络导数，
$$
    \partial_c N_c(f)^2=-2 S_c(f)^2,\qquad
       \boxed{\quad N_c(f)^2=2\int_c^\infty S_y(f)^2\,dy,\qquad
                       Q(f)=2\int_0^\infty S_y(f)^2\,dy .\quad}        \tag{2}
$$
无穷端用有界磁化和 $2(t\|U_f\|_\infty-c)/t^2\le\|U_f\|_\infty^2/(2c)$，零端用 $P(tf)/t^2$ 非增及其零点极限。因而每个可测集合 $I\subset(0,\infty)$ 的
$$
                 N_I(f)=\left(2\int_I S_y(f)^2\,dy\right)^{1/2}
$$
均正齐次、凸且保序，三角不等式由积分二范数给出。特别地，$Q-N_c^2$ 与 $N_c^2$ 同时凸，而 $N_c^2$ 的 Hessian 在二次型序下随 $c$ 非增。直接对最优根求导可核对
$$
 \tfrac12\nabla^2 N_c(f)^2
       =\Gamma(h)+\frac{vv^\top}{f\cdot v},\qquad
         h=tf,\quad v=m(h)/t-\Gamma(h) f .                          \tag{3}
$$
确实 $\nabla N_c^2=2m(h)/t$，$d\log t=-v\cdot df/(v\cdot f)$。特别 (3) 逐项非负，在严格正锥上的二次型介于零和 $G=\Gamma(0)$ 之间。上界还可由 $v=(\int_0^1\Gamma(sh)\,ds-\Gamma(h))f$ 及 Cauchy–Schwarz 直接推出。

(2) 是每一窗上范数的精确恒等式，并非线性等距嵌入。对两个正窗有
$$
  Q(f,g)\le 2\int_0^\infty S_y(f) S_y(g)\,dy,\qquad
  2\int_0^\infty |S_y(f)-S_y(g)|^2\,dy\le Q(f-g).                    \tag{4}
$$
第一式将 $S_y(f+g)\le S_y(f)+S_y(g)$ 平方代入 (2)，第二式展开平方。没有把有号差窗的 $S_y$ 当作正锥凸函数来用。

## 一次空间平均的费用恰好是二阶损失

设 $f_\alpha$ 是若干非负窗，$\bar f=E_\alpha f_\alpha$ 为确定平均，$E_\alpha$ 与自旋无关。由 (1)–(2) 得
$$
  \begin{aligned}
       E_\alpha Q(f_\alpha)-Q(\bar f)
       &=2\int_0^\infty\!\left[
          \operatorname{Var}_\alpha S_y(f_\alpha)
          +(E_\alpha S_y(f_\alpha))^2-S_y(\bar f)^2
                                \right]dy .                        \tag{5}
  \end{aligned}
$$
两项逐档非负。取同一无限原格上的平移混合 $g=\mu*f$，每份平移有相同读数，第一项为零。故对任意 $I$，
$$
     0\le N_I(f)^2-N_I(g)^2\le Q(f)-Q(g).                            \tag{6}
$$
特别地，对连续时间格热核轨道 $f_s=e^{-sL}f$，$L$ 为非负格 Laplace 算子，(6) 在任意两个热时间都成立。映射 $I\mapsto N_I(f_s)^2-N_I(f_t)^2$ 是非负测度，总质量恰为 $Q(f_s)-Q(f_t)$。可取 $I$ 为任意随半径选择的同一档带。这里的 $f$ 允许任意非负位置表，无需球对称或小扰动。无限可和的窗由截断和 (4) 传递。核的相对位移次数可以无穷，整个不等式不付累计格距误差。

对于 $I=[c,\infty)$，由 (3) 导出方向斜率
$$
  -\partial_s N_c(f_s)^2
       =2\, m(t f_s)\cdot L f_s/t ,
$$
其中 $t$ 是 $s$ 所在点的最优强度。按每条无向格边计一次，右边等于
$$
  \frac{2}{t}\sum_{\langle i,j\rangle}
              (m_i-m_j)((f_s)_i-(f_s)_j).
$$
各边的乘积不要求非负，非负性适用于求和及任意两档尾差。若 $\mu$ 是有限格的对称平移热核，上述结论逐字成立；此处用平移不变性，不能直接换成自由盒边界。

## 增键也可分档

另用同题的[实轴两份正测度 (3)](../../20261211-ising-c4-09/deform/major.md#零点和微分)及其所列的 [Lee–Yang 输运](../../20261211-ising-c4-09/deform/transport.md#正实部与射线表示)。对任意固定正窗，
$$
  r_{ij}(t f)=\langle\sigma_i\sigma_j\rangle_{t f}
                  -\langle\sigma_i\sigma_j\rangle_0,\qquad
  \partial_{J_{ij}}D(t f)
        =r_{ij}(tf)-\tfrac12 t\partial_t r_{ij}(tf)\ge0 .           \tag{7}
$$
因为 $r_{ij}(tf)/t^2$ 是两个关于 $t^2$ 的非负 Stieltjes 函数的乘积。先对严格正窗、有限连通图使用，在零坐标和断开图上连续逼近。这一步固定实外场而非端点配额。沿逐边有序的图 $A\ge B$，(7) 与 $D$ 的径向单调性给 $S_y^A(f)\ge S_y^B(f)$ 对所有 $y>0$。由 (2)
$$
           0\le N_I^A(f)^2-N_I^B(f)^2\le Q_A(f)-Q_B(f).              \tag{8}
$$
若新增边的两个端点都在严格正窗中，沿有限连通图的正长度改动，(7) 的正测度给严格号，因非零有界实磁化在大强度下不可能是线性的。

## 任意宽度之间的归一误差

对非零窗置 $\omega_f(dy)=2 S_y(f)^2dy/Q(f)$。由 (2) 它是概率。设 $f,g$ 是同一窗沿格热流的任意两时刻，或者是同窗在有序图中的读数，采用 $S_y(f)\ge S_y(g)$ 这个方向，则
$$
 \begin{aligned}
   \omega_f&=\frac{Q(g)}{Q(f)}\,\omega_g+
            \left(1-\frac{Q(g)}{Q(f)}\right)\mu_{f,g},\\
   \|\omega_f-\omega_g\|_{\rm TV}
       &\le 1-\frac{Q(g)}{Q(f)} .                                   \tag{9}
 \end{aligned}
$$
当 $Q(f)>Q(g)$，$\mu_{f,g}$ 是 (6) 或 (8) 的损失测度归一化；相等时两律相同。TV 用事件上确界。求和时按实际未归一方差的下降量加权，互相衔接的区间严格相加。如果先除以各自的方差，这一单调性就不再可见。

该界正好指出所缺的相对估计。任意大半径比下，(9) 的右边可以趋近一。要使同一窗的标准化形状稳定，需要损失分布趋近留下的分布，或有足够的跨区间带号抵消。证明每档损失非负本身不足以得到这一点。
