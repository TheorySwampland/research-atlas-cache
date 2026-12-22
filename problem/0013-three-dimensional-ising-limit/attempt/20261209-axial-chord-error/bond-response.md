# 三个轴距的负弦差与两端条件键协方差

取原三维最近邻 Ising 模型的临界无限自由态，记 $G(x)=\langle\sigma_0\sigma_x\rangle$、$q_j=G(je_1)$、$p=1-e^{-2\beta_c}$。置 $b=\log2$、$d=\log3$、$\theta=b/d$。本文使用的符号是
$$
c_n=(1-\theta)\log q_n+\theta\log q_{3n}-\log q_{2n}.
$$
把每个 $q_j$ 换成 $j q_j$ 给出同一个 $c_n$。令 $k$ 为支撑在 $[0,d]$ 的连续三角函数，在 $[0,b]$ 上等于 $(1-\theta)u$，在 $[b,d]$ 上等于 $\theta(d-u)$。

在自由 FK-Ising 测度给定 $0\leftrightarrow je_1$ 后，分别观测从两个端点同时沿 $+e_i$ 伸出的两条单位键的开键指示。$C_\parallel(j)$ 是 $i=1$ 的条件协方差，$C_\perp(j)$ 是 $i=2$ 的条件协方差。两个端点的轴键都沿正向，这个选择决定了符号。对 $n\ge2$ 置
$$
T_n=\left(\frac2p\right)^2
  \sum_{j=n+1}^{3n-1} k\!\left(\log\frac jn\right) j
           [C_\parallel(j)+C_\perp(j)] .
$$
在下文列出的仓内原格估计下，有
$$
             -c_n=T_n+O(n^{-1}),\qquad
             \left|(-c_n)_+-(T_n)_+\right|\le C/n.                 \tag{1}
$$
因此 $\sum_{n\ge2}(\log n)(-c_n)_+/n<\infty$ 等价于 $\sum_{n\ge2}(\log n)(T_n)_+/n<\infty$，两和逐项之差绝对可和。取正部是在两个方向相加、跨半径按三角权求和以后。两个方向各有确定符号，$C_\parallel\le0$、$C_\perp\ge0$，其绝对值均为 $\Theta(j^{-2})$。式 (1) 留下的任务是控制两者抵消后的正部。

## 条件 FK 恒等式

先在有限自由图上取两个源 $u,v$，令 $D$ 为若干条不同的边，$\partial F$ 表示边集 $F$ 的奇度顶点。Edwards–Sokal 着色中，给定键配置后 $\sigma_u\sigma_v$ 的条件均值为连通指示。给定自旋后，各键独立，以 $p(1+\sigma_x\sigma_y)/2$ 为边 $\{x,y\}$ 的开率。因此
$$
\mathbb E_{\rm FK}\!\left[\prod_{e\in D}\omega_e\,\middle|\,u\leftrightarrow v\right]
=\left(\frac p2\right)^{|D|}
  \sum_{F\subset D}\frac{\langle\sigma_{\{u,v\}\triangle\partial F}\rangle}{\langle\sigma_u\sigma_v\rangle}.
$$
固定端点及边集后自由耗尽即可。确切地，用嵌套自由 FK 耦合使开边单调增加，极限配置中的有限连接路径最终已在某个有限图中出现。右端有限自旋乘积也收敛，分母为正。

