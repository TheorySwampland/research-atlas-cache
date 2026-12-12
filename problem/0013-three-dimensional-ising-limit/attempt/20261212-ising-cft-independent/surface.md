# 未出现指数衰减时，二点须严格高于二次反幂

本页不使用热臂输入。$G$ 为任一三维齐次最近邻铁磁 Ising 零场自由态的二点，$a(j)=G(0,je_1)$，$j\ge0$。定义
$$
    H(s)=1+\sum_{\substack{1\le l\le s\\l\ {\rm dyadic}}} l^2a(l).
$$
以下只需 $s$ 为二幂整数。对 $n>s$，
$$
     \boxed{\quad a(n)\le C\,\frac{s^2a(s)}{H(s)}\,a(n-s).\quad}
 \tag{1}
$$
常数独立于温度。与只取一层固定粗格的分隔估计相比，分母累加了从一到 $s$ 的面内尺度。

## 反射比较

对 $\mathbb Z^3$ 上非负最近邻耦合，若对轴面或形如 $x_i\pm x_j=k$ 的镜面反射不变，且原点与 $z$ 在同一侧，则 $G(0,z)\ge G(0,\vartheta z)$。此处坐标面可以在站点或键中点，斜面 $k$ 为整数。先取镜面对称有限自由图，同侧配对点定义 $U_i=(\sigma_i-\sigma_{\vartheta i})/2$ 与 $V_i=(\sigma_i+\sigma_{\vartheta i})/2$。固定哪些点 $U_i\ne0$ 后，$U$ 的符号是一个零场铁磁模型，因为成对的键只贡献 $2J(U_iU_j+V_iV_j)$，镜上点只连 $V$，穿越键中点的单键只依赖是否一致。故所求差 $2 E U_0 U_z$ 非负。斜面没有从一侧直接跳过站点镜面的最近邻边。再作对称自由耗尽。

特别对齐次模型有
$$
       a(|z|_1)\le G(0,z)\le a(|z|_\infty),\qquad a\ \text{非增}.
 \tag{2}
$$
上界用坐标反射把多余分量逐个置零。下界在非负象限对 $(u,v)$ 用 $x_i-x_j=u$ 的反射得到该点相关不小于 $(u+v,0)$ 的相关，再迭代。对周期 $R$ 的立方对称模型，若允许全部粗格对称镜面，同一结论在 $R\mathbb Z^3$ 上成立，坐标镜与斜镜的常数分别为 $R/2$、$R$ 的整倍数。下文周期模型只用偶 $R$。

## 分隔估计

取 $F=\partial Q_s(0)$。先记有限零场铁磁图上 $F$ 分隔 $x,y$ 时的二次型不等式，$u,v\ge0$，
$$
  2uvG(x,y)\le
      \sup_{\substack{b\ge0\\\operatorname{supp}b\subset F}}
      \left(2\sum_{i\in F} b_i[uG(x,i)+vG(y,i)]-\sum_{i,j\in F} b_iG(i,j)b_j\right).
 \tag{3}
$$
这是 t16v [有限分隔集稿 (4) 后](../20261211-tangent-uniqueness/core/barrier.md)的式子。为明确其适用范围，给一个只用二次型的证明。对所有逐边不超过给定键的 $K$，置 $h=u\delta_x+v\delta_y$，令
$$
       V(K)=\min_{b\ge0,\ {\rm supp}\,b\subset F}(h-b)^t G_K(h-b).
$$
$G_K$ 严格正定，因有限图所有自旋图样有正概率，故有连续的唯一极小点。对 $w=h-b$ 令 $m=G_K w$，极小条件给 $m_i\le0$ 于 $F$，$b_i m_i=0$。由 [Ding–Song–Sun 外场协方差比较](https://arxiv.org/abs/2107.09243)，
$$
       \partial_{K_{ij}} V
       = \left.\partial_t^2 E_{K,tw}\sigma_i\sigma_j\right|_{t=0}
       \le 2m_i m_j .
$$
这里用极小点夹逼差商，再用截断相关沿任意实场方向在零场取最大。选 $K$ 极大化 $V(K)-\epsilon\sum_e K_e$，在每条正边上有 $2m_i m_j\ge\epsilon$。故非平凡连通分量上 $m$ 同号且不为零。若分量碰 $F$，则全为负，按互补条件该分量上 $w^t m=h^t m\le0$，与正定性和 $m\ne0$ 矛盾。孤立的 $F$ 点最小值是零，其余分量至多含一个源。故 $V(K)\le u^2+v^2$。比较原图再令 $\epsilon\downarrow0$ 即得 (3)。对无限齐次图取自由耗尽，$F$ 固定，二次项在正锥上至少为 $\sum b_i^2$，故上确界可传递。

将 $F$ 分成至多 $C(s/l)^2$ 个直径至多 $l$ 的小块，$l$ 取 $1$ 至 $s$ 的二幂。由 (2)，对非负 $b$ 和 $M=\sum b_i$，
$$
        b^tGb\ \ge\ c\,M^2 H(s)/s^2.
 \tag{4}
$$
确实，先用 $\sum b_i^2\ge c M^2/s^2$。再令 $c_l=a(3l)$，对每个 $l<s$ 以增量 $c_l-c_{2l}$ 计同块对，最后一层取 $c_s$。各对的增量和由其最小同块层的 $c_l$ 上盖，分块不必嵌套。每层同块权至少为 $c M^2 l^2/s^2$。望远镜相加得到 $\sum_l l^2 c_l$ 的固定倍，因 $c_l\ge a(4l)$，补上初始常数即证。对角项和层和两种下界取平均即可。

取 $x=0,y=ne_1$，(3) 中两个线性项分别至多为 $uMa(s)$、$vMa(n-s)$。先优化 $M$，再选 $u a(s)=v a(n-s)$，即得 (1)。某项为零可用极限。

## 不出现收缩时的累积

固定 $0<\epsilon<1/(2C)$，$C$ 取自 (1)。若有 $s$ 使
$$
                      s^2a(s)<\epsilon H(s),
 \tag{5}
$$
则每增加 $s$ 格，轴向二点至多为原来的一半（起点正整数）。若从二幂 $R$ 到 $2^J R$ 的各个二幂均无 (5)，则 $H(2^j R)\ge (1-\epsilon)^{-1} H(2^{j-1}R)$。由 $H(R)\ge R^2a(R)$，某个绝对 $\delta>0$ 满足
$$
      a(2^j R)\ge\epsilon\, 2^{-(2-\delta)j}a(R)
                 \qquad(0\le j\le J).
 \tag{6}
$$
可缩小 $\epsilon$ 使 $0<\delta<1/2$。正是 (6) 中的严格幂足以抵消后面的对数损失。
