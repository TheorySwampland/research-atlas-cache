# 无源区域中每个根法向的平方振荡

ising-01 · Lacia。候选。第一节是有限图上的正实部公式，只用 [09 端任意虚部的磁化最低点 (2)、(7)](../../20261211-ising-c4-09/deform/modulus.md)、Lee–Yang 和该稿的环面零点正则性。第二节在题定原格使用 t13s 的[近端融合](../../20261211-tangent-uniqueness/higher/fusion.md)、[幂融合 (1)](../../20261211-tangent-uniqueness/higher/power-fusion.md)及[全尺度泡界](../../20261211-tangent-uniqueness/higher/bootstrap.md)。第三节与[多盒铺开](spread.md)传至任意实际切线，使用[正窗的单根](../terminal/measure.md)和相应矩收敛。所引输入均保留原状态。

## 两枚标的正实部

有限零场正键连通铁磁图，配分 $Z(z)=E e^{z\cdot\sigma}$。记 $m_x=\partial_x\log Z,\ Q_{xy}=E_z\sigma_x\sigma_y,\ C_{xy}=Q_{xy}-m_x m_y,\ G_{xy}=C_{xy}(0)$，$z$ 是 Laplace 变量。固定 $x\ne y$。则
$$
 \boxed{\quad
  \mathcal H_{xy}(z)
    =\frac{(m_x-m_y)^2/4+Q_{xy}-G_{xy}}{m_x+m_y}
    =\frac{m_x+m_y}{4}+\frac{C_{xy}-G_{xy}}{m_x+m_y},
        \qquad \Re\mathcal H_{xy}(z)\ge0\quad(\Re z>0).
 \quad}                                                            \tag{1}
$$
平方为代数平方。$x=y$ 可直接置零。用 (1) 的前式读配分零点，后式读 $m_x+m_y$ 的零点。

先固定任意实 $w$ 与逐项严格正的有理向量 $u$，考察 $z=s u+i w$。两枚磁化在 $\Re s>0$ 实部为正，由[最低点 (2)](../../20261211-ising-c4-09/deform/modulus.md)及真实正场严格正性。在左半面实部为负，且配分在这两个半面都无零。故 $\mathcal H_{xy}$ 的极点都在虚轴。若 $Z(i v)=0$，写
$$
 M(v)=Z(i v),\qquad S_l(v)=-\partial_{v_l}M(v),
                   \qquad n_l=S_l(v)/(S(v)\cdot u).
$$
此处 $v=w+\tau u$。沿 $s=i\tau$ 的零点单纯且所有 $n_l>0$，由环面正则性。所有 $m_l$ 的留数为 $n_l$，$Q_{xy}$ 至多单极点，所以 (1) 的留数为
$$
                 \tfrac14\Delta(n_x,n_y),\qquad
        \Delta(a,b)=\frac{(a-b)^2}{a+b}\quad(a,b\ge0),
                 \qquad \Delta(0,0)=0.                            \tag{2}
$$
另一类点满足 $Z(i v)\ne0,\ m_x(i v)+m_y(i v)=0$。分母对 $s$ 的导数为 $\sum_l (C_{xl}+C_{yl})(i v)u_l>0$，因为任意纯虚非零配分处 $C_{il}(i v)\ge G_{il}$，见[最低点 (7)](../../20261211-ising-c4-09/deform/modulus.md)。于是 (1) 后式也只有可能的单极点，留数非负。

写 $N u$ 为整数向量，则该函数是 $e^{2s/N}$ 的有理函数，有周期 $i\pi N$，在两实无穷端的极限互为相反数。逐一减去任一个周期中每个极点 $i\tau$ 的留数乘 $N^{-1}\coth((s-i\tau)/N)$，余项是无极点有理函数，在零和无穷处均有限，故为常数。两端相反使常数为零。右半面内每个被减去的核有正实部，得 (1)，连续逼近给所有 $\Re z>0$。只有一部分实部为正时，如配分和分母均非零，仍可取边界极限。

对于 $u\ge0$ 非零，令 $r_x=\sum_j G_{xj}u_j$。在 $s=0$ 沿 $z=s u$，可去奇点处的一次系数为
$$
           L_{xy}(u)=
       \frac{(r_x-r_y)^2/4+
                \tfrac12\operatorname{Cov}_0(\sigma_x\sigma_y,\sigma(u)^2)}
                {r_x+r_y}.                                        \tag{3}
$$
此式也给任意全纯曲线 $z(s)=s u+O(s^2)$ 的一次系数。事实上分子从二次开始，分母的一次项严格正。给定 $p\ge0$ 非零，记 $t_n=1/\lambda_n>0$ 为 $M(t p)$ 的正根，$\alpha_n(a)=S(t_n p)\cdot a/(S(t_n p)\cdot p)$。由 (1) 沿射线的正实部表示，
$$
             \tfrac12\sum_n\lambda_n^2
                     \Delta(\alpha_n(e_x),\alpha_n(e_y))
                           \le L_{xy}(p).                           \tag{4}
$$
这里同时计入正负两枚极点，故常数为 $1/2$。具体地，对右半面内正实部函数，在 $s>0$ 取实部，下盖为任意有限个轴上单极点留数乘 $s/(s^2+\tau^2)$ 之和。除 $s$ 并送零即可。射线上有零坐标时，在 $\Re s>0$ 仍有 $m_x,m_y$ 实部严格正，因为任意非零正实场在正键连通图上有此性质，故边界极限适用。

