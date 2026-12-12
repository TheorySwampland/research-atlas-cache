# 原格平移的单站梯度不能可逆传递

这页回到题定三维最近邻临界零场无限自由态的原格。用 t13s [实场赔率](../../20261211-tangent-uniqueness/box/posterior.md)、t13t [严格自由表面臂](../../20261211-conformal-locality/surface/arm.md)，以及 t13v [一步正核 (4)–(6)](../../20261211-ising-kac-fold/modular/path.md)中的逐记录核及两端影响上盖。它们按候选输入使用。本页先排除逐站差有精确可逆的正传递，再在[响应比变换](balance.md)处理 t15j 的特定概率链。这里得到的是**微观不可逆性**。放大后是否仍有不可逆的可见量，是另一个问题。

## 设定与结论

写 $\Omega=\{-1,1\}^{\mathbb Z^2}$，$T(\sigma,d\tau)$ 为给定零层 $\sigma$ 后上一层 $\tau$ 的条件律，使用半空间 Gibbs 核在每个 $\sigma$ 上的版本。自旋间的耦合为 $\beta=\beta_c>0$。令
$$
   \nabla_i f(\sigma)= f(\sigma^{i,+})-f(\sigma^{i,-}).
$$
把 $\nabla_i$ 同时除以二不会改变下式。若 $M_{ij}(\sigma,d\tau)$ 为非负核，满足
$$
              \nabla_i T f=\sum_j M_{ij}\nabla_j f                \tag{1}
$$
对柱函数成立，称 (1) 为梯度的正传递。允许核读取或保留标记站本身的自旋。假定 $M$ 与水平平移相容。由 $f(\tau)=\tau_j$，
$$
       M_{ij}(\sigma,\Omega)=\tfrac12\nabla_i T \tau_j
                 \le C(1+|i-j|)^{-2p},\qquad p>1 .               \tag{2}
$$
给任意一族水平平移协变概率 $\lambda_i$ 于 $\Omega$，令
$$
  D_{ij}(d\sigma,d\tau)=
      \lambda_i(d\sigma)M_{ij}(\sigma,d\tau)
                       -\lambda_j(d\tau)M_{ji}(\tau,d\sigma) .
$$
不要求 $\lambda_i$ 对真实面律有密度。取全变差范数为总变差质量。则有只依赖原模型的 $c>0$，
$$
 \boxed{\qquad
              \sum_j\|D_{0j}\|_{\rm TV}\ \ge c .
          \qquad}                                                  \tag{3}
$$
还可只对 $|j|\le L$ 求和，$L$ 是充分大的一个固定整数，并相应缩小常数。这里 $M$ 和 $\lambda$ 同时任取。特别地，把传递退到不记标记站自旋的边状态也不能获得可逆性。后者可任取标记站填回的条件率，使得核输入忽略所填值，输出也依同一条件率填回。若边状态可逆，所得完整状态核也可逆，与 (3) 相矛盾。

## 局部两层密度

固定 $i$，$U$ 为 $i$ 与它的四个水平邻站。以下自旋在 $U$ 上的密度均相对于**均匀概率**。固定外部记录 $x=\sigma_{U^c},y=\tau_{U^c}$，两站层在 $U$ 上的联合条件密度为
$$
  F_U(a,b\mid x,y)=
       \frac{r_x(a)\,r_y(b)\,e^{\beta a\cdot b}}{Z(x,y)},\qquad
       r_x(a)=e^{\beta V_x(a)}G_x(a).                             \tag{4}
$$
$V_x(a)$ 是所有至少一端在 $U$ 的水平边的端点积之和，$G_x(a)$ 是另一侧自由半空间配分函数的相对值。具体可选固定 $a_0$，定义
$$
          G_x(a)=\int e^{\beta(a-a_0)\cdot\tau_U}
                                 T((x,a_0),d\tau).
