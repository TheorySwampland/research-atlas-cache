# 半球两侧热核的差

Lacia，ising-12（t17x）。固定三维单位键最近邻、精确临界、无限体积零场自由态。用 02 的[一枚自旋与同尺度圆盘](../20261211-ising-c4-02-entropy/glide/site.md)及[半球分解 (3)](../20261211-ising-c4-02-entropy/glide/hemisphere.md)。本机稿的 Git 对象短号分别为 `c329a1e168`、`7423ecb601`。半球分解由两端同期得到，以下采用 02 已写全的赤道约定。式 (1)–(6) 是对该分解的有限秩恒等式。由这些量推出 C 还要用上述工作稿的原格、场网、回归及排慢漂移输入。

## 模型与记号

$R$ 为正整数。零层盘 $I_R=\{z\in\mathbb Z^2:|z|<R\}$，正壳取 $x_0>0,\ R-1<|x|\le R$。指标 $b$ 包含正壳的图样和每条跨盘缘零层键的一枚辅助符号，负壳按镜像编号。$m_b=\pm1$ 只读 $p=Re_0$ 的自旋，$M=\operatorname{diag}(m_b)$。给定面内外自旋 $a,c$，一条跨键两端 $s,t$ 所用辅助符号的条件律正比于 $\exp[\gamma\tau(s+t)]$，其中 $\cosh(2\gamma)=e^{\beta_c}$。两份壳用条件独立的辅助符号。这个因子抵消的是零层跨键指数的一半。对竖键，$z\in I_R$ 蕴涵 $1+|z|^2\le R^2$，盘外则 $1+|z|^2>R^2$。因此正壳及辅助符号分隔盘内、盘外与上侧的两份权。此处须保留 $R$ 为整数。全实格距由 02 同尺度圆盘稿及其依赖处理。

以 $U,V$ 表 02 半球稿的 $K,L$。二者把壳指标的实欧氏空间分别送入盘内计数空间和盘外边际二次空间。$U,V$ 是有限秩实算子，$P=U^*U,\ Q=V^*V$。将真空及磁波视为从外至内的实 Hilbert–Schmidt 算子，写成
$$
       T=UV^*,\qquad W=UMV^*,\qquad
       \|T\|_{\rm HS}^2=1,\quad \|W\|_{\rm HS}^2=G(2Re_0)=:g.
$$
这里 $W(a,c)$ 为 $T(a,c)=\sqrt{\pi(a\mid c)}$ 乘 $E[\sigma_p\mid a,c]$，$\pi$ 是零层律。$P_{bd}Q_{bd}$ 是两壳图样的联合概率。对矩阵计算只需 $P,Q,M$。

## 两个参数的恒等式

设 $A=TT^*$，$B=T^*T$。以 $E^A_\alpha,E^B_\beta$ 表各特征值投影，含核。定义
$$
       w_{\alpha\beta}=\|E^A_\alpha W E^B_\beta\|_{\rm HS}^2,\qquad
       K_s=P e^{-sQP},\qquad L_t=Q e^{-tPQ}.
$$
如下等式中的 $\circ$ 表逐项乘积，撇号对矩阵本身的时间参数求导。
$$
 \boxed{\begin{aligned}
 K_s&=U^*e^{-sA}U,\quad L_t=V^*e^{-tB}V,\\
 m^{\mathsf T}(K_s\circ L_t)m
   &=\|e^{-sA/2}W e^{-tB/2}\|_{\rm HS}^2
      =\sum_{\alpha,\beta}w_{\alpha\beta}e^{-s\alpha-t\beta}.
 \end{aligned}}                                                   \tag{1}
