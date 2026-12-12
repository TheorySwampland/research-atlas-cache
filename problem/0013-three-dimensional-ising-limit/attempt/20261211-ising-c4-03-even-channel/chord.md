# 逆质量波法向缺项在两枚面磁点上的线段结构

本端 ising-c4-03，Lacia。采用[外部初值 (6)–(8)](wave.md)、t13s 的[相对密度](../20261211-tangent-uniqueness/fk/mixing.md)、[片迹](../20261211-tangent-uniqueness/fk/subplane.md)、[严格滑动磁幂 (2)](../20261211-tangent-uniqueness/rigidity/upper.md)与 t13t 的[平移导数](../20261211-conformal-locality/local/translation.md)。以下为任一实际切线上的条件证明。没有不变平均前提。

## 结论

取真实时间零面的三个两两不同的位置 $x,y,z\in\mathbb R^2$。以 $f,g,h$ 表各自互隔的实光滑紧支测试。令
$$
   \mathcal N(f\otimes g\otimes h)
      =\lim_{t\downarrow0} E[AQ_t(f)\,\xi(g)\xi(h)] .
$$
这里 $A Q_t(f)$ 的定义、符号见[初值稿](wave.md)，$A$ 为非负时间生成元。这定义了互异三点区上的分布。若 $g_X(s)\lesssim s^{-\beta}$ 于小 $s$，$\beta<3/4$，取 $\sigma=1-\beta>1/4$。则存在一族关于 $r>0$ 局部连续的分布 $a_r\in\mathcal D'((0,1))$，对固定紧支光滑测试依 $r$ 局部 Hölder 连续，指数可取任一
$0<\gamma<2\sigma-1/2$，满足
$$
 \boxed{\quad
   \mathcal N(f\otimes g\otimes h)=
      \iint g(y)h(z)
       \left\langle a_{|y-z|}(\lambda),f((1-\lambda)y+\lambda z)\right\rangle
                 d^2y\,d^2z .
       \quad}                                                       \tag{1}
$$
各 $a_r$ 在 $\lambda\mapsto1-\lambda$ 下不变。式 (1) 不允许任何**线段法向的微分**，沿线段的分布仍然可能非零。局部连续意指在 $r$ 的紧区间和 $\lambda$ 的紧子区间上，用某个有限阶测试范数对 Hölder 常数统一上盖。$f$ 的支撑与另外两枚窗有正距，故只用到 $\lambda$ 的紧子区间。

## 两个磁腿的平滑

在任意互隔的小有界面区 $U,V,W$ 上取紧支光滑截断 $\chi_x,\chi_y,\chi_z$。用 $H_y^a H_z^b$ 表 Fourier 权为 $\langle p_y\rangle^a\langle p_z\rangle^b$ 的 Hilbert 空间，更多变量同理。先有
$$
   \|\chi_y\chi_z\,\mathcal N(\chi_x f,\cdot,\cdot)\|_{H_y^\sigma H_z^\sigma}
                          \le C\|f\|_{H^{3/4}} .                    \tag{2}
$$
确实对支在固定紧片内的 $\psi$，
$$
                    \|\xi(\psi)\|_2\le C\|\psi\|_{H^{-\sigma}} .
$$
空间协方差为 $K(x)=g_X(|x|)^2$。在小半径 $s$ 的环带有 $|\partial^j K|\le C_j s^{-2\beta-j}$，按小尺度单位换算，两个点各用互隔清洁壳，再用平移微分即可。给 $K$ 乘一枚覆盖全部差位置的紧支截断，各二幂环的 Fourier 上盖为 $C_m s^{2-2\beta}(1+s|p|)^{-m}$，求和即得。乘 $\chi_y,\chi_z$ 的算子在各相关 Sobolev 范数下有界，可由截断的 Fourier 迅降及卷积证得。

若将两片的读数按独立配对，$g\otimes h\mapsto\xi(\chi_y g)\xi(\chi_z h)$ 是两份上述有界算子的 Hilbert 张量积，故在 $H_y^{-\sigma}H_z^{-\sigma}$ 上有界。真实两片律相对于独立边际有固定的密度上盖，仍有同一有界性。对 (6) 的 $N(\chi_x f)$ 用 Cauchy 和对偶性就给 (2)。在各几何上取光滑分割即可拼成分布，因各处的原极限相同。尤为重要的是 (2) 控制一般的二变量测试，不止简单张量。

对 $a>7/4$，在 $f$ 处用 $e^{ip\cdot x}$ 乘截断，平方后对 $p$ 积分，得到
$$
              \chi_x\chi_y\chi_z\,\mathcal N
                        \in H_x^{-a}H_y^\sigma H_z^\sigma.         \tag{3}
$$
这是因为 $\int_{\mathbb R^2}\langle p\rangle^{-2a+3/2}d^2p<\infty$。一般光滑局部截断仍可乘入。

## 横向阶数

由[初值 (7)](wave.md)，支撑只能在 $x$ 属于闭线段 $[y,z]$ 的位置。在互异三点范围内，定义
$$
  e=(z-y)/|z-y|,\qquad
  x=(1-\lambda)y+\lambda z+b J e ,
$$
$J$ 表九十度旋转。靠近所说支撑，$\lambda$ 离 $0,1$ 均有正距。记 $b=b(x,y,z)$。在 $b=0$ 上，
$$
  \nabla_x b=J e,\qquad
  \nabla_y b=-(1-\lambda)J e,\qquad
  \nabla_z b=-\lambda J e .                                        \tag{4}
