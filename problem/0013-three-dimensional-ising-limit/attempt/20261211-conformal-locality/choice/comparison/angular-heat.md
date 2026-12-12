# 只用高处的表面响应选择全场

沿用[方向判据](angle.md)的记号。给每阶任取整数函数 $m_n(R)$，只要求 $m_n(R)/R\to\infty$。在该判据 (1) 中把 $U_n$ 换成[高处总响应](tail.md) $V_{m_n(R)}$，得到概率律 $\Pi^{\rm high}_{n,R}$。则原判据仍成立，也就是说只须这类高处响应的角分布沿两条几何列各自收敛，即有 Comparator C。这一版的正权还可以直接换成全格热系数
$$
                      L\left(\prod_j\sigma_{x_j}\right).            \tag{1}
$$
这些权的条件归一不需要知道 $P(1,R)$、磁单位或底键系数。取 $m_n(R)=\lceil R^2\rceil$ 时从高处权换成 (1) 的相对误差有一致正幂。这个判据仍缺所列角分布的收敛。

由[高处式 (1)](tail.md)，换成 (1) 只需取消一枚与构形无关的正常数。因此以下对 (1) 证明。

## 热矩的传递及解析性

取参考探针方差归一的切线 $X$。采用[热响应稿](../../../20261211-tangent-uniqueness/thermal/charge.md)的 $X_R=u_R\sigma_{\lfloor R\,\cdot\rfloor}$，$u_R\asymp1/g_R$，以及 $\lambda_R=L(X_R(\phi)^2)\asymp P(1,R)^{-1}$，$\phi$ 是该稿采用的固定非负光滑紧支概率窗。热泛函 $\Lambda_X$ 以 $\Lambda_X(X(\phi)^2)=1$ 归一。它在读固定有界区域的函数上有 $L^1$ 上盖。令
$$
                    T_{n,X}(\mathbf z)=\Lambda_X\left(
                                        \prod_j X(z_j)\right)
$$
先按紧支光滑测试理解。这个核在互异点有正的实解析代表，且沿取得 $X$ 的半径列，
$$
       \frac{u_R^n}{\lambda_R}
             L\left(\prod_j\sigma_{\lfloor R z_j\rfloor}\right)
                     \longrightarrow T_{n,X}(\mathbf z)             \tag{2}
$$
在所有分离紧集上一致收敛。

为证，取包含给定分离紧集的固定位置盒，远方读 $Y_M=X(\phi_{M e_1})^2$，$M$ 足够大。设
$$
      F_M(\mathbf z)=
          \frac{\operatorname{Cov}(\prod_j X(z_j),Y_M)}
               {\operatorname{Cov}(X(\phi)^2,Y_M)} .
$$
对格上对应比值，按[热响应稿 (6)](../../../20261211-tangent-uniqueness/thermal/charge.md)，它与 (2) 左边之差至多 $C M^{-\zeta}$。这里先将每枚近端格点按归一单位在独立的固定比例小盒投影，得到的整组函数绝对值至多常数，与远处的任何配对都未改变，故 $L$ 亦未改变。这样 (6) 的一阶绝对矩因子有统一上盖。

对每个固定 $M$，该比值收敛到 $F_M$。分离点矩可用[有号内点正则性](../../../20261211-tangent-uniqueness/fk/defect.md)传递。远窗内部两点接近时，近端各点先作上述分开投影，余下的二点或用 Wick，或直接以两枚远点的小缓冲得到 $C|u-v|^{-2\gamma}$ 可积上盖。分母的格上双侧界是 $P(R,\lfloor MR\rfloor)^2$，由[双臂下幂](../../../20261211-tangent-uniqueness/thermal/wedge.md)至少是 $c M^{-2(1+2\gamma)}$。于是 $F_M$ 一致 Cauchy，极限即 (2)，与测试意义的热矩相同。正下界来自[分离磁积热系数 (1)](heat.md)。

