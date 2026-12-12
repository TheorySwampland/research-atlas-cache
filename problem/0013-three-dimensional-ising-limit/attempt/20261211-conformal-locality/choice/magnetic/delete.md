# 反号根的单流删除与配分比

取过格站的坐标镜 $\theta$，有限镜像对称自由宿主。在镜上施加磁场 $h$，其它站场为零。开正侧写 $T_x=(\sigma_x-\sigma_{\theta x})/2$，正侧两站为 $x,y$。以 $M_\Lambda(h)=E_{0,\Lambda}\exp(\sum h_i\sigma_i)$ 记归一配分。以下有限图恒等式是[共面连接矩比较](planar.md)的主要输入。

## 一条反号电流已经足够

存在不依赖磁场的非负权 $w_{xy}(K)$，只计开正侧包含 $x,y$ 的连通站集，满足

$$
      \boxed{\qquad
        E_h T_x T_y=\sum_K w_{xy}(K)
               \frac{M_{\Lambda\setminus(K\cup\theta K)}(h)}
                    {M_\Lambda(h)},\qquad
             \sum_K w_{xy}(K)=E_0 T_xT_y .
             \qquad}                                               \tag{1}
$$

由[镜像折叠](../../fold/vector.md)，在公平自旋先验下，每对站选一致域或反号域各占一半，非零号再取公平自旋。给定反号域 $D$，只在 $D$ 内展开一份有源 $xy$ 电流，耦合为原来的两倍，一致域保留自旋求和。镜上磁场只读一致域。揭出含 $x,y$ 的完整电流分量 $K$，同点时为无源电流中的根分量。域条件要求 $K\subset D$，费用 $2^{-|K|}$。内部电流权为所有恰好连接 $K$ 且有指定源的 $\prod_e(2J_e)^{n_e}/n_e!$ 之和。向外的反号边整数为零，通向一致域的相互作用本来为零。对其余站重新求和反号域标记、反号真空电流和一致域自旋，恰恢复原图删除 $K,\theta K$ 后的完整配分。将内部权乘删图和原图的零场配分之比，即得 (1)。这里零场配分之比使用各站公平先验，不与 $M_\Lambda(0)=1$ 混淆。特别地，余图上的镜面磁源没有删去任何一站。

## 虚源的各个系数

对任意有限铁磁图 $G$ 与自由删图 $D$，零点附近的形式级数

$$
                       b_{G,D}(u)=
                  \log\frac{M_D(iu)}{M_G(iu)}
$$

的每个多元 Taylor 系数均非负，缺站的磁源直接丢弃。这也是[有号累积量单调](../../../20261211-tangent-uniqueness/field/simple-zero.md)的内容。这里用[真实导数稿 (4)](derivative.md)中同一删除写一个直接递推，同时记录实源的完全单调性。

先令 $h$ 为任意实向量，$m_G(j;h)=E_h\sigma_j$，$\Gamma_G(j,l;h)$ 为截断二点，$Q_G(a,c;h)=E_h\sigma_a\sigma_c$。写 $A_K(h)=\log M_G(h)-\log M_{G\setminus K}(h)$，$K$ 为相应零场双流的完整根。则

$$
 \begin{aligned}
   \Gamma_G(j,l;h)
        &=G_0(j,l)\, E_0^{jl,\varnothing}e^{-2A_K(h)},\\
   \partial_{h_j} Q_G(a,c;h)
        &=\sum_{(u,v)=(a,c),(c,a)}
         G_0(j,u)\, E_0^{ju,\varnothing}
                      [e^{-2A_K(h)}m_{G\setminus K}(v;h)] .
 \end{aligned}                                                       \tag{2}
$$

缺站磁化取零。第一式是双流换源后只保留 $jl$ 根不接鬼的项。第二式与导数稿 (4) 的逐站版本相同。两式在零点附近对复场亦成立，由有限解析性延拓。核对符号时 $A_K(iu)=-b_{G,G\setminus K}(u)$。

现在同时对所有有限图按总阶数归纳。已知各 $b$ 到 $2n-2$ 阶系数非负，初始常数为零。由 (2) 首式，$\Gamma_G(j,l;iu)$ 到同阶系数均非负。沿线积分 $m$ 的导数，$m_G(j;iu)/i$ 到 $2n-1$ 阶系数均非负。由第二式再沿 $u$ 积分，$Q_G(a,c;0)-Q_G(a,c;iu)$ 到 $2n$ 阶系数均非负。最后，先给删图补孤站，再逐键接回原图，得

$$
 b_{G,D}(u)=\sum_{j\notin D}[-\log\cos u_j]
    +\sum_e\int_0^{J_e}
             [Q_{e,t}(0)-Q_{e,t}(iu)]\,dt .                          \tag{3}
$$

孤站项可由 $\tan' u=1+\tan^2u$ 的递推。积分中的图仍是有限铁磁图，故 (3) 完成归纳，也适用于只删边。于是 (1) 在虚镜源下有逐系数非负的展开。

## 正实强度的完全单调性

固定任意非负向量 $f$，置 $h=\sqrt t f$，$t>0$。每个 $A_K(\sqrt t f)$ 非负，且是 Bernstein 函数，即一阶导数完全单调。因此 $e^{-c A_K(\sqrt t f)}$ 对任一 $c\ge0$ 都完全单调，(1) 中的 $E_{\sqrt t f}T_xT_y$ 也是。为避免对 Taylor 半径外推，直接在实轴递推。

记 $\partial_t$ 为实参数导数。假定所有删图压差已满足

$$
      (-1)^{k-1}\partial_t^k A_K(\sqrt t f)\ge0
                              \qquad(1\le k\le n-1).
$$

$n=1$ 时为空假定。复合指数按乘积法则得 $(-1)^k\partial_t^k e^{-c A_K}\ge0$ 至 $n-1$ 阶。于是 (2) 首式的 $\Gamma_G(j,l;\sqrt t f)$ 同样成立，沿线积分

$$
       \frac{m_G(j;\sqrt t f)}{\sqrt t}
                     =\sum_l f_l\int_0^1\Gamma_G(j,l;v\sqrt t f)\,dv
$$

也同样成立。由 (2) 次式，$\partial_t Q_G(a,c;\sqrt t f)$ 是 $\tfrac12 f_j$ 倍的上述指数与余图 $m/\sqrt t$ 乘积的正和，故至 $n-1$ 阶完全单调。逐键恢复时 $A_K$ 的键项是 $Q_{e,\lambda}(\sqrt t f)-Q_{e,\lambda}(0)$ 的积分，孤站项的导数也是单站 $m/\sqrt t$ 的正常数倍，故完成归纳。删图压差在零处为零。这里所有实轴求导都在有限图上，后文只以有限差分不等式向极限传递。
