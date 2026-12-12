# 一次齐次的实场比较与转移概率

采用[逐层比较](kernel.md)的图、场和 $\Gamma$，取 $p=1$。固定 $h>0$，定义
$$
    B_{ij}(h)=\int_0^\infty \Gamma_{ij}(t h)\,dt,\quad
    P^h_{ij}=B_{ij}(h)h_j,\quad
    T_{ijk}(h)=-\int_0^\infty t\,\kappa_{ijk}(t h)\,dt .
$$
$\kappa_{ijk}$ 为带场三阶累积量。此页符号 $B$ 只表示积分协方差。

## 两点与三点

$B$ 是对称非负半正定核，$T$ 对所有置换不变，逐项非负，固定任一标记时另两标记组成半正定矩阵。并有
$$
 \boxed{\qquad
     \sum_j h_j B_{ij}=1,\qquad
     \sum_k h_k T_{ijk}=B_{ij},\qquad
     -\partial_{h_k}B_{ij}=T_{ijk}.
        \qquad}                                                     \tag{1}
$$
第一式沿射线积分磁化导数，第二式沿射线分部积分协方差，第三式直接求导。固定有限图和严格正场时无穷远各导数均指数衰减。正号分别由 FKG 和 GHS。三点的矩阵序由[模比较 (1)](modulus.md)所给的 $\Gamma$ 逐坐标按半正定序非增。

所以 $P^h$ 是以 $h$ 为可逆测度的转移概率。对每一站 $i$，$h_j h_k T_{ijk}$ 是两个 $P^h_{i,\cdot}$ 的对称耦合，且为半正定矩阵。其相对于独立耦合的差仍半正定，因对任意有号 $u$，
$$
     \sum_{j,k} T_{ijk} u_j u_k
                       \ge\Big(\sum_j B_{ij}u_j\Big)^2,            \tag{2}
$$
在左侧内积中对 $u,h$ 用 Cauchy 即得。若 $B_{ij}>0$，还可写
$$
   D\log B_{ij}(h)[h v]
                 =-\sum_k \frac{h_k T_{ijk}}{B_{ij}}\, v_k ,
$$
右侧是负的概率平均。

## 按剂量积分的磁化

令
$$
     M_i(h)=\exp\left\{\int_0^\infty
        [m_i(t h)-m_i(t\mathbf1)]\frac{dt}{t}\right\}.
$$
它是逐坐标非减、一次齐次的凹函数，$M_i(\mathbf1)=1$。事实上
$$
     D\log M_i(h)[u]=\sum_j B_{ij}(h)u_j,\qquad
    \frac{D^2 M_i(h)[u,u]}{M_i(h)}
       =\Big(\sum_j B_{ij}(h)u_j\Big)^2-\sum_{j,k}T_{ijk}(h)u_j u_k\le0 .
                                                                    \tag{3}
$$
由 (1) 对 $u=h$ 取值即得齐次性。因此有对任意严格正的 $h,k$ 同时成立的精确比较
$$
     \boxed{\qquad
      \left(\sum_j P^k_{ij}\frac{h_j}{k_j}\right)^{-1}
            \le \frac{M_i(k)}{M_i(h)}
            \le \sum_j P^h_{ij}\frac{k_j}{h_j} .
      \qquad}                                                       \tag{4}
$$
分别对两边作切平面上盖。用 $h=\mathbf1$ 特别得到 $M_i(k)\le(K_1 k)_i$，齐次源取等。另一方面，只保留第 $i$ 个源有
$$
      c_i k_i\le M_i(k),\qquad
        c_i=\exp\left\{\int_0^\infty
                     [\tanh t-m_i(t\mathbf1)]\frac{dt}{t}\right\}>0 .
$$
有限图上 $k_i>0$ 就可直接延拓积分，其余 $k_j$ 允许零。若 $k_i=0$，场强趋无穷时该站磁化仍严格小于一，取 $M_i(k)=0$。以上凹性和单调性保留，在 $h_i>0$、$k_i>0$ 且其余坐标可零时，(4) 中各个平均按 $\sum B_{ij}(h)k_j$ 直接取值。

## 压强差的梯度

[逐层稿](kernel.md)中的 $E_1$ 满足
$$
  \boxed{\quad
   \partial_i E_1(h)=\log\frac{h_i}{M_i(h)},\qquad
   E_1(h)=\sum_i h_i\log\frac{h_i}{M_i(h)},\qquad
   D^2 E_1(h)=\operatorname{diag}(h_i^{-1})-B(h).
  \quad}                                                            \tag{5}
$$
首式由积分下求导及 $M_i(h_i\mathbf1)=h_i$。一次齐次性给第二式，最后一式由 (3)。指标窗 $h=\mathbf1_A$ 有
$$
    E_1(\mathbf1_A)= -\sum_{i\in A}\log M_i(\mathbf1_A)
        \ \ge -\sum_{i\in A}\log\Big(\sum_{j\in A}K_1(i,j)\Big)
        \ \ge \sum_{i\in A,j\notin A} K_1(i,j).                    \tag{6}
$$
这里 $K_1=B(\mathbf1)$。正源时还有
$$
         0\le D^2 E_1(h)[u,u]\le \sum_i u_i^2/h_i ,
$$
由[逐层 (5)](kernel.md)和 $B$ 的半正定性。这说明对任意固定非负场比较源强时，可以精确读出涉及 $\log$ 的一次齐次余项。

## 无限格传递

在题定临界自由态，有限支撑 $h$ 时 $M_i(h)$ 对任一 $h_i>0$ 都由同一积分给出。小强度以[体积项 (6)](volume.md)中的齐次磁化 $m(t\|h\|_\infty)$ 和 $m(t)$ 为界，大强度用 $m_i(t h)\ge\tanh(t h_i)$。因此 $c_i$ 是与 $i$ 无关的固定正常数，(5) 只在 $h_i>0$ 的活动支撑上读梯度与 Hessian。(6) 未变。

对 $0<d\le h_i\le D<\infty$ 的整个无限格，也有 (1)–(4)。具体取自由盒耗尽，$m_i(t h)$ 与有限阶原矩由 GKS 传递，$B(h)$ 逐项及整行绝对和收敛，因 $B(h)\le d^{-1} K_1$ 逐项成立且[逐层稿 (6)–(7)](kernel.md)已给紧性。对 $T$，有限图的 $t$ 尾在任一固定三点上一致小，靠近零时直接由有界自旋，靠近无穷时用单站大场的负自旋概率上盖。其对 $k$ 的尾和可由
$$
                 \sum_j h_j T_{ijk}=B_{ik}
$$
控制，故也无质量逃逸。场变量按有限个坐标求导时同样有积分支配，(1) 的微分式保留。其余结论直接取极限。对有正下界的剖面未使用无穷体积的未扣除总压强。

该核把实场同一剂量轴上的全部读数压成概率平均。不同格宽下固定剖面的 $M_i$ 仍须比较，(4) 中的转移概率自身也随剖面变化。
