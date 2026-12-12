# 用远端磁荷作时间后的一阶抵消

ising-05 · Lacia。有限图恒等式与原格候选条件推论。使用 01 [删根的前两矩 (3)][incidence]、[远端 (5)][interaction]，接 09 [空环的分离列 (4)][area]。本页的正窗 $v$ 可任意集中，要求严格在首根前。以下导数的分母都是真实读数。目的在于分别计入单根放大和沿途新命中一枚观测站的费用。

## 等式

先固定有限连通零场铁磁图。沿单调角表 $u$，切向量 $w\ge0$ 非零，$q_i=-\partial_i\log M(u)$，$\Gamma_{ij}=\partial_j q_i$，均以虚角为变量。选一参考站 $y$、一常数 $b>0$。置
$$
       j=q_y/b,\qquad h_i=\partial_i j=\Gamma_{yi}/b,\qquad
                a_i=q_i/\sqrt{h_i}.
$$
$j$ 为时间，下标 $i$ 的变量可以与参考站重合。因为 $\Gamma_{yw}\ge G_{yw}>0$，时间可用。取端点 $y,w$ 的双流根 $K$，按删根后的纯虚配分比平方倾斜，具体即 [01 的 $\mathbb P_*$][incidence]。$D=G-K$，$q_i^D$ 在缺站补零。写
$$
     \Delta_i=q_i-q_i^D,\qquad P_i=\Pr_*(i\in K).
$$
有 $0\le\Delta_i\le q_i$，并且
$$
 \boxed{\begin{aligned}
      h_i\,\frac{dq_i}{dj}&=P_i+E_*\Delta_i^2,\qquad
                          \frac{dh_i}{dj}=2 E_*\Delta_i,\\
      \frac{da_i}{dj}
              &=\frac{P_i-E_*(\Delta_i q_i^D)}{h_i^{3/2}},\qquad
      0\le\frac{d\sqrt{h_i}}{dj}\le a_i .
 \end{aligned}}                                                     \tag{1}
$$
首行就是上述删根式乘 $b/\Gamma_{yw}$ 换单位。次行仅用商法则。$P_i$ 的系数为一，不把整份 $\Delta_i^2$ 作为命中。此处也未断言 $a_i$ 单调。

在题定原格取 $b=G(0,y)$，先固定格表自由耗尽，再送 $|y|\to\infty$，左边改为 $j=J(u)$、$h_i=DJ(u)[e_i]$，$h_i(0)=1$。沿任一固定有限表和首根前紧段，端点导数收敛来自[有号投影与磁泛函 (2)–(3)][charge]对多项式乘指数的传递，$DJ(u)[w]\ge|w|$。无需先定义整张余图的远端极限。(1) 中的 $P_i-E_*(\Delta_i q_i^D)$ 整体有极限，可单独对正项用上极限。以下取时间从零至 $J=J(v)$，允许沿逐段非负方向的有限路径最终到 $v$。

## 变动与费用

令 $H_i=\max_{0\le j\le J}a_i(j)$。在有限图先用 (1)，再按上一节取极限，有
$$
 \boxed{\begin{aligned}
     H_i &\le
       \limsup_{y\to\infty}\limsup_{\rm vol}
                       \int \frac{P_i}{h_i^{3/2}}\,dj ,\\
     q_i(J)&\le H_i\left(1+\int_0^J a_i(j)\,dj\right)
                                          \le H_i(1+J H_i),\\
     \int_0^J \frac{dq_i}{h_i^{3/2}}&\le\tfrac32 H_i .
 \end{aligned}}                                                       \tag{2}
$$
第一行对任意非负有限和也成立，先求和再取上极限。确实每一项分别选达到最大值的位置，按原来的源路径参数固定它，积分只到此处，再靠非负延至终点。第二行用 (1) 最后一式。末行按 $h_i$ 非减作 Stieltjes 分部积分，端点不超过 $H_i/h_i(J)$，余项不超过 $(3/2)H_i(1-1/h_i(J))$。还有 $h_i\le1+J q_i$，直接取 $\Gamma_{yi}\le G_{yi}+q_y q_i$ 的远端极限。故
$$
        H_i\ge\frac{q_i(J)}{\sqrt{1+J q_i(J)}}.                   \tag{3}
$$
当实际近首根的放大为一份单极时，分子和分母在该极点尺度上同阶。若作高荷斜率估计，(2) 中的 $P_i$ 与 (3) 均需要保留。

## 空环的费用

按 [09 面积稿 (4)][area]取 $N$ 枚半宽 $s$ 的分离格盒，每盒全体 $q_i(v)\ge d g_s$，令 $\mu$ 在每盒体均匀、总权 $1/g_s^2$，这里总权指单盒。$g_s$ 是原格二点平方根。将 (2)–(3) 求和，$x/\sqrt{1+Jx}$ 递增，得
$$
 \boxed{\quad
   \limsup_{y\to\infty}\limsup_{\rm vol}
        \int E_*\sum_{i\in K}\frac{\mu_i}{h_i^{3/2}}\,dj
              \ \ge\ \sum_i\mu_i H_i
              \ \gtrsim_d\ \frac{N}{g_s\sqrt{1+Jg_s}} .
 \quad}                                                              \tag{4}
$$
若能把左端压至 $C J$，便有 $N^{2/3}\lesssim 1+Jg_s$。此步单独仍达不到面积稿 (5) 所需的全部上幂区间，因为只知滑动上幂 $\beta<3/4$。09 正查移心二阶式。另一个可利用的条件是 $H_i$ 由同一剂量行、同一个时间给出，早期值小的站在 (2) 第二行还可节省。没有在这里假设 $P_i$ 可用普通未倾斜的命中率上盖。

[incidence]: ../../20261211-c4-01-dilation-order/covariance/incidence.md
[interaction]: ../../20261211-c4-01-dilation-order/covariance/interaction.md
[area]: ../../20261211-ising-c4-09/projection/area.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