取 $x=je_1$、$r_j=q_{j+1}/q_j$、$s_j=G(x+e_2)/q_j$。轴向单键的两个移源比分别为 $q_{j-1}/q_j$ 和 $q_{j+1}/q_j$，横向单键的两个移源比都为 $s_j$。各对同时移源后，两端间距回到 $j$。扣除两单键期望之积，即得
$$
\left(\frac2p\right)^2 C_\parallel(j)=1-\frac{q_{j-1}q_{j+1}}{q_j^2}=-D_j,
\qquad
\left(\frac2p\right)^2 C_\perp(j)=1-s_j^2=V_j.                    \tag{2}
$$
正轴转移的对数凸性给 $D_j\ge0$。MMS 反射不等式给 $G(je_1+e_2)\le q_j$，故 $V_j\ge0$。式 (2) 只用实际自旋和键的恒等式及已发表的单调性。[Aizenman–Duminil-Copin，第 5.1、5.3 节](https://arxiv.org/pdf/1912.07973)

旧稿已将两枚**轴向外伸键**的高温奇边响应与轴二阶差分及倾斜质量方差联系起来，也用 $D_j$ 比较过四端电流配对。这里新增同一长连接条件下的平行横键、轴横两方向的带号和及其在三个轴距上的负部公式。[源星协方差，式 (2)–(3)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/source-star-covariance.md) · [两端换配，式 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/magnetic-endpoint-curvature.md)

## 两个方向在每个半径的大小

对以下定量结论，采用仓内原格手稿的两项研究输入，外部独立复核仍待完成。一项是存在有限非负测度 $\rho$，使 $K(x)=L(|x|)/(4\pi |x|)$、$L(r)=\int e^{-rm}\rho(dm)$ 满足 $|\Delta^\gamma(G-K)(x)|\le C_\gamma |x|^{-3-|\gamma|}$，本文只需零、一、二阶格差。另一项是全尺度 $j^3q_j\asymp\chi_j$，其中 $\chi_j=\sum_{x\in[-j,j]^3}G(x)$。另用已发表的临界下界 $q_j\gtrsim j^{-2}$。[有界角向误差，式 (3)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-scale-path/work/bounded-angular-error.md) · [全尺度壳比较的使用及来源](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-scale-path/work/axial-dilation-entropy.md) · [Duminil-Copin–Panis，式 (1.6)–(1.7)](https://arxiv.org/html/2404.05700v2#S1)

写 $K(r)=L(r)/(4\pi r)$。零阶误差给 $K(j)/q_j=1+O(j^{-1})$。由壳比较和 $\chi_j$ 单调性有 $q_{\lfloor j/2\rfloor}\le Cq_j$，再用 $L$ 单调把 $L(r/2)\le C L(r)$ 扩展至所有晚实半径。以 $e^{-rm}\rho(dm)/L(r)$ 倾斜后，令 $\mu(r)$、$v(r)$ 为 $X=rm$ 的均值、方差。对任意固定 $h$，$X^h e^{-X}\le C_h e^{-X/2}$ 给 $\mathbb E_r X^h\le C_h$。逐项微分遂给 $|K^{(h)}(r)|\le C_h K(r)r^{-h}$，并且
$$
  -r(\log K)'(r)=1+\mu(r),\qquad
   r^2(\log K)''(r)=1+v(r),\qquad
   \frac{d\mu}{d\log r}=\mu-v.                                      \tag{3}
$$
对邻近半径的 Taylor 余项可用同一 $C_hK(j)j^{-h}$ 控制。

置 $x_j=-\log r_j$。在 $je_1$ 作轴向前差与中心二阶差，得
$$
 jx_j=1+\mu(j)+O(j^{-1}),\qquad
 j^2D_j=1+v(j)+O(j^{-1}),\qquad
 j^2V_j=1+\mu(j)+O(j^{-1}).                                        \tag{4}
$$
具体地，轴向前差除以 $q_j$ 为 $K'(j)/K(j)+O(j^{-2})$。中心二阶差除以 $q_j$ 为 $K''(j)/K(j)+O(j^{-3})$。此处一、二阶格差余项除以 $q_j$ 分别至多 $Cj^{-2}$、$Cj^{-3}$。将 $D_j$ 写为中心二阶差除以 $q_j$ 加上 $(q_{j-1}-q_j)(q_{j+1}-q_j)/q_j^2$，其主项就是 $(\log K)''(j)$。横向前差由坐标反射恰等于横向中心二阶差的一半，因而也得到二阶格差余项。在 $K$ 中真实的新半径为 $\sqrt{j^2+1}=j+1/(2j)+O(j^{-3})$，故 $s_j-1=K'(j)/(2jK(j))+O(j^{-3})$。代入 $V_j=1-s_j^2$ 即得末式。特别地，两种归一量 $j^2D_j$ 和 $j^2V_j$ 均有下极限至少一及有限上极限。

## 整数半径的三角权

记 $\ell_j=\log(1+1/j)$，$a_j=x_j/\ell_j$。两段精确相消的权重为 $(1-\theta)b=\theta(d-b)$。将 $c_n$ 展开为 $(1-\theta)\sum_{j=n}^{2n-1}\ell_ja_j-\theta\sum_{j=2n}^{3n-1}\ell_j a_j$，Abel 求和给
$$
c_n=\sum_{j=n+1}^{3n-1}k\!\left(\log\frac jn\right)(a_{j-1}-a_j).
$$
又 $x_{j-1}-x_j=\log(1+D_j)$，所以
$$
a_{j-1}-a_j=\frac{\log(1+D_j)}{\ell_{j-1}}
           -x_j\left(\frac1{\ell_j}-\frac1{\ell_{j-1}}\right)
         =j(D_j-V_j)+O(j^{-2}).
$$
最后一步用 $1/\ell_{j-1}=j+O(1)$、$1/\ell_j-1/\ell_{j-1}=1+O(j^{-2})$ 及 (4) 的 $x_j=jV_j+O(j^{-2})$。代入 (2)，再用 $\sum_{j=n+1}^{3n-1}j^{-2}=O(n^{-1})$ 和正部映射的 $1$-Lipschitz 性，得到 (1)。同一计算给所有 $N\ge m\ge2$
$$
\left(\frac2p\right)^2\sum_{j=m}^{N}j[C_\parallel(j)+C_\perp(j)]
       =a_N-a_{m-1}+O(m^{-1}).
$$
逐层若能证明 $\sum_{j\ge2}(\log j)j[C_\parallel(j)+C_\perp(j)]_+<\infty$，则 (1) 的目标负部对数一阶矩有限，因为 $\sum_{j/3<n<j}(\log n)/n\lesssim\log j$。三角滤过后的等价判据还允许不同半径之间的抵消。

## 两个方向在一列真实半径匹配

设 $p_{\rm low}=\liminf_{j\to\infty}a_j$。这是单位步长局部斜率的下极限。由 (4) 有 $a_j=1+\mu(j)+O(j^{-1})$，所以 $p_{\rm low}\ge1$。若 $p_{\rm low}>3/2$，逐格累计 $x_j=\ell_j a_j$ 可得 $q_n\le Cn^{-3/2-\delta}$，其中 $0<\delta<1/2$。MMS 的壳上盖给 $\chi_{4n}\le Cn^{3/2-\delta}$，同时 $n\sum_{j\le4n}(j+2)q_j\le Cn^{3/2-\delta}$，这使反射电流下界右端所需的乘积趋零。因此 $p_{\rm low}\in[1,3/2]$。[Duminil-Copin–Panis，定理 1.3，式 (1.13)](https://arxiv.org/html/2404.05700v2#S1.SS1)

可取整数 $n_i\to\infty$ 使
$$
 a_{n_i}\longrightarrow p_{\rm low},\qquad
 -\left(\frac{2n_i}{p}\right)^2 C_\parallel(n_i)\longrightarrow p_{\rm low},
 \qquad
 \left(\frac{2n_i}{p}\right)^2 C_\perp(n_i)\longrightarrow p_{\rm low}.
$$
事实上取任一实现 $a_{n_i}\to p_{\rm low}$ 的子列即可。$f(t)=1+\mu(e^t)$ 有有界的一、二阶导数，因倾斜矩满足 $\partial_t\mathbb E_r X^h=h\mathbb E_r X^h-\mathbb E_r X^{h+1}+\mu(r)\mathbb E_r X^h$，$r=e^t$。对数格距趋零，故 $\liminf_{t\to\infty} f(t)=p_{\rm low}$。若 $|f'(\log n_i)|$ 在某子列大于固定正数，二阶导数界会使 $f$ 在适当方向移动一小段固定距离后低于 $p_{\rm low}$ 一个固定量。因此 $f'(\log n_i)\to0$，(3) 给 $\mu(n_i)-v(n_i)\to0$，(4) 即给所述匹配。此匹配只控制所选半径上两种单位键响应的主系数，全部半径的正部可和性仍待证明。
