# 在真实方差完备化中辨认普通磁源

ising-c4-04，Lacia。固定三维最近邻单位耦合、精确临界、零场、无限体积自由态。下面对任意方差归一实际切线 $X$ 证明强实场压力的变分极限。可另乘任意固定正常数。此处一律不假设纯幂、正则变化或二点已经选定。

## 输入

* t13s [严格滑动幂 (2)](../20261211-tangent-uniqueness/rigidity/upper.md)、[有号次高斯 (1)](../20261211-tangent-uniqueness/rigidity/subgaussian.md)、[正场上盖 (1)](../20261211-tangent-uniqueness/field/positive-field.md)、[分离块双向密度比 (3) 后](../20261211-tangent-uniqueness/box/posterior.md)。
* [二点谱比较](../20261211-critical-magnetic-path/paper/scale.tex)及[谱极限](../20261211-critical-magnetic-path/paper/energy.tex)。若 $G(z)=E\sigma_z\sigma_0$，$g_s=\sqrt{G(\lfloor s\rfloor e_1)}$，$a,b$ 是上面滑动幂给出的 $1/2<a\le b<3/4$，则对 $1\le r\le R$，
  $$
       c(r/R)^b\le g_R/g_r\le C(r/R)^a,\qquad
       A_R\asymp R^3 g_R,\qquad A_R^2=\operatorname{Var}\sum_z\psi(z/R)\sigma_z .
  $$
  $\psi$ 是固定高斯探针。沿给出切线的列，任意固定 $s>0$ 的 $g_{sR}/g_R$ 与 $v(s)=\sqrt{K_X(se_1)}$ 可比，其中 $K_X$ 为协方差核。谱密度 $k_X(\xi)\asymp |\xi|^{-3}v(1/|\xi|)^2$ 几乎处处，常数与 $\xi$ 无关。这些比较只须先固定任意有限个尺度再取极限。

按同题候选推导引用，未独立核验上游全部证明。另用原格 FKG、GHS 与翻号对称性。[t13s 固定磁化稿](../20261211-tangent-uniqueness/rigidity/mean.md) 以前对同一纯幂协方差用磨光排除有界支撑读数。这里要找出强场主项在全部广义方向上的下半连续松弛。

## 结论

固定开单位立方 $D=(0,1)^3$。记 $V_X$ 为实 $L^2(D)$ 在 $\|f\|_{V_X}^2=E X(f)^2$ 下的完备化。用全空间协方差范数把它看成支在 $\overline D$ 的分布，原格有号次高斯使
$$
          P_X(f)=\log E e^{X(f)}
$$
延拓为该空间上的连续有限凸函数。记 $a_X(t)=P_X(t\mathbf1_D)$。任取 $t_j\to\infty$ 都可抽子列使
$$
        a_X(t_j u)/a_X(t_j)\longrightarrow\phi_X(u)
                  \quad\text{在实轴上局部一致}.                       \tag{1}
$$
$\phi_X$ 为偶凸函数，$\phi_X(0)=0,\ \phi_X(1)=1$，且 $s\mapsto\phi_X(\sqrt s)$ 在 $[0,\infty)$ 凹。令 $q_-=3/(3-a)$、$q_+=3/(3-b)$，则
$$
    1<q_-\le q_+<2,\qquad
    c u^{q_-}\le\phi_X(\lambda u)/\phi_X(\lambda)
                    \le C u^{q_+}\quad(\lambda>0,\ u\ge1).           \tag{2}
$$
该子列上，若 $f_j\rightharpoonup f$ 于 $V_X$，则
$$
 \liminf_j \frac{P_X(t_j f_j)}{a_X(t_j)}
    \ \ge\ \mathscr I_X(f):=
   \begin{cases}
       \displaystyle\int_D\phi_X(f(x))\,dx
           & f\text{ 是函数且该积分有限},\\
       +\infty &\text{其余情形}.
   \end{cases}                                                       \tag{3}
$$
对每个 $f\in V_X$，存在 $f_j\to f$ 于 $V_X$ 强拓扑使 (3) 的极限为右侧。在 $L^2(D)$ 中可直接取常列。这是 Mosco 收敛。含表面分布在内的奇异方向，即使其方差有限，在 (3) 中也必须支付无穷大。

## 体积一的压力

写 $L(s)=s^3v(s)$。滑动幂给
$$
      c (r/s)^{3-a}\le L(r)/L(s)\le C(r/s)^{3-b}
                                      \qquad(0<r\le s).
$$
对充分大 $t$，取任一满足 $tL(r)=1$ 的 $r$。连续正的 $L$ 在零端趋零、无穷端趋无穷，所有这样的 $r$ 都趋零。则
$$
                            a_X(t)\asymp r^{-3}.                      \tag{4}
$$
下界把 $D$ 中至少 $c r^{-3}$ 枚不交的边长 $r$ 小立方分别加场。每一枚的 $t X(\mathbf1_{Q_r})$ 方差有固定正下界，用内部分离区域的二点下盖。翻号对称给矩母函数至少为一加二阶项。FKG 合并各小立方即得下界。

上界在原格先固定 $t,r$。单站场 $t/A_R$ 至多是 $( (rR)^3 g_{rR})^{-1}$ 的固定倍数。在每个正强度，把盒内磁化用全格同强度磁化上盖，沿场积分。由正场上盖和全尺度平方泡界，单站积分至多 $C(rR)^{-3}$。总共 $O(R^3)$ 站。把固定方向指数矩传到切线即得 (4)。格胞边缘可取内、外两盒夹逼。额外的固定场单位由调整常数吸收。

