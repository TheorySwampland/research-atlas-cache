# 原格竖键中点的精确梯度型

本页在有限的最近邻 Ising 格上直接计算，不取连续磁场极限，也没有改变原格边耦合。中点高斯表示也见 t15j [跨奇数层](../../20261211-ising-c4-05/evolution/time.md#让未知的条件中心相消)。此处在该表示中对所有键的坐标求导。按场强而非总场作等比例位移，得到有正号的二阶式。下面说明这个位移与真实整格平移间仍有差别。

## 对称切口

有限水平底片 $I$，$n=|I|$。取关于一层竖键中点镜面对称的长方体，零场，自由边界。记两端自旋表为 $\sigma,\tau\in\{-1,1\}^I$，上、下半的未归一化边缘分别是同一份 $\rho(\tau),\rho(\sigma)>0$，即外层积分后留下的半盒权，包含该侧的水平键。耦合 $\beta=\beta_c$，下式对所有正 $\beta$ 都成立。写 $c=\sqrt{\beta}$，$y\in\mathbb R^I$，$\gamma$ 是标准高斯概率，
$$
 e^{\beta\sigma\cdot\tau}=e^{-\beta n}
                  \int e^{c(\sigma+\tau)\cdot y}\,d\gamma(y),\qquad
 Z(y)=\sum_\tau \rho(\tau)e^{c\tau\cdot y},
 \qquad \nu(dy)=\frac{Z(y)^2\,d\gamma(y)}{\int Z^2\,d\gamma}.
$$
给定 $y$ 后两半独立同律，写 $E_y$ 为一侧条件期望。对任意上侧实读数 $F$，记
$$
 u_F(y)=E_y F,\qquad g_i^F(y)=\partial_i u_F(y)
                =c\,\operatorname{Cov}_y(\tau_i,F),\qquad
 C_{ij}(y)=\partial_{ij}\log Z(y)
                =\beta\,\operatorname{Cov}_y(\tau_i,\tau_j).
$$
各 $C_{ij}$ 非负，即使 $y$ 有两种符号，仍是给定实场的铁磁模型。若 $H$ 为上侧正磁平均且盒连通，则 $h_i=g_i^H>0$。对实 $F$ 置 $b_i=g_i^F/h_i$。一切 $b_i$ 有界，界可依赖盒。确实在给定界面其余自旋后取预测在 $\tau_i$ 两值间的差。选 $H$ 使每个站均有至磁窗的不再经过界面站的路径，例如取离界面至少一层的正磁窗。则上述差对每个界面配置严格正。故存在 $K_F$ 使 $K_F E[H\mid \tau]\pm E[F\mid\tau]$ 关于完整 $\tau$ 递增，应用 FKG 即得该界。下文的正窗均取这种位置。也可把单站场的仿射分式代入，$b_i$ 不依赖 $y_i$，对其余场用 $\tanh(c y_j)$ 作坐标，分母在有限闭立方有正下界，故任意固定阶偏导也有界。

记
$$
 A_0=-\Delta+(y-2\nabla\log Z)\cdot\nabla,\qquad
 \mathcal K_0=A_0\,{\bf1}+\operatorname{Id}-2C .
$$
首式在 $L^2(\nu)$，第二式中 $A_0$ 逐分量作用。由于 $\tau_i^2=1$，有 $\partial_i^2 u_F=-2(\partial_i\log Z)\partial_i u_F$，因而
$$
       A_0 u_F=y\cdot\nabla u_F,\qquad
       \mathcal K_0 g^F=\nabla A_0 u_F
                              =g^F+(y\cdot\nabla)g^F .             \tag{1}
$$
这里 $A_0$ 是中点扩散的生成元，和真层物理平移生成元分开使用。

**精确恒等式。** 以上场的中点有
$$
\boxed{\begin{aligned}
 &\int (A_0 u_F)^2\,d\nu
       -\sum_i\int b_i^2 h_i\,\partial_i A_0 u_H\,d\nu\\
 &\hspace{7mm}=\sum_i\int h_i^2\,|\nabla b_i|^2\,d\nu
       +\sum_{i,j}\int C_{ij}h_i h_j(b_i-b_j)^2\,d\nu .
\end{aligned}}                                                      \tag{2}
$$
确实第一项为 $\int g^F\cdot\mathcal K_0g^F\,d\nu$，第二项用相同的 (1)。普通积分分部给 $A_0$ 部分的平方差，矩阵部分交换 $i,j$ 后给第二份平方。对角 $C_{ii}$ 已消去。由于密度是有限个平移高斯之和，这里分部无需控制盒外随机场。

## 移动到竖键内的任何一点

改变切口参数 $\ell\in\mathbb R$，把中点的两侧场强改为 $c e^{\ell}$ 与 $c e^{-\ell}$。给定两端表后 $y$ 的分布正是均值 $c(e^{-\ell}\sigma+e^{\ell}\tau)$、单位协方差的高斯。积分去掉 $y$，新增因子 $\exp[\beta n\cosh(2\ell)]$ 与自旋无关，故所有自旋联合概率不变。记
$$
  d\nu_\ell(y)=
    \frac{Z(e^\ell y)Z(e^{-\ell}y)\,d\gamma(y)}
                    {\int Z(e^\ell z)Z(e^{-\ell}z)\,d\gamma(z)}.
$$
固定上侧远端 $H,F$，下侧远端为 $W$ 的反射，$H,W$ 为正窗。定义
$$
 \begin{gathered}
  h_i(\ell,y)= e^\ell g_i^H(e^\ell y),\quad
  v_i(\ell,y)= e^\ell g_i^F(e^\ell y),\quad
  w_i(\ell,y)= e^{-\ell}g_i^W(e^{-\ell} y),\\
  b_i(\ell,y)=v_i(\ell,y)/h_i(\ell,y),\quad
  J_\Phi(\ell)=\int\sum_i h_i(\ell,y)w_i(\ell,y)
                       \Phi(b_i(\ell,y))\,d\nu_\ell(y).
 \end{gathered}
$$
在 $\ell=0$ 省略参数。对包含比值值域的邻域上 $C^2$ 的任意实 $\Phi$，
$$
\boxed{\begin{aligned}
 J_\Phi'(0)
  ={}&\sum_i\int h_iw_i\,\Phi''(b_i)|\nabla b_i|^2\,d\nu\\
    &+2\sum_{i,j}\int C_{ij}w_i h_j
            [\Phi(b_j)-\Phi(b_i)-\Phi'(b_i)(b_j-b_i)]\,d\nu.
\end{aligned}}                                                      \tag{3}
$$
确实 $\nu_\ell$ 关于 $\ell$ 为偶函数，$h',v',w'$ 在零处分别为 $\mathcal K_0 h,\mathcal K_0 v,-\mathcal K_0 w$。对 $\sum_i w_i h_i\Phi(v_i/h_i)$ 分别微分，矩阵部分按 $C_{ij}=C_{ji}$ 换位。$A_0$ 部分分部后，含 $\nabla w_i$ 和 $\nabla h_i$ 的交叉项消去。取 $W=H,\Phi(a)=a^2/2$ 就回到 (2)。若 $\Phi$ 严格一致凸，右边为零等价于 $u_F$ 与 $u_H$ 仿射相关。先由普通梯度为零知各比值不依 $y$，再用 $C_{ij}>0$ 连接不同站，最后积分 $g^F=b g^H$ 即可。

## 中点之外的项

置
$$
  C_+(\ell,y)=e^{2\ell} C(e^\ell y),\quad
  C_-(\ell,y)=e^{-2\ell} C(e^{-\ell} y),\quad
  d(\ell,y)=\nabla_y\log Z(e^\ell y)-\nabla_y\log Z(e^{-\ell}y).
$$
$C_\pm$ 中的 $C$ 仍是中点函数，$\nabla_y$ 对复合函数整体微分。对任意 $\ell$，
$$
 \begin{split}
 J_\Phi'(\ell)={}&
    \sum_i\int h_i w_i\Phi''(b_i)|\nabla b_i|^2\,d\nu_\ell\\
  &+2\sum_{i,j}\int (C_+)_{ij}w_i h_j
                          B_\Phi(b_j,b_i)\,d\nu_\ell\\
  &+2\int \sum_{i,j} w_i(C_- - C_+)_{ij}h_j\Phi(b_j)\,d\nu_\ell ,
 \end{split}                                                       \tag{4}
$$
其中 $B_\Phi(a,b)=\Phi(a)-\Phi(b)-\Phi'(b)(a-b)$。核对 (4)。令 $A_\ell$ 为对 $\nu_\ell$ 的非负梯度平方生成元。上端的微分为 $(A_\ell-d\cdot\nabla+\operatorname{Id}-2 C_+)$，下端为 $-(A_\ell+d\cdot\nabla+\operatorname{Id}-2 C_-)$。密度导数恰为 $-\operatorname{div}(\nu_\ell d)$。事实上
$$
 \Delta_y Z(e^{\pm\ell}y)=\beta n e^{\pm2\ell} Z(e^{\pm\ell}y),
$$
代入散度后常数项正是归一化常数的对数导数。两份一阶漂移同密度导数抵消，剩下两份矩阵相减的末行。该项没有统一正号。取 $F=H,W=H,\Phi=1$，$J_1(\ell)$ 是正的偶函数，且 $\ell\to+\infty$ 趋零。后者因给定 $\tau,\sigma$ 后对每个 $i$，$e^\ell y_i$ 的绝对值以高斯尾趋于无穷，$\operatorname{Cov}_{e^\ell y}(\tau_i,H)$ 随该绝对值变大趋零，其余项有界。故末行在某处为负，在另一处为正。

这定位了一个失效步骤。只在每条竖键的中点使用 (3)，不能视作沿真实时间的一段积分。即使把中点平方通量按格距作了绝对标定，求导后剩余的更小量仍须单独估计。
