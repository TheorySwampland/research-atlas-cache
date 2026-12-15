# 反过来固定场强与磁化的比值

[端点配额](budget.md)固定 $h_i m_i$，其中 $m_i=\langle \sigma_i\rangle_h$。沿耦合求导需反解 $I+K$，逆阵一般不逐项非负。这里改成固定 $\rho_i=h_i/m_i$，同时用一个总量控制整体振幅。相应的逆阵变为 $(I-K)^{-1}$。本篇证明在正解上它逐项非负，以及怎样用一个过线强度反演一维磁化单位。下一篇给出[全场选择](feedback-limit.md)。

## 两个互为对偶的磁化单位

在零场有限自由图或其自由耗尽极限上取任意有限个站，$P(h)=\log E\exp(h\cdot\sigma)$，外场只在这些站非零。对任意 $c>0$ 定义
$$
 \begin{aligned}
   \Phi(\rho)&=\sup_{h\ge0}\left\{P(h)-\frac12\sum_i h_i^2/\rho_i\right\},\\
   \Theta_c(\rho)&=\inf\{b>0:\Phi(\rho/b)\le c\},\\
   \mathcal N_c(U)^2&=\sup_{t>0}\frac{2(\log E e^{tU}-c)}{t^2}.
 \end{aligned}                                                     \tag{1}
$$
取 $\rho_i\ge0$，约定 $0/0=0$，正数除以零为无穷。$U$ 为非负权的零场磁化。$c$ 固定一次即可，可取 $c=1$。$\Phi(\rho/b)$ 不增，$\rho\ne0$ 时在正值区严格递减，从无穷到零，故 $\Theta_c(\rho)$ 是水平 $c$ 的唯一解。事实上 $P(h)\le\sum_i h_i$ 使上确界在有限图或有限站表上达到，存在正值时用非零极大点即得严格性，连续性由有界区间上一致截断。趋零端也可用 $P(h)\le E(h\cdot\sigma)^2/2$。记 $V(w)=\sum w_i\sigma_i$。有精确对偶
$$
 \boxed{\quad
 \Theta_c(\rho)=\sup_{w\ge0,\ w\ne0}
          \frac{\mathcal N_c(V(w))^2}{\sum_i w_i^2/\rho_i},
 \qquad
 \mathcal N_c(V(w))^2=\inf_{\rho>0}\Theta_c(\rho)\sum_i w_i^2/\rho_i .
 \quad}                                                           \tag{2}
$$
第一式直接将 $\Phi(\rho/b)\le c$ 沿每条射线写开。第二式需要铁磁性，不能对任意分布照搬。

令 $\Gamma=\nabla^2 P$，$G=\Gamma(0)$。在正锥内部，$m=\nabla P$，$D_v$ 为向量 $v$ 的对角阵。由 GHS 与 FKG，
$$
       \Gamma h\le m,\qquad 0\preceq\Gamma\preceq D_{m/h}.           \tag{3}
$$
第二式由逐项非负及第一式加权配方得到。第一式每项其实严格。沿 $t h$，$m_i(t h)$ 从零出发、递增且凹。若在正时刻取到割线等于切线，则在一段上线性，解析性与有界性排除这种情形，因为 $h_i>0$ 使初斜率为正。由
$$
      \nabla_y^2 P(\sqrt y)
      =\tfrac14 D_{1/h}(\Gamma-D_{m/h})D_{1/h},\qquad h=\sqrt y ,
$$
知 $P(\sqrt y)$ 在逐站平方坐标严格凹，连续到边界。特别地
$$
       P(g)\le P(h)+\frac12\sum_i(m_i(h)/h_i)(g_i^2-h_i^2)
                 \qquad(g\ge0).                                    \tag{4}
$$

在 (2) 第二式先取 $w_i>0$。$P(tw)$ 至多线性且在正无穷线性增长。极值在有限 $t$ 取得，令 $h=tw$。则
$$
               P(h)-\tfrac12 h\cdot m(h)=c,\qquad
               \mathcal N_c(V(w))^2=\frac{h\cdot m(h)}{t^2}.           \tag{5}
$$
由 (3) 左式的左边沿正射线严格增加。取 $\rho_i=h_i/m_i(h)$，(4) 给 $\Phi(\rho)=c$ 且 $\Theta_c(\rho)=1$，证得取等。若有零坐标，只保留活动集，或以严格正权从上逼近。$\mathcal N_c$ 的连续性也由下面 (7) 得到。