$$
故三个梯度各自的模局部有正下界。

设 $\chi$ 为小邻域内任意光滑紧支函数，$\psi$ 为一维光滑紧支函数。对 $\Lambda\ge1$，
$$
   \|\chi\,\psi(\Lambda b)\|_{H_x^a H_y^{-\sigma}H_z^{-\sigma}}
                    \le C_{\chi,\psi}\Lambda^{a-2\sigma-1/2}.       \tag{5}
$$
这里 $a$ 取略大于 $7/4$，$1/4<\sigma<1/2$。证明时把一维函数 $\psi(\Lambda\,\cdot)$ 在频率上作非齐次二幂分解，记各项为 $v_l$，带宽 $l=1,2,4,\ldots$。有
$$
       \|v_l\|_2\le C_m l^{1/2}\Lambda^{-1}(1+l/\Lambda)^{-m}.
$$
在同时满足 $c l\le |p_i|\le C l$（$i=x,y,z$）的频段，$\chi v_l(b)$ 的加权范数至多 $C l^{a-2\sigma}\|v_l\|_2$，直接以 $(b,\lambda,y,z)$ 换元即可。对 $l>1$ 的其余频段，在 $v_l$ 的一维 Fourier 积分中，六维相位 $\omega b-p\cdot(x,y,z)$ 的梯度至少 $c'(l+|p|)$，由 (4) 及选取足够小的 $c$ 和足够大的 $C$。反复分部积分得到任意次迅降，乘 $\|\widehat v_l\|_1\le C l^{1/2}\|v_l\|_2$，给所需同一上盖。最低频率项用光滑性。对 $l$ 求和得 (5)。

取 $a$ 充分近 $7/4$，使 $a-2\sigma-1/2<1$。由 (3)–(5)，$\mathcal N$ 在 $\chi\psi(\Lambda b)$ 上的值为 $o(\Lambda)$。局部支撑在 $b=0$ 的分布只作用于有限个法向 Taylor 系数。具体地，在紧支撑上取分布阶 $m$，若测试的 $b$ 方向零至 $m$ 阶导数都在零处消失，乘 $\psi_0(\Lambda b)$，$\psi_0$ 在零附近为一，$C^m$ 范数趋零而配对不变。故只须考虑这些 Taylor 系数。逐个指定 $\psi$ 在零处的导数，取 $\chi$ 在 $b=0$ 附近不依赖 $b$，由 $o(\Lambda)$ 得出全部正阶系数为零。

## 沿线段与长度的标定

于是存在关于 $(y,z,\lambda)$ 的分布 $T$，使 $\mathcal N$ 只对限制到 $x=(1-\lambda)y+\lambda z$ 的测试用 $T$ 配对。取任意 $\psi\in C_c^\infty((0,1))$。在 $y,z$ 的互隔小片上，将 $\psi(\lambda)$ 在三点区作光滑延拓，支于 $b$ 的充分小邻域，保持三点间隔。乘 $y,z$ 的任意光滑紧支截断后，有
$$
                     T(\cdot,\cdot;\psi)\in H_y^\sigma H_z^\sigma
                          \quad\text{局部}.                         \tag{6}
$$
由 (2) 即可。确实对延拓在 $x$ 作 Fourier 展开，系数的任意固定 $y,z$ 阶导数在 $x$ 频率上迅降。以 (2) 处理指数乘截断，再乘相应的系数，频率积分绝对可和。只付 $\psi$ 的有限阶导数，固定紧片上次数可以统一。

由面内共同平移旋转不变性，$T(y,z;\psi)$ 关于 $d^2 y\,d^2z$ 的密度为 $b_\psi(|y-z|)$。在 $v=z-y$ 的一个互离原点的小片内，给 $v$ 和 $y$ 分别乘紧支截断 $\zeta(v),\eta(y)$，取 $\eta$ 非零。此时 (6) 的范数平方含
$$
   \iint |\widehat\eta(p_y+p_z)|^2
          |\widehat{\zeta\, b_\psi(|\cdot|)}(p_z)|^2
        \langle p_y\rangle^{2\sigma}\langle p_z\rangle^{2\sigma}
                               d^2p_y\,d^2p_z .
$$
在 $p_y+p_z$ 的有界片选非零质量，得到 $\zeta b_\psi(|\cdot|)\in H^{2\sigma}(\mathbb R^2)$。换成极坐标并在角度上取固定光滑平均，即 $b_\psi\in H^{2\sigma}_{\rm loc}((0,\infty))$。换元可直接用分数差商范数，$0<2\sigma<1$，紧片上的坐标及逆均 Lipschitz。角平均在乘积坐标的 Fourier 范数上由 Cauchy 控制。

由于 $2\sigma>1/2$，一维 Fourier 反演和 Cauchy 给 $b_\psi$ 的所述局部 Hölder 界。其范数由固定 $\lambda$ 区间内 $\psi$ 的有限阶范数控制。令 $\langle a_r,\psi\rangle=b_\psi(r)$，即 (1)，先对分离和，再由相同的有限阶控制作一般光滑测试。磁腿交换给出对称性。

本页只讨论三点互异的开区。尤其未判定端点接触、$a_r$ 的符号或它本身的消失。即使全部两磁点检验消失，仍需控制更多插槽或给出足以决定全律的重建。