说明为何极限仍实解析。覆盖给定构形的一个小参数立方。可选三条线性无关的时间方向，每条与 $e_1$ 内积严格正，使近点在各方向投影都严格分开，远窗在所有近点之后。依[分离核稿](../../stress/kernel.md)的间隙坐标，在固定近端小立方上改变每一方向的近点投影间距。这里可从最远一端起固定其余点，每次移动一个近端前缀，所以远窗不必移动。近点间和最后一枚近点至远窗的间隙均有与 $M$ 无关的固定下界。对小磁窗采用分开的固定壳条件代表，真实上确界有统一常数，取窗至点时亦然。远窗平方只要求二阶范数，由 Wick 和平移不变性一致有界。对每一间隙用反射正半群的全纯延拓，再作同稿的 Chebyshev 系数估计。共同平移无需额外参数，每个方向移动所有近点的变量就是最后一个间隙。由此分子的 Chebyshev 系数至多 $C\rho^{-|\mathbf k|_\infty}$，$\rho>1$ 与 $M$ 无关。除以分母后，
$$
       |\widehat F_M(\mathbf k)|
                     \le C M^{2(1+2\gamma)}\rho^{-|\mathbf k|_\infty}.
$$
又 $F_M$ 与极限的实轴一致误差至多 $C M^{-\zeta}$。取 $M$ 为固定大常数乘 $\exp(c|\mathbf k|_\infty)$，$c>0$ 充分小，使两项同时指数小。这给 $T_{n,X}$ 的局部实解析性。

在任意固定互异构形 $\mathbf z$ 上，
$$
                  0<T_{n,X}(s\mathbf z)
                          \le C_{n,\mathbf z}s^{-n\gamma}
                                    \quad(0<s\le1).                 \tag{3}
$$
由 (2) 和[热系数上下界](heat.md)，左边可比于 $(g_{\lfloor sR\rfloor}/g_R)^n P(\lfloor sR\rfloor,R)$ 的子列量级，遂得此界。$T_{n,X}$ 无额外的对角接触项。确实，非负测试乘积的热矩均非负，由格上正性传递。可在固定紧盒上直接把相应非负格胞核视作测度。总质量由 $L/\lambda_R$ 的原格一阶绝对矩上盖和 Wick 控制。两枚腿落在同一或相邻边长 $\epsilon$ 小盒时，只需把两腿放到同一枚稍大的小盒 $B$，在其余腿使用整个固定大盒。对每个小盒用同一个泛函上盖及 Hölder，两枚小盒腿的代价至多 $C\epsilon^{6-2\gamma}$，其余固定。因此在 $O(\epsilon^{-3})$ 个小盒上求和仍趋零。可先固定 $\epsilon$ 再取 $R$ 足够大。格胞核的每个弱极限都以热泛函测试确定，由此无对角质量。

## 热泛函对分离组满足乘积求导公式

取 $k$ 个局部磁多项式 $B_1,\ldots,B_k$，各自翻号偶。把各组平移到 $D v_j$，写为 $B_{j,D}$，$v_j$ 是固定互异点。则
$$
  \lim_{D\to\infty}\Lambda_X\left(\prod_{j=1}^k B_{j,D}\right)
       =\sum_{j=1}^k\Lambda_X(B_j)
                                   \prod_{l\ne j} E B_l .           \tag{4}
$$
证明只需在格上将至少两组中心化的乘积估掉。各组在自己的归一化下有一致的一阶绝对矩。把一组中心化后传到半径 $c D R$ 的外圈，条件均值一致至多 $C P(R,\lfloor D R\rfloor)$，由[偶混合 (2)](../../../20261211-tangent-uniqueness/thermal/even.md)和固定倍径比较得到。所有外圈可分开，所以 $l\ge2$ 个中心化组的乘积在对任何更远磁测试时，都可换为这些条件均值的乘积。故 $L$ 也不变。新乘积支撑半径 $O(D R)$。由[热秩一 (2)](../../../20261211-tangent-uniqueness/thermal/rank.md)，其 $|L|/\lambda_R$ 至多
$$
    C \frac{P(1,R)}{P(1,\lfloor DR\rfloor)}P(R,\lfloor DR\rfloor)^l
                     \le C' P(R,\lfloor DR\rfloor)^{l-1}.