## 不用斜率符号的保序

在 $\rho$ 的正支撑上，若各站之间有正的零场二点，$\Phi(\rho)>0$ 时极大点逐项严格正。否则在零坐标上补一小正场，原磁化严格正，线性收益大于二次代价。由严格凹性和 (4) 有唯一正解
$$
                   h=\rho\,m(h),                                  \tag{6}
$$
乘法按站进行。若只知有正解，则 (4) 与从零积分的严格性也给 $\Phi>0$。正解存在当且仅当 $\lambda_{\max}(D_{\sqrt\rho}G D_{\sqrt\rho})>1$。小于等于一时用零场配对上盖，大于一时用最大特征值的非负方向在零点展开即可。

从 $h^{(0)}=\rho$ 起迭代 $h^{(n+1)}=\rho\,m(h^{(n)})$。由 $m_i\le1$ 与正关联，各步逐站不增，任何解都在其下，故收敛到最大解。GKS 给出增加任意边耦合时每步的磁化都不减，增加任何一站 $\rho_i$ 也一样。取极限得到所有站点的最大解及其磁化同时保序。未达到正阈值时最大解为零。若图不连通，按连通分量分别使用这一结论。

在正解处，$D_\rho\Gamma h<h$，故谱半径小于一。对场强与磁化同时求导，得到
$$
       \delta h=(I-D_\rho\Gamma)^{-1}
                  [D_m\delta\rho+D_\rho\,\delta_{\rm graph}m].
$$
其中 $\delta_{\rm graph}m$ 是先固定 $h$ 后的改键导数。逆阵是逐项非负的 Neumann 级数。这给任意有限有环图的定号，不用[配额稿](budget.md)中未证的矩阵猜想。两种归一化的方向不同，此结论没有证明旧猜想。

由包络公式 $\partial_{\rho_i}\Phi=m_i^2/2$，故 $\Phi$ 还有递增差。事实上令 $I(x)=\sup_h(h\cdot x-P(h))$，用有限维 Legendre 对偶并交换两个上确界，得
$$
       \Phi(\rho)=\sup_{x\ge0}\{\tfrac12\sum_i \rho_i x_i^2-I(x)\},
       \qquad
       \Theta_c(\rho)=\sup_{x\ge0}
                \frac{\sum_i\rho_i x_i^2}{2(c+I(x))}.
$$
在第一式用 $h\ge0$ 时可限制到 $x\ge0$，因为 $x=m(h)$ 已达到对偶，下同。两泛函关于 $\rho$ 都凸且逐项不减，$\Theta_c$ 另为一次齐次。两者对铁磁增键也非减，直接由 $\Phi$ 的定义和 GKS 得出。

## 与方差的距离

对任意正磁窗，$V=EU^2$，
$$
  a_c V\le\mathcal N_c(U)^2\le V,\qquad
  a_c\lambda_{\max}(D_{\sqrt\rho} G D_{\sqrt\rho})
        \le\Theta_c(\rho)\le\lambda_{\max}(D_{\sqrt\rho} G D_{\sqrt\rho}),
 \qquad a_c=(e^{c+1}-1)^{-1}.                                     \tag{7}
$$
上盖为 Wick，下盖把 $t^2 V=2(e^{c+1}-1)$ 代入 $E e^{tU}\ge1+t^2 V/2$。对单位的三角不等式，可以将 $\mathcal N_c(U)$ 写成使 $\log E e^{tU}\le c+t^2 b^2/2$ 对所有正 $t$ 都成立的最小 $b\ge0$。Hölder 按 $b_U:b_V$ 分配即得 $\mathcal N_c(U+V)\le b_U+b_V$。对称性给取负不变。对带号窗的误差可用绝对系数窗的二范数上盖，来自配对估计。若 $G_0$ 是独立标准正态，则
$$
             \mathcal N_c(U+sG_0)^2=\mathcal N_c(U)^2+s^2 .
$$
故此处加高斯噪声不会像[绝对矩反演](absolute.md)那样给出新信息。取独立同律副本恰有
$$
   \mathcal N_c\big(k^{-1/2}\sum_{j=1}^k U_j\big)^2
                         = \mathcal N_{c/k}(U)^2 .                 \tag{8}
$$
单个固定 $c$ 因而能探到零场附近的整列水平。