$$
第一行逐幂乘开，第二行用实对称性及迹的循环性。两份热核各在矩阵序下完全单调，不能推得每一条目非负。以 $K_\infty,L_\infty$ 表时间无穷的极限。令
$$
 \begin{aligned}
     Z&=K_\infty\circ L_\infty,\qquad
     J_c=\int_0^\infty
          (c K'_{ct}\circ L_t-K_{ct}\circ L'_t)\,dt
                   &&(c>0),\\
     H_c&=\tfrac12(J_c+J_{1/c})-Z .
 \end{aligned}                                                     \tag{2}
$$
积分逐项绝对收敛，因固定 $R$ 只有有限个不同正特征值，求导消去对应的零谱项。没有对 $R$ 取一致谱隙。逐项积分得
$$
 \boxed{\quad
 m^{\mathsf T}H_c m=
  \sum_{\alpha+\beta>0}
     \frac{\beta^2-\alpha^2}{\alpha^2+\beta^2+(c+c^{-1})\alpha\beta}
           w_{\alpha\beta} -w_{00} .
 \quad}                                                            \tag{3}
$$
特别地 $|m^{\mathsf T}H_c m|\le g$。$Z$ 半正定，且 $m^{\mathsf T}Zm=w_{00}$，这项解决两头同时落在核里的情形。

## 每行的消去

有
$$
     K_sL_t=PQe^{-(s+t)PQ},\qquad
     K'_sL_t=K_sL'_t=-(PQ)^2 e^{-(s+t)PQ}.
$$
用上式的对角元求各行的和，注意 $K_\infty L_\infty=0$，得到
$$
      J_c\mathbf1=\frac{1-c}{1+c}\operatorname{diag}(PQ),\qquad
      H_c\mathbf1=0 .
$$
第一式也可直接对 $K_{ct}L_t$ 的时间导数积分，极限零由 $E_0^A U V^*=0$ 得到。故
$$
 \boxed{\quad
 m^{\mathsf T}H_c m
       =-\tfrac12\sum_{b,d}(m_b-m_d)^2 H_c(b,d)
       =-2\sum_{m_b\ne m_d}H_c(b,d).
 \quad}                                                            \tag{4}
$$
末项按有序对求和。交换 $P,Q$ 时两份 $J$ 的对称组合变号，$Z$ 不变。所以即使内外对称，也不能忽略核的处理。

## 盘上的投影

令 $D=WT^*$，与 02 同尺度圆盘稿的 $D$ 一致。在 $A$ 的特征基下置
$$
    B_R(c)=\frac1g\sum_{\alpha_i+\alpha_j>0}
                  \frac{|\widetilde D_{ij}|^2}{\alpha_j+c\alpha_i}.
$$
$B_R(c)$ 等于
$$
   \frac1g\sup_F
    \frac{|\langle W,FT\rangle_{\rm HS}|^2}
         {\|FT\|_{\rm HS}^2+c\|F^*T\|_{\rm HS}^2},                  \tag{5}
$$
零分母取零，$F$ 遍及盘内全体复矩阵。按 Schmidt 基，$FT$ 给 $\alpha_j$，$F^*T$ 给 $\alpha_i$，$D$ 的第 $j$ 列给 $\sqrt{\alpha_j}$ 乘 $W$ 的对应列。故
$$
 \boxed{\qquad
    B_R(c)+B_R(1/c)-1=\frac{m^{\mathsf T}H_c m}{g}.
 \qquad}                                                          \tag{6}
$$
左边 $c=1$ 时恰为 02 的 $B_R-1$。因此在该稿候选前提下，完整 C 等价于
$$
          \liminf_{R\to\infty}
             \frac{\sum_{m_b\ne m_d}H_1(b,d)}{G(2Re_0)}\ge0 .
$$
见[带权圆盘](weight.md)对 $c$ 的推广。

**核验边界。** (1)–(6) 只用实有限秩代数，已分别按左右乘法及谱投影检查。先前通信给出的无 $-Z$ 版本撤回。在分母为零的子空间上两个投影均为零，减去单位时贡献为负。未在题定模型上证明 (4) 的单侧符号。
