# 一条邻近短键对远端磁系数的影响

在三维最近邻临界零场全格自由态中记 $G(x,y)=E\sigma_x\sigma_y$，$q_r=G(0,re_1)$，$g_r=\sqrt{q_r}$，$p_r=P(1,r)$ 如[热秩一稿](../../../20261211-tangent-uniqueness/thermal/rank.md)。用[有号磁投影](../../../20261211-tangent-uniqueness/higher/signed.md)
$$
                  \ell(F)=\lim_{|y|\to\infty}
                              \frac{E[F\sigma_y]}{G(0,y)} .
$$
令 $e$ 为任一最近邻边，$x$ 为其一端，$\varepsilon_e$ 为端点自旋积，$r=|x|_\infty$。则对充分大 $r$，
$$
    \boxed{\quad
    \ell\big(\sigma_0(\varepsilon_e-E\varepsilon_e)\big)
                       \asymp p_r .\quad}                           \tag{1}
$$
实际在 $|y|_\infty\ge C r$ 时，已有
$$
               \operatorname{Cov}(\varepsilon_e,\sigma_0\sigma_y)
                               \asymp p_r G(0,y).                   \tag{2}
$$
这一处要将磁对的一枚标记放到任意远处，单用固定比例的四标记下界会留下一个随最远距离变化的常数。

## 反向正消息

取 [热正锥](../../../20261211-tangent-uniqueness/thermal/cone.md)的公比 $D$，以 $x$ 为心取半径 $s_j=D^j\in[r/(8D),r/8]$ 的格面 $\Sigma_j$。记
$$
       f=\sigma_0\sigma_y/G(0,y),\qquad
       F_j=E[\mathcal I f\mid\Sigma_j],
       \qquad \mathcal I f=(f(\sigma)-f(\tau))/\sqrt2 .
$$
右侧给定两副本的格面。$F_j\in\mathscr C_j^-$，因为两个标记均在外侧，固定域标后 $\mathcal I f$ 的符号系数非负。且 $\|F_j\|_\infty\le C$。确实，给定 $\Sigma_j$ 的任意图样，$\sigma_0,\sigma_y$ 的条件协方差在零与 $G(0,y)$ 之间，由 FKG、DSS 和补图。其条件均值的绝对值由该面全正的磁化上盖，分别至多 $C g_r$、$C G(0,y)/g_r$。后一项使用[完整缓冲中的单盒去接线](../../../20261211-tangent-uniqueness/harnack/extension.md)，把该面先扩大为完整小盒。取 $|y|_\infty/r$ 充分大，保证去接线所需固定倍数缓冲。

有统一 $c>0$ 使
$$
                       \|T_{j-2,j}^*F_j\|_2\ge c .                 \tag{3}
$$
在 $Q_{s_{j-2}/2}(x)$ 内沿朝向原点和背离原点的方向，各取一枚半宽 $\delta r$ 的小体窗 $U,V$，中心距 $x$ 为 $s_{j-2}/4$，取整。取 $\delta$ 充分小且固定。对 $u\in U,v\in V$，有
$$
       G(0,u)-G(0,v)\ge c q_r,\qquad
       |G(u,y)-G(v,y)|\le C(r/|y|_\infty)G(0,y).
$$
首式可直接由[二点切线的径向性与二阶差分](../../../20261211-tangent-uniqueness/scale/plane.md)及轴向凸性得到。任一径向极限 $k$ 在相关正紧区间上有一致严格负的割线斜率，因为在固定更远半径上依滑动幂至少跌去当前值的一半，再用凸性。两窗的欧氏半径相差固定正数乘 $r$，若原格不成立则抽列到该极限矛盾。第二式直接用全格一阶差分。

增大 $|y|_\infty/r$ 的固定下限，按[磁行列式下界](../../../20261211-tangent-uniqueness/harnack/surface.md)得
$$
  \operatorname{Cov}(\sigma_u\sigma_v,\sigma_0\sigma_y)
       \ge |G(0,u)G(v,y)-G(0,v)G(u,y)|\ge c q_r G(0,y).
$$
以两窗自旋均值之积除以 $q_r$，对该变量作 $\mathcal I$。所得变量的二阶范数由 Wick 及固定倍距比较一致有界，与 $\mathcal I f$ 的配对至少为 $c$。沿 $\Sigma_{j-2}$ 分隔即得 (3)。

## 由正配对传到短键

用[归一化热传递及其严格配对 (2)](../../../20261211-tangent-uniqueness/thermal/contraction.md)，终点 $N=j$，写 $S_{ab}=(\rho_b/\rho_a)T_{ab}$，$\rho_b/\rho_a\asymp P(s_a,s_b)^{-1}$。对任意充分大 $i$，置
$$
                  X_i=E[\mathcal I\varepsilon_e\mid\Sigma_i]/p_{s_i}.
$$
有 $X_i\in\mathscr C_i^+$ 及 $\|X_i\|_2\le C$，由[热偶响应上界](../../../20261211-tangent-uniqueness/thermal/even.md)。同时
$$
             \|S_{i,i+2}X_i\|_2\ge c
$$
由[固定比例分离](../../../20261211-tangent-uniqueness/thermal/separation.md)用其标准外磁对测试，再用 $p_{s_{i+2}}/p_{s_i}\asymp P(s_i,s_{i+2})$。取严格配对中与以上界和 (3) 相应的固定块长 $m$。令 $i=j-m$，则
$$
                    c\le\langle S_{ij}X_i,F_j\rangle\le C .
$$
还原倍数，用 $p_{s_i}P(s_i,s_j)\asymp p_r$ 即得 (2)。使 $y$ 趋于无穷得到 (1)。全程可固定 $r$ 后再放远 $y$，不取相关的对角子列。
