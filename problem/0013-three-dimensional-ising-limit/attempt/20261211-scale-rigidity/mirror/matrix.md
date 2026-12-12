# 根积分的矩阵曲率与最短路

任意有限零场自由二体铁磁 Ising 图，键有限，$v_i>0$ 为各站实权，$y_j(v)>0$ 为 $E e^{i y \sigma(v)}$ 的正根，按重数。沿用[整数场展开](angle.md)，引用 01 端[根积分超模性 (4)](../../20261211-c4-01-dilation-order/walk/addition.md)，09 端[环面法向](../../20261211-ising-c4-09/deform/modulus.md#预备)和[首根切向严格性 (3)](../../20261211-ising-c4-09/coefficient/strict.md)。上游按候选。下面只在热参数两端证明正定，中段仍缺。

## 热参数两端

置
$$
 H_v(t)=\sum_j E_1(t y_j(v)^2),\qquad
                    E_1(a)=\int_a^\infty e^{-u}\,\frac{du}{u}.
$$
关于站权 $v$ 取 Hessian，写 $B_v(t)=D_v^2 H_v(t)$。$t>0$ 时是连续矩阵。对每个固定 $v$ 有
$$
 \boxed{\begin{aligned}
 &\Gamma(\sqrt\lambda\,v)=\int_0^\infty e^{-\lambda t}B_v(t)\,dt
          \quad(\lambda>0),\qquad
       B_v(t)_{ij}\ge0 \quad(t>0),\\
 &B_v(t)\succ0
       \quad(0<t<t_0\ \text{或}\ t>t_1),\qquad 0<t_0<t_1<\infty .
 \end{aligned}}                                                       \tag{1}
$$
$\Gamma$ 是实场下的截断二点矩阵，门槛允许依赖有限图和 $v$。对同一连通分量内的两站，记 $d=d_v(i,j)$ 为经过正键从 $i$ 到 $j$ 的最小路径站权和，计入两端，同站只计一次。则
$$
 \boxed{\qquad B_v(t)_{ij}
       = c_{ij}\frac{d}{\sqrt\pi\, t^{3/2}}e^{-d^2/t}
                          \big(1+O(e^{-\eta/t})\big)
                                   \qquad(t\downarrow0) .\qquad}       \tag{2}
$$
$c_{ij},\eta>0$。不同分量的对应项恒零。全轴矩阵半正定等价于 $\Gamma(\sqrt\lambda\,v)$ 的矩阵完全单调，也就是任意**有号**方向的二次型完全单调。

### 反演

先对一枚连通分量做。令 $M(w)=E e^{i\sigma(w)}$。环面零集紧且法向各项非零同号。对 $v$ 取严格正锥内的小紧邻域，故在 $M(yv)=0$ 处径向导数绝对值有统一正下盖，各阶角导数有界。根简单，近邻根距也有统一正下盖；根随参数局部光滑，$|D y_j|\le C y_j,\ |D^2 y_j|\le C(y_j+y_j^2)$。于是 $t>0$ 时 $H_v$ 及前两次导数局部一致收敛。

由[根积分 (1)](../../20261211-c4-01-dilation-order/walk/heat.md)的配对乘积积分，
$$
            \lambda^{-1}\log Ee^{\sqrt\lambda\,\sigma(v)}
                   =\int_0^\infty e^{-\lambda t}H_v(t)\,dt .
$$
二次微分时在 $t=0$ 端不能只用上一段的绝对导数上盖。对任意两枚非负增量取矩形差商，超模性保证反演密度非负，其总质量恰为零场交叉二点。让增量趋零，在 $t>0$ 的紧区间上密度局部一致收敛至 $B_v(t)$ 相应的双线性值。因此 $\Gamma(\sqrt\lambda\,v)$ 的有限正测度表示在开正轴上即为该密度，至多剩下原点质量。确实差商测度可在紧化半轴上弱取子列，$e^{-\lambda t}$ 在无穷处取零。全体站均有正权使 $\lambda\to\infty$ 时协方差趋零，排除了原点质量。也无质量逃到无穷远，由 $\lambda\downarrow0$ 的连续性。对基方向作此证明即得 (1) 首行。用 Laplace 表示的唯一性可逐个实向量判断矩阵完全单调，或直接使用 01 端[有限测度反演](../../20261211-c4-01-dilation-order/walk/heat.md#同一条轴上的严格估计)的有限差分论证。

### 最短路

实场强度用 $h>0$，写 $v(K)=\sum_{a\in K}v_a$。有限图上
$$
 Z_D(h)=E_{0,D}e^{h\sigma(v)}
   = p_D e^{h v(D)}
       \left(1+\sum_{\varnothing\ne S\subset D}c_D(S)e^{-2h v(S)}\right)
$$
其中 $p_D$ 是全正概率，$c_D(S)$ 为翻转 $S$ 的概率与全正概率的比。用[删图 (5)](angle.md)，对充分大 $h$ 将分母按几何级数展开可得绝对收敛级数
$$
        \Gamma(hv)_{ij}=\sum_{l\ge0} c_l e^{-2h d_l},\qquad
        d_0=d,\quad d_l\ge d+\delta\quad(l\ge1)
$$
某 $\delta>0$。因有有限个 $K$ 且各 $v_i>0$，指数在任何有限区间只有有限多个。首项
$$
   c_0=G_0(i,j)\,
       \mathbb E^{ij,\varnothing}\left[
         {\bf1}_{v(K)=d}(p_{G\setminus K}/p_G)^2\right]>0
$$
由[最短路 (6)](angle.md)的电流实现。对 $h=\sqrt\lambda$，每项以 $d_l e^{-d_l^2/t}/(\sqrt\pi\,t^{3/2})$ 为逆变换，可直接用高斯积分验证。取固定充分大 $\lambda_0$，以 $e^{-\lambda_0 t}$ 乘反演测度后可交换绝对求和，且正轴局部一致。唯一性即得 (2)。因异站的 $d_v(i,j)\ge v_i+v_j$，故以对角项平方根归一后 $B_v(t)$ 趋于单位阵。这给 $t\downarrow0$ 的严格正定。

### 大热参数

$\lambda_1=1/y_1$，首根项的 Hessian 是
$$
        2e^{-t/\lambda_1^2}
         \left[\frac{D^2\lambda_1}{\lambda_1}
              +\left(\frac{2t}{\lambda_1^2}-1\right)
                  \frac{D\lambda_1\otimes D\lambda_1}{\lambda_1^2}\right].
$$
由首根倒数凸性、一次齐次和首根切向严格性，方括号在 $t\ge\lambda_1^2$ 有固定的正定下盖。余根的贡献由前述统一根距和导数界为 $O((1+t)e^{-t y_2^2})$。故大 $t$ 严格正定。不同连通分量的 $H$ 相加即可。

## 仍缺的中段及一个离散充分条件

若对任意有限图和每站一单位的均匀场，[整数场 (1)](angle.md)中的全部 $A_l$ 都半正定，则 (1) 对所有热参数都半正定。确实可将每站复制成指定正整数个标记，用趋无穷的铁磁键令其同号，把原图旧键放在各组代表之间。有号测试也放在代表上。每个有限复制图上 $\operatorname{sech}^{2l}(\sqrt\lambda)$ 完全单调，由 $\cosh$ 的配对乘积得到。故正整数组合的场在原图的任意有号测试下保持完全单调，取有限差分传极限。再由整体换单位及稠密性得到任意正实权。若此充分条件成立，则 $H_v(t)$ 对所有 $t>0$ 凸，进而 $S_p(v)=\sum_j y_j(v)^{-p}$ 对每个 $p>1$ 凸，因可将 $H_v(t)$ 乘 $t^{p/2-1}$ 积分。09 端[已有凸性](../../20261211-ising-c4-09/coefficient/fraction.md)覆盖 $p\le4$。

下面直接核算前三阶均匀场系数，不声称其余阶。所有 $v_i=1$，置
$$
 a_i=e^{-2\sum_j J_{ij}},\quad b_{ij}=a_i a_j(e^{4J_{ij}}-1),
 \qquad c_{ijk}=a_i a_j a_k\sum_{\mathcal G}\prod_{ab\in\mathcal G}
                                      (e^{4J_{ab}}-1),
$$
$\mathcal G$ 取三个标签上的全部简单连通图。对任意实测试 $w$，令 $\Gamma_w=w^\top\Gamma w$，$z=\tfrac14\operatorname{sech}^2 h$。则
$$
 \begin{aligned}
 [z]\Gamma_w/4
    &=\sum_i a_i w_i^2,\\
 [z^2]\Gamma_w/4
    &=2\sum_i a_i(1-a_i)w_i^2+\sum_{i<j} b_{ij}(w_i+w_j)^2,\\
 [z^3]\Gamma_w/4
    &=\sum_i a_i(1-a_i)(5-3a_i)w_i^2+
                   \sum_{i<j<k} c_{ijk}(w_i+w_j+w_k)^2\\
    &\quad+\sum_{i<j} b_{ij}
        [4(w_i+w_j)^2-a_i(2w_i+w_j)^2-a_j(w_i+2w_j)^2].
 \end{aligned}                                                       \tag{3}
$$
由 $q=e^{-2h}=z+2z^2+5z^3+O(z^4)$，将
$$
    \log\sum_{S\subset\Lambda}
      q^{|S|}e^{u\sum_{i\in S}w_i}
            \prod_{i\in S}a_i\prod_{i<j,\ i,j\in S} e^{4J_{ij}}
$$
在 $u=0$ 取二次导数即得 $\Gamma_w/4$。展开至第三次项给 (3)。

为证明第三式非负，用
$$
       \sum_{j\ne i} b_{ij}/a_j =
            2a_i\sum_j\sinh(2J_{ij})
            \le 2a_i\sinh(2\sum_j J_{ij})=1-a_i^2.
$$
故第一和足以在各对 $i,j$ 额外补上 $b_{ij}(a_i w_i^2/a_j+a_j w_j^2/a_i)$，因为 $5-3a_i\ge1+a_i$。补后每对的二阶矩阵去掉 $b_{ij}$，记 $a=a_i,b=a_j$，对角为 $4-4a-b+a/b$ 及交换式，非对角为 $4-2a-2b$。首个对角至少 $4-3a-b\ge0$。写 $X=a^{-1}-1,\ Y=b^{-1}-1$，行列式乘 $(1+X)^2(1+Y)^2$ 后恰为
$$
   4X^3Y+3X^3+X^2Y^2+6X^2Y+2X^2+4XY^3+6XY^2+5XY+3Y^3+2Y^2.
$$
各项非负。即使 $A_l$ 的各项皆非负，仍不能直接断言二次型同号，(3) 中的二标负项已显出这一区别。该稿未排除中间热参数的负方向。
