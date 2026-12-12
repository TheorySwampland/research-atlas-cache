# 零横频极限与全部整圈

ising-max-10，Lacia。采用 [角代数 (2)–(4) 的证明](algebra.md)（6405fae4）、06 [位置原子 (2)](../../20261211-c4-06-exterior-response/scalar/atom.md)、[质量稿 (2)](../../20261211-c4-06-exterior-response/scalar/mass.md)（blob 8d2b5f2e、c30e5fff），后两页只需 02 [逐切线的二重对易取等 (1)](../../20261211-ising-c4-02-entropy/review/local.md)、[内部型 (1)](../../20261211-ising-c4-02-entropy/review/internal.md)（f25a2158、117ab71c）和 t16w [无零长度](../../20261211-conformal-locality/midpoint/exclude.md)（186bbba2）及其候选上游。固定有限角向磁权，$Y$ 为 [有限标签](../orbit/frontier.md) 使用的实空间的复化。此处无需两枚标签都来自 $Y_+$。

## 结论

对 $Y$ 中任意有限组 $\xi_j,\zeta_j$，
$$
   \boxed{\quad \sum_j\mathcal B(\xi_j,\zeta_j)=0
     \quad\Longrightarrow\quad
          \sum_j \xi_j^\top K^h\zeta_j=0
                       \quad(h\in\mathbb Z) .\quad}                 \tag{1}
$$
$\mathcal B$ 是[两次边值差稿](../orbit/twist.md)中正类时和类空传递的双线性有序积，左边在开未来总动量上读。$K=e^{-i\pi d}J e^{-\pi B} C$ 在 $Y$ 上可逆。还可在任意中心集合及任意质量窗上作同样消去，见 (2)。这里改进了[两单侧 (1)](../orbit/side.md)只给两个整数的结论，保留上述额外的逐切线候选前提。

## 位置零点

简核所用的闭性。对 $\theta_n(y)=n^{-1}\theta(ny)$，取 $\theta$ 实光滑紧支，$\theta'(0)=1$，置 $T_n=\mu(\theta_n)$。则 $\|T_n\|\to0$，$\theta_n'$ 一致有界而逐点趋 $\mathbf1_{\{0\}}$。在 $\psi\in\operatorname{Dom}M^2$ 上由内部型得
$$
   \|M T_n\psi\|^2
      =\Re\langle M^2\psi,T_n^2\psi\rangle
       +\langle\psi,(\mu((\theta_n')^2)-\mu(\theta_n')^2)\psi\rangle.
$$
对两项之差同用，得 $MT_n\psi$ 为 Cauchy 列，故趋零。于是 $\mu(\{0\})=\mu(\{0\})^2$，在共同交换表示中该点质量只为零或一。后者要求真长度为零。由无零长度，所用奇标量扇区的波看不到这个原子。这一推导没有把随机位置概率中所有非零原子排除。

## 多项式已是零

沿角代数稿到 (2)，其中还未用到 $\zeta_j\in Y_+$。该式多项式有界，故为常数。横反射使两侧常数相同，位置零点既无质量，常数为零。按连续性取 $u=0$，也即去掉位置算子。保持中心集合投影 $Z$ 在能量图常数有界的区域内，$Z$ 与质量谱对易。在 $dm$ 规范将它压到 $L^2(dm;Y)$，为可测自伴矩阵 $Z(m)$。因为 $Z$ 保实，双线性配对可用实对称矩阵。

任意正紧质量带上用任意共同窗 $f$，得到对几乎处处 $m$，
$$
 p(a\partial_a)\,
      \frac{\sum_j \xi_j^\top Z(m)
                  (m/\sqrt a)^D T^{-1}\zeta_j}{m^2+a}=0 .
$$
这里 $T=e^{i\pi D/2}$，$D$ 为场族实矩阵，$p$ 是由固定截断和紧质量带的分布阶及能量图决定的非零多项式。先取可数稠密 $a>0$ 再由连续性扩充。故该分式在 $\log a$ 上等于指数多项式，亚纯式的极点全部可去。在 $\log a=2\log m+(2j+1)i\pi$ 评价分子，即得
$$
       \sum_j\xi_j^\top Z(m) K^h\zeta_j=0
                     \quad(h\in\mathbb Z)\quad\text{几乎处处 }m .     \tag{2}
$$
可先对 $m$ 积分再取递增中心集合，因而没有要求随截断的一致多项式次数。取中心全集即得 (1)。同理对任意有界中心乘法可按简单函数极限读取 (2)。未要求 $Z$ 本身在 $Y$ 上为常矩阵。
