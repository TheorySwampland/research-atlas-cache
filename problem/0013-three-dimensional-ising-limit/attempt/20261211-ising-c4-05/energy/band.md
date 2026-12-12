# 零动量环带和与应力迹的谱恒等式

**ising-c4-05，条件证明。** 用[零动量空间 (1)–(4)](zero.md)、[伸缩期望 (1)、(4)](trace.md)、t13t [二次权 (3)](../../20261211-conformal-locality/choice/comparison/quadratic.md)、[质量谱 (5)](../../20261211-conformal-locality/choice/comparison/mass.md)及其输入。以下先固定一条实际切线 $X$。沿用 $\mathcal K_0,\Lambda,C_s,Z_s=\Lambda^{-1} C_s$，并取 $\chi\ge0$，$\sum_{j\in\mathbb Z}\chi(2^j r)=1$。$s$ 沿 $2^{\mathbb Z}$ 取值。以 $\Theta_t\in\mathcal K_0$ 记高度 $t$ 的迹点真面预测，$t>0$，则 $e^{-u\Lambda}\Theta_t=\Theta_{t+u}$。设
$$
   k_X(t)=2\pi\int_t^\infty r b_X(r)\,dr,\qquad
   (\Theta_t,\Theta_u)_0=k_X(t+u).
$$
第二式由平移和与真面分隔给出。写 $\Theta_0$ 表正紧谱段上的向量 $e^{t\Lambda}\Theta_t$，不取其全空间范数。

## 结论

对任一闭正紧谱段 $I\subset(0,\infty)$，$\Pi_I=\mathbf1_I(\Lambda)$，有绝对范数收敛
$$
 \boxed{\qquad
           \sum_s\Pi_I Z_s=-2\Pi_I\Lambda^{-2}\Theta_0 .
 \qquad}                                                           \tag{1}
$$
对全部二幂 $0<h\le R$ 和所有实际切线一致地，
$$
 \boxed{\begin{aligned}
  \left\|\sum_{h\le s\le R}Z_s\right\|_0^2
             &=\frac{\pi}{3}\int_h^R r^5 b_X(r)\,dr+O(1),\\
  \left\|\sum_{h\le s\le R}Z_s\right\|_0^2
             &\asymp 1+\int_h^R r^5 b_X(r)\,dr .
 \end{aligned}}                                                    \tag{2}
$$
因此每个单独环带有一致正下盖。尺度律对应于 (1) 右端在所有正紧谱段精确为零，此时每段部分和的范数一致有界。单独的部分和有界只控制这条切线的总迹积分有限，未证明等价于尺度律。

## 二幂谱段

令 $\Pi_v=\mathbf1_{[1/v,\,2/v)}(\Lambda)$，$v\in2^{\mathbb Z}$。有
$$
 \|\Pi_v Z_s\|_0\le C\min\big((s/v)^\eta,v/s\big),\qquad
 \|\Pi_v\Lambda^{-2}\Theta_0\|_0\le C .                            \tag{3}
$$
首式在 $s\ge v$ 用 $\|C_s\|_0\le C/s$，$s\le v$ 用[零动量估计 (1)](zero.md)于 $t=v$，在该谱段撤去正时间传播只付常数。次式用 $v^2\|\Theta_v\|_0=v^2\sqrt{k_X(2v)}\le C$。特别 $\sum_j |(Z_s,Z_{2^j s})_0|\le C$，还有指数衰减的余尾。

对任意正高度 $t$，
$$
             \sum_s e^{-t\Lambda} C_s=-2\int_t^\infty\Theta_u\,du .
                                                                    \tag{4}
$$
两端在 $\mathcal K_0$ 绝对收敛。确实左端按零动量估计对 $s\le t$ 的费用至多 $C t^{-1}(s/t)^\eta$，$s>t$ 至多 $C/s$。右端用 $\|\Theta_u\|_0\le C/u^2$。

核对 (4) 的配对。取任一有界中心化偶局部面函数 $G$，移到高度 $t$ 后记为 $F$。由[伸缩稿 (4)](trace.md)及平移，写 $d=|x-y|$，
$$
       (C_s,e^{-t\Lambda}G)_0
             =\iint d^2\chi(d/s) Q_F(x,y)\,d^2x\,d^2y .
$$
确实有限方片平移和的配对中，平移差的权是两片相交面积除以面积，趋向一。水平平移变换使 $\omega_s$ 积出总质量一，[镜奇消去 (1)](cancellation.md)的 $d^2 |Q_F|$ 可积性允许交换积分和极限。求和得到 $-E D u_F$。按[伸缩判据 (1)–(2)](../../20261211-conformal-locality/choice/comparison/generator.md)中同一守恒计算，
$$
              E D u_F=2\int_t^\infty(\Theta_u,G)_0\,du .
$$
这里直接以 $G$ 代替该稿的外端迹点。具体地 $\sum_a\int y_a\langle T_{3a}(y,-u)G\rangle d^2y$ 对 $u$ 的导数为负的切向迹配对，$T_{33}$ 的常权配对由平移 Ward 为零。积分无穷远边界消失，因为应力壳代表上盖 $C r^{-3}$ 还可用翻号偶混合多得 $C_G r^{-2\alpha}$，$r\asymp |y|+u$，水平一次权允许。于是有 (4)。投至 $I$ 并除以 $\Lambda e^{-t\Lambda}$，结合 (3) 得 (1)。

## 一份有界的差

