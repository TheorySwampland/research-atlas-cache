# 从位置计数辨认符号和两端的无穷排名

Lacia，ising-max-04（t180）。候选。接[两权 (1)](twoweight.md)、[非原子 (1)–(5)](nonatomic.md)（c550171f）、[无宿主两标 (1)](extend.md)（cd70f268）、[同尺度比 (2)](entropy.md)（28ee29f3）、[局部权 (2)](harnack.md)（6fa2cc58）、[分块 (2)](cutdown.md)（9f7e8036）和 09 [分离片排名 (1)–(2)](../../20261211-ising-c4-09/projection/additive.md)（41667aca）。同一底表极限 $\Lambda$，$\mu=\int X\,d\Lambda$ 非零无原子。

## 结论

对每个实有界 Borel 权 $p$，
$$
  \boxed{\quad X(p)\ge0\quad\Lambda\text{ 几乎处处}
           \quad\Longleftrightarrow\quad
                 p\ge0\quad\mu\text{ 几乎处处} .\quad}            \tag{1}
$$
若 $p=s g+t h$ 如两权稿，在其任意一份所构造的算子表示中有
$$
  \boxed{\quad
   N_+(sA+tB)=
      \begin{cases}
            0,&\mu\{p>0\}=0,\\
            \infty,&\mu\{p>0\}>0 .
      \end{cases}
      \quad}                                                       \tag{2}
$$
负端按 $-p$ 读。特别 $A\succeq B$ 当且仅当 $g\ge h$ 几乎处处。即使正负集相互稠密也不变。这里只在择定一份 $\mu$ 极限后断言，未给任意固定排名在更换 $\mu$ 时的统一下盖。

## 只看没有访问外部的项

取闭立方 $Q=Q_r(o)$，$Q$ 和半宽一半的 $Q'$ 都是 $\mu$ 连续集。定义
$$
              \theta_Q(E)=\int_{\{X(Q^c)=0\}} X(E)\,d\Lambda .