$$
送 $R\to\infty$ 后再增大 $D$，滑动幂保证该项趋零。单组沿整格平移不改 $L$，连续极限平移不变。展开乘积且 $\Lambda_X(1)=0$ 即得 (4)。

## 各阶分别失去比例仍能恢复磁律

若两条切线 $X,Y$ 在本页所取角分布上的极限相同，由 (2) 和 (3) 重复[球帽去径向积分](angle.md)的证明，得到
$$
              T_{n,X}=c_n T_{n,Y},\qquad 0<c_n<\infty
                                 \qquad(n\in\mathcal N).            \tag{5}
$$
共同平移不变性用的是 $L$ 的平移不变性。由无对角接触，这些相等式都可用于磁窗。

先说明仅在一个固定 $n\ge4$ 有 (5) 的结果。取非零非负光滑紧支窗 $f$，令 $v_X(f)=E X(f)^2$、$t_X(f)=\Lambda_X(X(f)^2)$，两者都严格正。令 $f_\epsilon(z)=\epsilon^{-3}f(z/\epsilon)$。由[热响应稿 (5)](../../../20261211-tangent-uniqueness/thermal/charge.md)和磁二点下盖，
$$
               t_X(f_\epsilon)/v_X(f_\epsilon)\longrightarrow0
                  \qquad(\epsilon\downarrow0)
$$
且 $Y$ 同理。给定 $n-2$ 阶齐次磁多项式 $A$，在其远处加一枚 $f_\epsilon$ 窗平方。由 (4)、(5) 得
$$
      \Lambda_X(A)v_X(f_\epsilon)+E_X A\,t_X(f_\epsilon)
         =c_n\left[\Lambda_Y(A)v_Y(f_\epsilon)
                                   +E_Y A\,t_Y(f_\epsilon)\right].
$$
另取一个两侧热矩均为正的 $A_0$，例如一枚非零非负窗的 $n-2$ 次幂。分别在等式两端除以用 $A_0$ 替代 $A$ 时的对应量，再令 $\epsilon\downarrow0$。可知 $\Lambda_X(A)/\Lambda_X(A_0)=\Lambda_Y(A)/\Lambda_Y(A_0)$，即 (5) 在 $n-2$ 阶也成立。迭代得到全部低偶阶的比例。

现在对每个已知比例的 $2m$ 阶，把 $m$ 个 $X(f)^2$ 彼此平移到远处，由 (4) 和 (5)，
$$
       \frac{t_X(f)}{t_Y(f)}
            \left(\frac{v_X(f)}{v_Y(f)}\right)^{m-1}=c_{2m}.
$$
只用两个不同的 $m$ 相除，即知 $v_X(f)/v_Y(f)$ 与 $f$ 无关。由紧支窗逼近参考窗，方差规范令此比值为一。再取 $f=\phi$，热泛函的规范给 $c_{2m}=1$ 于全部所用阶数。于是 $t_X(f)=t_Y(f)$。

最后任取一个偶阶齐次磁多项式 $B$，次数为 $2p\le n-2$。再添一份远离 $B$ 的 $\phi$ 窗平方。令 $v=v_X(\phi)=v_Y(\phi)>0$。由 (4)、(5)，
$$
     \Lambda_X(B)+E_X B/v
               =\Lambda_Y(B)+E_Y B/v .
$$
由 $2p$ 阶比例为一，故 $E_XB=E_YB$。这说明单独一个固定偶阶 $n\ge4$ 的角分布就决定直到 $n-2$ 阶的磁矩。让 $n$ 在 $\mathcal N$ 取任意大值，任意阶矩相同，由 Wick 与指数矩确定全场律。故与[方向判据](angle.md)相同，只用两条几何列，各自证明本页方向分布收敛就够。