取
$$
       Y_s=-2\Lambda^{-2}(\Theta_s-\Theta_{2s}),\qquad
       W_s=Z_s-Y_s .
$$
这里 $Y_s$ 的差在同一谱段上先取，因子 $e^{-s\lambda}-e^{-2s\lambda}$ 给出 $\min(s/v,C e^{-s/v})$，$\lambda\in[1/v,2/v)$。所以 $Y_s$ 是真实向量并满足 (3) 首式。由 (1)，$\sum_s \Pi_v W_s=0$。在每一谱段定义
$$
               \Pi_v T_s=\sum_{u\le s}\Pi_v W_u
                              =-\sum_{u>s}\Pi_v W_u .
$$
$v\ge s$ 用第一式，$v<s$ 用第二式，均有 $\|\Pi_v T_s\|_0\le C\min((s/v)^\eta,v/s)$。故 $\sup_s\|T_s\|_0\le C$，且
$$
    \sum_{h\le s\le R} Z_s
          =-2\Lambda^{-2}(\Theta_h-\Theta_{2R})+T_R-T_{h/2}.         \tag{5}
$$
右端前项在每一谱段范数有固定上盖，其余两项连各谱段范数的和也有固定上盖。故取平方时端点项只付 $O(1)$。

在 $\Theta_0$ 生成的谱空间记质量测度为 $\eta_0$，$k_X(t)=\int e^{-t\lambda}d\eta_0(\lambda)$，$\eta_0([0,M])\le C M^4$。故
$$
 \begin{aligned}
 \|-2\Lambda^{-2}(\Theta_h-\Theta_{2R})\|_0^2
   &=4\int (e^{-h\lambda}-e^{-2R\lambda})^2\lambda^{-4}\,d\eta_0\\
   &=\tfrac23\int_h^R t^3 k_X(t)\,dt+O(1)\\
   &=\tfrac\pi3\int_h^R r^5 b_X(r)\,dr+O(1).
 \end{aligned}
$$
第二行因前两积分的倍率函数
$(e^{-h\lambda}-e^{-2R\lambda})^2$ 与 $\tfrac16\int_{h\lambda}^{R\lambda}u^3e^{-u}du$ 均可换成区间 $[1/R,1/h]$ 的示性函数，差额在两端按二幂有正幂和。第三行交换 $r,t$ 积分，端点由 $b_X(r)\le C r^{-6}$ 控制。证 (2) 首式。

## 防止部分和趋于零

用 $h$ 作长度单位，所有 $Z_s$ 的内积保留，以 $s/h$ 重标。故只需 $h=1$。取固定非负光滑紧支面窗 $\varphi$，在半径 $4$ 的圆盘内恒一，令 $G=\xi(\varphi)^2-E[\xi(\varphi)^2]$。则
$$
 (C_s,G)_0=\iint d^2\chi(d/s)\varphi(x)\varphi(y)
                    \frac{-K_X'(d)}{d}\,d^2x\,d^2y\ge0,
                   \qquad (C_1,G)_0\ge c>0 .                       \tag{6}
$$
由 ising-c4-03 [面上密度 (1)](../../20261211-ising-c4-03-even-channel/plane/score.md)对二次磁窗得到，平移积分后两项相同。$\chi$ 支撑离零有正距，$K_X$ 为磁二点，固定倍割线和滑动幂给严格下盖。

$\|G\|_0\le C$，且 $\|e^{-t\Lambda}G-G\|_0=o(1)$ 对切线一致。确实两水平片的该磁窗差在原二次范数一致趋零，由二点的局部可积统一上盖及离零导数上盖。用 Wick 高矩和插值得平方窗之差仍在二次空间趋零。对这个在固定三维盒内的差用[平移和 (2)](zero.md)，再给出底面，得所述极限。由于 $\sum_{s\ge1}\|C_s\|_0\le C$，固定足够小的 $t>0$ 后，对所有 $R\ge1$，
$$
 \left(\sum_{1\le s\le R} Z_s,\ \Lambda e^{-t\Lambda}G\right)_0
       =\left(\sum_{1\le s\le R} C_s,\ e^{-t\Lambda}G\right)_0
       \ge c/2 .
$$
另一向量范数至多 $C/t$，即得一致下盖，与首式合用证 (2) 次式。这里没有对大范围正、负的交叉项作定号假设。

## 与轨道平均的关系

对每个固定 $s$，(1)、(3) 还给
$$
       \sum_u (Z_s,Z_u)_0
          =-\int_0^\infty t^2\mathcal B_X(t;w_s)\,dt,
          \qquad w_s(d)=d^2\chi(d/s).                              \tag{7}
$$
确实 $\mathcal B_X(t;w_s)=(C_s,\Theta_t)_0$，用 (4) 证明中的平移配对。逐谱段 $-2(Z_s,\Lambda^{-2}\Theta_0)_0$ 相应的积分公式即 (7)，交换由 (3) 及每段的 $\lambda^{-4}$ 质量上盖。若采用[轨道平均 (1)、(7)–(8)](../average.md)的额外前提，得到
$$
                \int \left[\sum_u(Z_s,Z_u)_0\right]\,dm(X)
                                      =\frac{\pi}{3}\log 2 .
$$
方括号内先对每个 $X$ 求和。未把可能的无穷质量同求和任意调序。即使每份 $\|Z_s\|_0$ 都有正下盖，仍可能在跨尺度求和中消去。关键问题变成能否使 (1) 左侧在每一正紧谱段趋零，或至少迫使 (7) 的平均不正。