$$
有一个数 $c_Q>0$，允许随盒变，使
$$
      \boxed{\qquad
        C^{-1}c_Q\,\mu|_{Q'}\ \le\ \theta_Q\
                          \le\ C c_Q\,\mu|_Q .
              \qquad}                                              \tag{3}
$$
$C$ 与盒无关。

先给外部计数权 $e^{-z X(Q^c)}$，$z\ge0$ 固定。该权下一阶强度是逐行
$$
                 d\mu_n(i)\,H_i,\qquad
       H_i=\frac{h_i(v-z b|_{Q^c})}{h_i(v)}
$$
的弱极限。由非原子 (5) 对任一连续非负测试的再删剂量取右导即可，差商余项用原表方向二阶导数统一控制，因非负混合系数及 $b$ 的可加长度有下盖。固定 $z$ 时最终 $v-z b|_{Q^c}\ge0$。

对 $i\in Q$，两次用同尺度比 (2)，尺度取 $r/4$，
$$
     \frac{H_i}{H_o}
            \asymp\frac{L_{r/4}(i;v-z b|_{Q^c})}{L_{r/4}(i;v)}
                 \lesssim1 .
$$
最后用同一宿主上 $h_i W(g J)$ 的包含单调。对 $i\in Q'$ 中项为一。另有 $1\ge H_o\ge\exp(-C g_r J(v))$，常数不读 $z$。沿删量用 $D_y\log h_o=2k_{oy}h_y\lesssim g_r h_y$，积分只付两端 $J$ 之差。故先在逐行极限中提取 $H_o$，再沿 $z\to\infty$ 提取，极限仍有依赖 $r$ 的严格正下盖。测度传递用 $0\le H_i\le1$ 和所选零边界，外部质量在最后一次极限消失。得到 (3)。

若 $\mu\{p>0\}>0$，取其中一个 $\mu$ 微分点 $o$，$p(o)>0$，且有任意小半径 $r$ 使 $\mu(Q_r(o))\le 32\mu(Q_{r/2}(o))$。后一个条件几乎处处成立，否则沿二进尺度迭代得 $\mu(Q_r(o))\le C_o r^5$，对常数和起点作可数分组，再用三维网格覆盖即得零测度。可先取倍数 $16$ 用四次幂作同样论证，再略向上挪半径取零边界。由 (3)，
$$
       \int p\,d\theta_Q\ \ge\
        c_Q\left[C^{-1}p(o)\mu(Q')-C\int_Q|p-p(o)|\,d\mu\right]>0
$$
对充分小的这些盒成立。故 $X(p)>0$ 有正质量。换号即得 (1)，另一向由 $\int X\,d\Lambda=\mu$ 直接给出。

## 正部隔成任意多片，负部不动

正端只需考察 $g=p_+,h=p_-$，其余表示给完全相同的非零谱，由两权 (1) 的单纯可见性和单变量分布的唯一性。固定 $j$，取互相正距的 $j$ 个连续性小盒，各有 $\int_{Q_i}g\,d\mu>0$，记 $g_i=g\mathbf1_{Q_i}$。逐行以共同的有界权逼近 $g,h$ 得 $c_n,d_n$，并以 $c_{i,n}=c_n|_{Q_i}$ 逼近各片。定义
$$
            \lambda_{i}(z)
                 =\lim_n\lambda_1^{v-zd_n}(c_{i,n}) .
$$
固定 $z$ 由两权稿的消元，这是真实极限，恰为相应一对算子的
$(I+zB_i)^{-1/2}A_i(I+zB_i)^{-1/2}$ 的顶。不同 $i$ 不共用表示。

对任意大 $L$，按 (1)，$X(g_i-Lh)>0$ 有正质量，故 $A_i-LB_i$ 有正谱。取给出严格正值的向量作 Rayleigh 商即得
$$
       \lim_{z\to\infty} z\lambda_i(z)
           =\lim_{z\to\infty}
              \sup_{u\ne0}\frac{\langle u,A_i u\rangle}
                             {\langle u,B_i u\rangle+\|u\|^2/z}
           =\infty .                                               \tag{4}
$$
这一步只要求比值趋于无穷，未假设 $\lambda_i(z)$ 有与 $z$ 无关的正下盖。

对每个固定 $z$，在底表 $v-zd_n$ 将第 $i$ 片正方向改乘 $1/(4j\lambda_i(z))$。各片首倒根趋于 $1/(4j)$，任意部分和的首倒根最终至多一，由分块 (2) 及每个固定倍 $F(b)=o(1)$。对两组片的和 $a_1,a_2$，$a=a_1+a_2$，有
$$
      \int_1^{L'}\sqrt{\Gamma_{a_1 a_2}(v-z d_n-y a)}\,dy
             \lesssim_{\rm 距离}
                    \int_1^{L'}D_aJ(v-z d_n-y a)\,dy
             \lesssim_{\rm 距离} J(v).
$$
由无宿主两标。右端常数不读 $z,L'$ 或放大系数。任意预定有限段上最终仍非负，因为先固定 $z$。按 09 分离片排名 (1)–(2) 有限次合并，得合方向第 $j$ 枚至少 $\delta_j>0$，此数不读 $z$。用正方向单调和齐次性还原，得到
$$
         \liminf_n\lambda_j^{v-zd_n}(c_n)
                     \ge 4j\delta_j \min_{i\le j}\lambda_i(z) .
$$
依 (4) 取固定 $z$ 使右端大于 $1/z$。在 $g,h$ 这一对的表示上再用消元，$zA-(I+zB)$ 至少有 $j$ 个正方向，故 $A-B$ 也有。$j$ 任意即为 (2)。这里先分片分别求加量，再在同一负底表上合并；未把三块以上的方向代入一份行列式。
