# 两层相交的薄片具有统一指数矩

ising-04，Lacia。采用 [相对形状](shape.md) 与 [单层撤球](scalar.md#极限与均值) 的候选输入，特别是 [四标换源 (2)](../../20261211-tangent-uniqueness/core/bilayer.md#正场中至少有一条腿不接鬼)。$X,Y$ 是题定模型两枚独立的实际磁切线，允许固定正单位。

## 结论

取 $R,L\ge1$，$\lambda>0$ 固定。令 $B$ 为 $[0,L]^3$ 内任意长方体，坐标为 $(x,y,z)$，
$$
      W=\int_B X(x/R,y,z)\,
                    Y(\lambda x,\lambda y/R,\lambda z)\,dx\,dy\,dz .
$$
可分别平移两层。按 [双线性积分](../relative/continuity.md#有界域和自由耗尽) 的二次极限解释。存在 $C<\infty$ 与 $d<\infty$ 使
$$
       \boxed{\qquad
        \log E e^{q |W|}\le C(1+L+q)^d,\qquad q\ge0 .
             \qquad}                                                \tag{1}
$$
常数不依 $R$、长方体位置或边长，可在 $\lambda$ 的正紧段一致。虽然每层各自越来越薄，这里仍是两枚相互独立的三维场。各自二点核在所压坐标中的平方行和未必一致有界。

## 两份不同方向的积分

设 $\beta<3/4$ 为滑动上幂。令
$$
   k_1(\mathbf r)=1+|(y,z)|^{-2\beta},\qquad
   k_2(\mathbf r)=1+|(x,z)|^{-2\beta}.
$$
按有界单位与固定线性换元，两层未交互二点分别受 $C k_i(\mathbf r-\mathbf s)$ 上盖。原格也成立，因核按物理距离截在格宽处只会减少上盖，两个未压坐标已够。两个积分界是
$$
 \begin{aligned}
   &\sup_{\mathbf a,\mathbf b}\int_{[0,L]^3}
                   k_1(\mathbf r-\mathbf a) k_2(\mathbf r-\mathbf b)\,d\mathbf r
                                                   \le C(1+L)^3,\\
   &\sup_{\mathbf a}\int_{\substack{\mathbf r\in[0,L]^3\\
                   |P_i(\mathbf r-\mathbf a)|<\delta}}
                  k_i(\mathbf r-\mathbf a)\,d\mathbf r
                                                   \le CL\delta^{2-2\beta}
                                  \qquad(0<\delta\le1).
 \end{aligned}                                                       \tag{2}
$$
$P_i$ 是 $k_i$ 用到的二维投影。第一式中先在 $y,x$ 分别积分，各自上盖为 $C(L+|z-a_z|^{1-2\beta})$ 与 $C(L+|z-b_z|^{1-2\beta})$。再在 $z$ 用 Cauchy，因 $2(1-2\beta)>-1$ 得证。第二式是二维径向积分。

## 大正场吸收

按 [原双层压强 (5)–(8)](../gradient/layer.md#全部格宽共用的层间二点界) 先取有限格。只在 $B$ 两层加共同正场及交互，积分一律在上述未除 $R$ 的坐标。取 $q\ge1$，$0\le s\le q$ 是实际耦合强度。记 $Q_s,C_s,m_s$ 为二点、截断、均值，含两个层号。先在 $s=0$ 用场强 $2H$，有
$$
           \sup m_0(2H)\le M=C\rho^{-\beta}+CH L\rho^{2-2\beta}.
$$
确实在原生半径 $\rho$ 的球内撤掉场时，中心均值只用全正边界。恢复时被撤区域在本层投影坐标的半径至多 $C_\lambda\rho$，用 (2) 次行及 GHS 即可。取格距足够小，或在格宽大于 $\rho$ 的情形直接用场单位上界。选择 $0<\rho\le1$ 足够小、$H$ 足够大，使 $M/H\le\epsilon/q$，其中 $\epsilon$ 为固定小常数。$\rho^{-1},H,M$ 都只需是 $1+L+q$ 的多项式量级。

沿 $h=2H-2Ms$ 的共同场方向用 GHS，先验 $m_0\le M$ 保持，因耦合的均值导数被 $C_s$ 作用到交换后的均值列上所盖，场方向导数为 $C_s\mathbf1$。故在固定场强 $H$ 时，均值至多 $M$，截断的每行积分至多 $\epsilon/q$，由共同场凹性。固定这个场强。记
$$
       E_*=\sup_{s\in[0,q],\,\mathbf r,\mathbf r',\,i,j}
                   (Q_s^{ij}-Q_0^{ij})(\mathbf r,\mathbf r').
$$
GKS 和 GHS 给 $0\le C_s^{ij}\le Q_s^{ij}
 \le C\delta_{ij} k_i+M^2+E_*$，$\delta_{ij}$ 为 Kronecker 符号。

对 $Q_s$ 用四标换源，
$\partial_s Q_s\le C_s J Q_s+Q_s J C_s$，$J$ 交换物理层。对每一个积分，$Q_s$ 的常数部分只付 $(M^2+E_*)\epsilon/q$。有奇性的部分只会在 $Q_s$ 两个指标同时为同一层时出现。如果乘它的 $C_s$ 也有同层奇性，那么一定来自**另一层**，因为中间隔着 $J$。在 $Q_s$ 上盖所用投影的半径 $\delta$ 内，以 (2) 两式给出总上盖
$$
              C(1+L)^3+C(M^2+E_*)L\delta^{2-2\beta}.
$$
外面只需 $C\delta^{-2\beta}\epsilon/q$。求和再对 $s$ 积分，得到
$$
       E_*\le C\left\{q(1+L)^3+\epsilon\delta^{-2\beta}
                    +(\epsilon+q L\delta^{2-2\beta})(M^2+E_*)\right\}.
$$
先选小的固定 $\epsilon$，再使 $\delta^{-1}$ 为足够大的多项式，吸收 $E_*$。这给两份不同物理层间的二点 $Q_s^{12}$ 一致的多项式上盖。由 GKS 可去掉正场。

对 $s$ 从零到 $q$ 积分，原格上 $\log E e^{q W}$ 受固定多项式控制。送宿主和网格到各自实际切线时 $R,L$ 均已固定，故普通三维二次积分传递适用。由两层独立和翻号，对 $e^{q|W|}$ 最多多付系数二，得 (1)。$q<1$ 用单调性补齐。

**适用几何。** 若 $X$ 用原坐标，$Y$ 用 $\lambda\,\operatorname{diag}(R,1/R,1)$，两方各一枚原生边长 $L$ 的立方在物理空间中的交集是长方体。把物理第一坐标乘 $R$，三边均至多 $C_\lambda L$，物理交叠积分即为 $W/R$。因此 (1) 可以同时支付同一枚胞的许多不同对侧邻胞。