对 $tu,t$ 各用 (4) 和 $L$ 的比较，得到 (2) 的原比值版，基点 $t$ 只需充分大。如果 $u\ge1$ 却选得 $r_{tu}>r_t$，则 $u$ 与半径比都有常数上盖，仍成立。凸性给局部等度连续并可取 (1)。原格 GHS 给 $a_X'(t)/t$ 非增，等价的凹性过极限得到结论。对任意固定 $\lambda>0$ 把基点改为 $t_j\lambda$ 即有 (2)。

## 强场压力的一致连续性

对任意固定有界立方 $B$ 及任意 $f\in L^2(B)$，有
$$
       0\le P_X(t f)\le C_B a_X(t)(1+\|f\|_{L^2(B)}^2),\qquad t>0 . \tag{5}
$$
为此可把 $B$ 放进更大固定立方，在原格用完整胞逼近。设 $h=t/A_R$，仍写 $B$ 为活动站集，记 $\Lambda(H)=\log E\exp(\sum_i H_i\sigma_i)$。只在 $B$ 上加均匀场 $h$，其站磁化写作 $m_i$，截断二点写作 $C_{ij}$。对每个 $i\in B$，
$$
  h\sum_{j\in B}C_{ij}\le m_i,\qquad
   h\max_{i\in B}m_i\le 2\Lambda(h\mathbf1_{3B})/|B| .
$$
第一式由 GHS。第二式中以 $3B$ 表能容纳把任意 $i$ 平移到任意 $j\in B$ 后的整盒的同心大盒，必要时多一层。FKG 给平移后的 $m_i$ 不超过大盒场中 $j$ 的磁化。对 $j$ 求和，再用大盒的 GHS 将场强乘导数以压力两倍上盖。零场磁矩非负允许把每站实权取绝对值，再增大到 $1+|f_i|$，其中 $f_i$ 为格胞平均。对 $h\mathbf1_B$ 附加 $h|f_i|$ 作 Taylor 展开。沿此段 Hessian 逐项非负且由起点值上盖，故线性项至多 $h\max m_i\sum_i |f_i|$，二次余项至多 $h\max m_i\sum_i f_i^2/2$。将大盒用固定枚数的单位盒盖住，FKG 单调性和 Hölder 使大盒压力至多为单位盒上固定倍场强的压力，GHS 又把它压至常数倍原强度压力。可先在固定 $t$ 传极限再作最后这个比较。Cauchy 和格胞 Jensen 即给 (5)。

凸函数在较大球上的上下界给小一圈球上的 Lipschitz 界，故 $P_X(t\,\cdot)/a_X(t)$ 在 $L^2(B)$ 的任意有界球上一致 Lipschitz。这个结论不要求权函数一致有界。

## 普通函数上的极限

在任一固定有界立方 $B$ 上，(1) 的同一列满足
$$
            \frac{P_X(t_j f)}{a_X(t_j)}\ \longrightarrow\
                    \int_B\phi_X(f(x))\,dx\qquad(f\in L^2(B)).          \tag{6}
$$
事实上由 (5) 及可分性，任一子列可再抽子列使左端对所有有界支撑 $L^2$ 函数收敛。在两个支撑有正距的光滑函数上，极限可加。由分离块的双向密度比，原格联合压力与两个边际压力和的差绝对值至多为依几何的常数，与实场强度和符号无关。传到切线后除以 $a_X(t_j)\to\infty$ 即得。对任意乘积几乎处处为零的两函数，用不交紧集截断再磨光逼近，(5) 给同样的可加性。

固定实 $u$，把极限作用到 $u\mathbf1_E$，对有界 Borel 集 $E$ 得平移不变、非负、局部有限的测度。可数可加性由 (5) 的连续性。故为 Lebesgue 测度的常数倍，单位盒给出常数 $\phi_X(u)$。由简单函数逼近得 (6)，右端在 $L^2$ 上的连续性也由 (2) 与凸性给出。所有再抽列的值相同。

## 方差拓扑的下界和恢复列

由谱比较，$k_X$ 正且其倒数至多多项式增长，故全空间协方差完备化连续单射到温和分布。平移在该完备化上强连续，比例在 $[1/2,2]$ 的伸缩有统一算子界且强连续，可先对光滑紧支函数验证。记 $\rho_\delta$ 为支在半径 $\delta$ 内的光滑概率核。平移不变性和 Jensen 给
$$
                  P_X(t\rho_\delta*f_j)\le P_X(t f_j).              \tag{7}
$$
对 $f_j$ 是分布的情形，在稍大盒的方差空间中用有限次平移的凸组合逼近，压力连续。若 $f_j\rightharpoonup f$ 于 $V_X$，则对固定 $\delta$，$\rho_\delta*f_j\to\rho_\delta*f$ 在一个共同有界盒中一致。逐点收敛来自分布收敛，等度连续由方差范数有界及平移的测试核的连续性给出。因此 (5)–(7) 使 (3) 左边至少为任意 $\delta>0$ 的 $\int\phi_X(\rho_\delta*f)$。若左边有限，用 (2) 得这些磨光在 $L^{q_-}$ 一致有界，先限 $0<\delta<1$。弱紧性给 $f$ 为 $L^{q_-}$ 函数，支在 $\overline D$。再用 Fatou 即见 (3)。

若 $\mathscr I_X(f)<\infty$，先以立方中心为原点，将 $f$ 换成 $s^{-3}f(\cdot/s)$，$s\uparrow1$。方差范数中强收敛，(2) 和支配收敛使 $\mathscr I_X$ 也收敛。对每个固定 $s$ 用充分小的非负核磨光，仍支在 $D$ 内，方差范数中强收敛，积分用 Jensen 和 Fatou 夹逼。这样得到 $C_c^\infty(D)$ 中方差强逼近的函数列，积分也逼近。对这列用 (6) 再对角选取即得恢复列。若右端为无穷大，任意强逼近已足够。