$$
故有限能给 $F_U,G_x$ 及倒数的确定上盖。任取 $a,a'$，有
$$
       T((x,a'),d\tau)=
        e^{\beta(a'-a)\cdot\tau_U}\frac{G_x(a)}{G_x(a')}
                                         T((x,a),d\tau).           \tag{5}
$$
给定 $(x,a)$ 及下一层的 $y$ 后，$\tau_U$ 的密度与 $r_y(b)e^{\beta a\cdot b}$ 成比例。各式可先在有限自由盒使用。任一固定底面记录的上侧局部读数，其远壁影响在任意共同底场下趋零，见所引真实层核。这样传 (5) 时对每个 $x$ 成立。下一层条件密度的表达也先对柱函数作积分恒等式，再利用右边关于 $y$ 的连续性传到极限。这一处理允许 $\lambda_i$ 只支在实际面概率的零测集上。

给出用到的连续性及更强的差分上盖。若 $j\notin U$，只翻 $x_j$，则
$$
      |\nabla_j\log G_x(a)|\le C(1+|i-j|)^{-2p}.                  \tag{6}
$$
在有限盒中将 $a_0$ 到 $a$ 的外场和 $x_j$ 的外场分两次线性插值。混合导数由自由半空间第一层在任意共同实场下的两点协方差控制，积分长度有固定上盖。该协方差至多 $C(1+|i-j|)^{-2p}$，同 (2) 的证明，对有限自由盒可先用实场赔率及零场自由增域。有限盒先逐站望远镜再取极限，也给任意多站远处改变时右端的相应尾和。$r_x,F_U$ 都满足同一单站上盖及远尾上盖，翻 $y_j$ 同样成立。

## 检验两层的反向差

将 $i$ 的四邻表记为 $\eta$，写 $S(\eta)=\sum\eta_j$。对四邻的均匀概率，令
$$
    m(\eta)=\tanh(\beta S(\eta)),\quad
    e=m-\operatorname{proj}_{\operatorname{span}(1,\eta_1,\ldots,\eta_4)}m,
    \qquad v=E_{\rm unif} e^2 .
$$
$v>0$。若为零，置换对称与翻号奇性使 $m$ 是 $S$ 的常数倍，然而 $\tanh(4\beta)<2\tanh(2\beta)$。令
$$
    \alpha(a,\eta)=-e(\eta)+a[v-e(\eta)m(\eta)],\qquad a=\pm1 .
$$
有两条性质，
$$
 \begin{aligned}
 E_{\rm unif}\alpha=0,\qquad
 E_{\rm unif}[\alpha\,\sigma_j]&=0\quad(j\in U),\\
 \frac12\sum_{a=\pm1}\alpha(a,\eta)(a-m(\eta))&=v
                                         \quad\text{对每个 }\eta.
 \end{aligned}                                                     \tag{7}
$$
第一行按五站取平均，中心系数用 $E e m=v$。第二行只按中心站平均，其余邻站完全固定。

取
$$
   \Psi(\sigma,\tau)=
       \frac{\alpha(\sigma_i,\sigma_{U\setminus i})\tau_i}
         {F_U(\sigma_U,\tau_U\mid \sigma_{U^c},\tau_{U^c})}.
$$
由 (6)，
$$
       |\nabla_j^\sigma\nabla_k^\tau\Psi|
           \le C\min\{(1+|j-i|)^{-2p},(1+|k-i|)^{-2p}\}.         \tag{8}
$$
第一上盖取 $\nabla_j^\sigma$ 后直接对两种 $\tau_k$ 用相同上界，第二上盖交换次序。把任意远处表填成固定值给一批柱测试，一致逼近且有同一 (8)。

对任一柱测试 $\psi(\sigma,\tau)$，令
$$
  \mathcal B(\psi)=
      \sum_{j,k}\iint\nabla_j^\sigma\nabla_k^\tau\psi\,dD_{jk}.
$$
写 $\psi^\top(\sigma,\tau)=\psi(\tau,\sigma)$。对第二侧用 (1)，有
$$
 \begin{split}
   \mathcal B(\psi)&=\sum_j\int
                 [L_j(\psi;\sigma)-L_j(\psi^\top;\sigma)]\,d\lambda_j,\\
   L_j(\psi;\sigma)&=\sum_{a,b=\pm1}ab
             \int\psi(\sigma^{j,a},\tau)T(\sigma^{j,b},d\tau).
 \end{split}                                                       \tag{9}
$$
左边按 (2)、(8) 绝对收敛。右边每行用第一侧的单差和两个概率核之差，故也有可和上盖。柱逼近可将 (9) 传至 $\Psi$。

## 只剩一个站

固定所有输入记录。若 $j\in U$，$T(\sigma^{j,b},d\tau)$ 中的 $\tau_U$ 条件密度除以 $\Psi(\sigma^{j,a},\tau)$ 所用的 $F_U$ 后，关于 $\tau_U$ 的唯一依赖为 $e^{\beta(b-a)\tau_j}$。若 $j\notin U$，连这一因子也没有。由 (4) 的交换对称性，$\Psi^\top$ 的分母相同。因而
$$
        L_j(\Psi^\top;\sigma)=0\quad(\text{所有 }j),\qquad
        L_j(\Psi;\sigma)=0\quad(j\ne i).
$$
第一项用 (7) 首行，它使 $\alpha(\tau_U)$ 对任一单站函数正交。第二项用 $\tau_i$ 的均匀平均为零。

在 $j=i$ 置 $G_a=G_x((a,\eta))$，令
$$
       J_a=\int
        \frac{T(\sigma^{i,a},d\tau)}
        {F_U((a,\eta),\tau_U\mid x,\tau_{U^c})}.
$$
$J_a$ 有固定正上下界，且被积测度在 $\tau_U$ 上的条件分布均匀。由 (5)，在 (9) 中 $b=a$ 项为零，$b=-a$ 项给
$$
      L_i(\Psi;\sigma)=\sinh(2\beta)
                 \sum_{a=\pm1} a\,\alpha(a,\eta)\,J_a\,G_a/G_{-a}.
$$
用 (4)、(5) 计算两份 $J$ 的比。$F_U$ 分子比中含水平能量 $2\beta S(\eta)$，竖键的因子同 $T$ 的比正好消去，因此
$$
       J_+/J_- =e^{-2\beta S(\eta)} G_-^2/G_+^2 .
$$
于是 $J_a G_a/G_{-a}=\sqrt{J_+J_-}\,e^{-a\beta S(\eta)}$，利用 (7) 次行得
$$
 \boxed{\qquad
      L_i(\Psi;\sigma)=
        2 v\sinh(2\beta)\cosh(\beta S(\eta))\sqrt{J_+J_-}
               \ \ge c_0>0 .
       \qquad}                                                     \tag{10}
$$
下界对每张输入图样成立。这也是采用五站余项而保留四邻全部记录的原因。

由 (9)–(10)，$\mathcal B(\Psi)\ge c_0$。另一方面由 (8) 首个上盖及协变性，
$$
     |\mathcal B(\Psi)|\le C
       \sum_j(1+|j-i|)^{-2p}\,\sum_k\|D_{0k}\|_{\rm TV}.
$$
二维面上 $2p>2$，故得 (3)。由 (2) 的一致可和尾可取只看 $|j|\le L$ 的版本。证毕。

## 限制

横截面每站四邻很重要。若只有两个邻站，$\tanh(\beta S)$ 在三种允许的 $S$ 上确为线性，上面的 $v$ 为零。这里没有对二维模型作可逆与否的结论。对三维也没有排除改取更大的标记、分块以后近似可逆，或在实际磁场切线上的可逆极限。特别地，[闭型稿](form.md)里的标记热半群使用连续面的梯度，和 (1) 的逐站差分开。
