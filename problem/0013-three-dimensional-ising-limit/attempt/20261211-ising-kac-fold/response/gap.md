# 任一实际切线都严格离开单星上界

本页使用 t13s 的[有号四阶谱隙 (2)][pair]及[磁荷稿 (3)][charge]中的归一格胞、固定实窗指数矩传递。保留这些上游候选前提。不要求尺度律。取任一条方差归一的三维磁切线 $X$，也允许固定正倍数。对光滑紧支实窗，记
$$
       K(f,g)=E[X(f)X(g)],\qquad M(h)=E e^{X(h)},\qquad
                 C(h)=D^2\log M(h).
$$
取 $c>0$ 为[四阶稿 (2)][pair]的常数，故对 $f,g\ge0$ 和任意有号 $v$ 有
$$
      \kappa_4(X(f),X(g),X(v),X(v))
                           \ge-2(1-c)K(f,g)K(v,v).
$$
所有下盖对给定实源上的全部有号测试同时成立。

## 共同实场的严格配分比较

若 $a,b\ge0$，则
$$
  \boxed{\quad
 M(a+b)^2 C(a+b)-M(a-b)^2 C(a-b)
                         \ \succeq\ 4c\,K(a,b)\,K .
 \quad}                                                           \tag{1}
$$
证明时取 $X,Y$ 独立同律，写 $S=X+Y,\ D=X-Y$。左端测试 $v$ 得
$$
  E[D(v)^2 e^{S(a)}\sinh S(b)]
    \ \ge\ E[D(v)^2 S(a)S(b)]
    =4K(v,v)K(a,b)+2\kappa_4(X(v),X(v),X(a),X(b)).
$$
不等式先在有限自由格上使用。给定逐站同异号标签，$D$ 和 $S$ 在各自诱导子图上独立，前一因子为平方，后一因子中所有保留的偶矩都非负。固定窗先送自由宿主再送格距，或逐个固定阶传递后由指数矩绝对收敛求和。因此即使 $v$ 改变符号也成立。末式是同律两层直接展开。谱隙即给 (1)。这里 $c$ 不依赖实场强度，场强只出现在左侧配分中。

## 有号测试下的单星余项

取三枚非负非零光滑紧支实窗 $a_i$，照[单星稿](star.md)定义 $h_t,Z_t=M(h_t),C_t=C(h_t),m_t=D\log M(h_t)$。$b=\frac14\sum_t m_t$ 为实线性泛函。其余沿用 $\Delta_i,P,\gamma$ 及
$$
                 R_t=Z_t C_t-\frac{\gamma}{Z_t} b\otimes b.
$$
先验证 $\Delta_i>0$。用 $a_i$ 作共同背景，$a_j,a_k$ 作两个增量方向。$\Delta_i>0$ 等价于
$$
             \int_{-1}^1\int_{-1}^1
                    C(a_i+s a_j+t a_k)[a_j,a_k]\,ds\,dt>0.
$$
被积式由 FKG 非负，且在 $s=t=0$ 处至少为 $K(a_j,a_k)/M(a_i)^2>0$。下盖可直接在两副本上把 $D(a_j)D(a_k)$ 与 $e^{S(a_i)}$ 配对，给定标签后前者期望非负，后者期望至少一。故 $\gamma$ 有限。

将[单星稿 (4)](star.md)按上述固定窗传到切线。确实该稿中的站点向量取原格场单位乘对应窗的格胞积分，$h_t$ 为相应正负组合。各项只用指数矩及其与一、二枚固定读数的乘积，故可先在有限图操作再传递。记
$$
   \xi=\max_{\{i,j,k\}=\{1,2,3\}}
          \frac{4c K(a_i,a_j+a_k)}{Z_0+Z_i},\qquad
   \eta=\min\left(1,\min_{\{i,j,k\}=\{1,2,3\}}
                                \frac{Z_j+Z_k}{Z_0}\right).
$$
则 $\xi,\eta>0$，并且
$$
  \boxed{\qquad
       R_0\succeq \xi K,\qquad
      \sum_t w_t R_t\succeq w_0\,\eta\xi K
              \quad(0\le w_i\le w_0,\ 1\le i\le3).
  \qquad}                                                        \tag{2}
$$
尤其对全正背景，
$$
    \gamma b(v)^2
                \le Z_0^2 C_0[v,v]-Z_0 \xi K(v,v).                 \tag{3}
$$
在相同的固定窗条件下，有限图允许一枚星取等；实际切线则在每个非零方差方向都有统一余量。

证明取任意 $v$，记 $r_t=R_t[v,v]$。由 (1)，
$$
      Z_0 r_0-Z_i r_i
          \ge 4c K(a_i,a_j+a_k)K(v,v).
$$
又 $r_0+r_i\ge0$，故 $r_0\ge \xi K(v,v)$。为核对第二项，置 $T=\sum_t r_t,\ Z=\sum_t Z_t,\ A=Z_0+Z_i,\ B=Z_j+Z_k$。由[单星稿 (4)](star.md)，
$$
             (B/Z)T\le r_0+r_i\le(A/Z)T .
$$
将三个上界相加得 $2r_0+T\le(2Z_0+Z)T/Z$，即 $T/Z\ge r_0/Z_0$。于是下界给 $r_0+r_i\ge (B/Z_0)r_0$。由于 $r_i+r_j\ge0$，至多一个非零编号的 $r_i$ 为负，$w_0>0$ 时加权和除以 $w_0$ 至少为 $r_0$ 与三个 $r_0+r_i$ 的最小值。即得 (2)。还得到更直接的自由平均下盖 $\sum R_t\succeq (Z/Z_0)\xi K$。

## 限制

本页比较同一条切线上的四个实场背景。给定源时的常数可以取遍实际切线的正下界，依赖各固定窗二点正性、指数矩连续性和紧性。这里没有在源形状变化或强度趋于无穷时取得一致常数，也没有把同一图上的余量作为两条切线的距离。

[pair]: ../../20261211-tangent-uniqueness/rigidity/pair.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