## 一枚根的分区式

写 $p=\sum_{j=1}^m p_j$，各项非负，取任意 $d_j>0$。沿用[分区稿 (1)](../rank/local.md)的分式
$$
       z_j(z)=\frac z{d_j+(1-d_j)z},\qquad
       u=\sum_j p_j/d_j .
$$
在开上半平面 $z\mapsto i\mathcal H_{xy}(-i t_n\sum_j z_j(z)p_j)$ 为 Pick 函数，在零处取零，导数为 $t_n L_{xy}(u)$。在 $z=1$ 读的是 $M(-t_n p)$，与正根有相同法向。因 $z_j'(1)=d_j$，按 $1/(1-z)$ 计的原子质量为
$$
           \frac{\Delta(\alpha_n(e_x),\alpha_n(e_y))}
                       {4t_n \sum_j d_j\alpha_n(p_j)} .
$$
与零处导数比较，得
$$
 \boxed{\qquad
  \lambda_n^2\Delta(\alpha_n(e_x),\alpha_n(e_y))
          \le4 L_{xy}\left(\sum_j p_j/d_j\right)
                         \sum_j d_j\alpha_n(p_j) .
 \qquad}                                                            \tag{5}
$$
这对每一排名成立，$p_j$ 可以重叠。全部 $d_j=1$ 时，(4) 的相应单项常数更好。

现在限于三维临界无限原格。对半宽 $r\ge1$ 的格盒 $Q_r(o)$，令 $x,y\in Q_r(o)$，$p_0=p|_{Q_{8r}(o)}$，其余 $p_j$ 取 $2^{j+2}r<|z-o|_\infty\le 2^{j+3}r$ 的限制，$j\ge1$。有共同 $\theta>0$ 使
$$
                      L_{xy}(u)\le
         C\sum_{j\ge0} 2^{-\theta j}
                   \big[G(e_x,p_j)+G(e_y,p_j)\big]/d_j .           \tag{6}
$$
事实上对 $a$ 位于第 $j$ 层，二点相对梯度给
$$
           |G_{xa}-G_{ya}|\le C 2^{-j}(G_{xa}+G_{ya}) .
$$
第零层直接用非负性。再对 $a,b$ 分别在第 $j,k$ 层，近端融合的两叉配对式及幂融合给
$$
  0\le \operatorname{Cov}_0(\sigma_x\sigma_y,\sigma_a\sigma_b)
   \le C(2^{-\theta j}+2^{-\theta k})
                       (G_{xa}+G_{ya})(G_{xb}+G_{yb}) .
$$
同点或至少一枚标在内层时只用零场 GKS 和 Wick 上盖，$x=y$ 时左端为零。求和并除以 $r_x+r_y$ 即为 (6)。可降低 $\theta$ 使其至多一。此处原格结论先对固定有限支撑用自由耗尽，有限盒上只需 (3)–(5) 和每个固定标签的收敛。

## 平均和连续极限

取任意实际切线的正倍数。$p,u_1,u_2$ 为非负有界紧支体窗，$p\ne0$，$u_1,u_2$ 都在 $Q_r(o)$ 内且有相同总质量。$r$ 可为任意正实数，$p_j$ 按上节的物理半径划分。写 $\alpha_n(a)=D_a\log\lambda_n(p)$，这是与上节一致的根法向，$\alpha_n(p)=1$。则
$$
 \boxed{\begin{aligned}
   \sum_n\lambda_n(p)^2\Delta(\alpha_n(u_1),\alpha_n(u_2))
      &\le C\sum_j 2^{-\theta j} G(u_1+u_2,p_j),\\
   \lambda_n(p)\sqrt{\Delta(\alpha_n(u_1),\alpha_n(u_2))}
      &\le C\sum_j2^{-\theta j/2}
                       \sqrt{G(u_1+u_2,p_j)\,\alpha_n(p_j)} .
 \end{aligned}}                                                     \tag{7}
$$
确实用两窗等质量给一份任意耦合，对 (4)–(6) 积分。左边由 $\Delta$ 的凸性与一次齐次性下盖于平均后的量。第二行先取相同的 $d_j$，积分后再对其优化，零项取极限。原格只须固定这一组有限格站表，所有有限个排名连续传递，因为每个非零有效根单纯。若先传至切线，亦可仅在足够晚格的指定有限个根上操作，单根性由紧开收敛与连续端单根保证。格胞按质量分配并把同一磁单位乘到各个窗上。方框和壳取整时允许放大固定倍，或把界旁的格胞按连续位置分别赋给相邻两层，(5) 允许重叠。公式两边都在原图源和探针用同一个单位下协变。任意有限多项传递只需二点及一阶磁矩的收敛，最后一行上方的和按单调极限恢复。

若 $p$ 在 $Q_R(o)$ 内为零，$R\ge8r$，第一行右边至多 $C(r/R)^\theta G(u_1+u_2,p)$。第二行即使 $p$ 在近区也有源，仍只按近区自己的法向权支付。对许多不同的探测盒，这一点允许共同求和，见[多盒铺开](spread.md)。以上没有要求 $p$ 本身在各处有一层局部首根余量。
