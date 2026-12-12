# 二次积分与撤去频带

ising-04，Lacia。完成 [首项稿 (1)](limit.md) 的上盖。直接输入是 [预算 (1)–(6)](budget.md)、[第二层窗口 (4)](local.md)、[频带分离 (1)、(6)](split.md)。先固定两枚切线和 $d_0$，沿 $d\to d_*$、$X(\cdot/T)/g_X(1/T)$ 的二点趋于 $K_Z$ 的任意子列工作。常数采用这些稿件的约定。

## 剩余行列式的费用

固定 $0<\eta<1/10$ 和[小盒权](split.md#筛选) $\omega$。任给 $A>2$，取 $0\le\varphi\le1$ 光滑实偶，在[预算 (6)](budget.md)的 $E_A$ 等于一，支在 $E_{2A}$。固定 $\ell\ge2$。由[频带分离 (1)](split.md)，先用第二层边际作平均再减其相对熵，同[预算 (4)](budget.md)完全相同的高斯积分给出
$$
 \begin{aligned}
    \Pi_D(\lambda)-M\le
       &\ \tfrac12\int-\log(1-\lambda^2 L_T(q)
                              G_{Y,1}(D^{-\mathsf T}q))\,dq_*\\
       &\ +\limsup_B\limsup_n |B|^{-1}E_{\mathbb Q_Y}\mathcal A
                     +o(\epsilon_T).
 \end{aligned}                                                      \tag{1}
$$
这是对固定 $T$ 先在有限投影水平把 $\mathcal A$ 留在真实边际的期望下，再对其余项用 Gibbs 上确界。没有把 $\mathcal A$ 放入高斯矩母函数。

在筛选支撑以外或只看 $G_{X,\eta}(1-\varphi)^2$ 的部分，对数积分至多付 [预算 (6)](budget.md) 中 $k\notin E_A$ 的尾。$L_T$ 的另一项只在 $E_{2A}$ 内，$|q|\ge T/(2A)$，此域上所有参与对数的乘积都一致趋零。对数的差按一次差支付，故
$$
 \limsup_{T\to\infty}\frac1{\epsilon_T}
       \int-\log(1-\lambda^2 L_T(q)G_{Y,1}(k))\,dq_*
    \le \delta_\eta(A)+C_{\eta,\omega,\varphi}\ell^{1-2\alpha},
           \qquad \lim_{A\to\infty}\delta_\eta(A)=0 .               \tag{2}
$$
使用 $k=D^{-\mathsf T}q$ 时体积不变。这一步允许对高频带的常数很大，$A$ 先固定。

## 条件二次项

记
$$
     D_r(h)=\Omega_\omega(h/r),\qquad
     \Omega_\omega(z)=\int\omega(x)\omega(x+z)\,dx .
$$
则 $0\le D_r\le1+\eta$，支在 $|h|_\infty\le r$。以 $f$ 表筛选 $\varphi$ 的 Fourier 逆变换，$C_f$ 为[局部稿](local.md)中的滤波协方差。由 [频带分离 (6)](split.md)，
$$
 \begin{aligned}
   \limsup_B\limsup_n \frac{E_{\mathbb Q_Y}\mathcal A}{|B|}
      &\le \frac{\lambda^2}{2(1-4\eta)}
                \int K_X(h) D_r(h) C_f(Dh)\,dh+o(\epsilon_T).
 \end{aligned}                                                      \tag{3}
$$

为核对 (3) 中的系数，把方差写成两点积分。在 $x,y\in A_z$ 的两点权里，关于根盒 $i$ 的部分是
$$
                   \sum_i\frac{\psi_i(x)\psi_i(y)}{u_{iz}} .
$$
在大盒内部，这和一的绝对差至多 $C r$，因为每一项和 $\psi_i(x)$ 的差至多 $u_{iz}-\psi_i(y)\le C r$，重数有界。边缘部分一致有界，固定形状先送大盒可略去。此处需要第二层窗口在体积平均下的二次控制。具体地，条件于第一层时，两点乘积的绝对期望以两点各自的二次矩之和上盖。由 [局部替换 (4) 的证明](local.md#第二层固定窗口)，滤波均值可拆成有界量和体积均方 $O_f(\epsilon_T)$ 的误差，中心化部分有共同次高斯尾。故边缘费用除体积后至多再付 $O_f(\epsilon_T)$ 乘 $\int_{|h|_\infty\le r}K_X(h)dh=O_\ell(\epsilon_T)$，足够。$O(r)$ 的根盒误差同理。

再把中心 $z$ 积掉，得到 $D_r(x-y)$。固定 $\ell$ 下 $D(x-y)$ 取值在共同紧集，由[局部替换 (4)](local.md)可把第二层的两点期望换成 $C_f(D(x-y))$，仍只乘 $O_\ell(\epsilon_T)$。$w_1$ 的两次因子给 $\lambda^2$。这就得到 (3)，对有号滤波没有把 $C_f$ 当成逐点非负。

## 极限

由 $h=y/T$ 和 $r=\ell/T$，先固定 $\ell$ 取上列极限，再送 $\ell\to\infty$，
$$
 \begin{aligned}
  &\lim_{\ell\to\infty}\lim_{T\to\infty}
      \frac1{\epsilon_T}\int K_X(h)D_r(h)C_f(Dh)\,dh\\
  &\hspace{10mm}
       =\left(\int\omega^2\right)
             \int K_Z(y) C_f(d_*y_1,y_2,0)\,dy .
 \end{aligned}                                                      \tag{4}
$$
事实上 $C_f=f*\check f*C_Y$，$\check f(x)=f(-x)$。由[首项稿 (3)](limit.md)、$C_Y$ 可积及 Schwartz 卷积，$|C_f(v)|\le C_f'(1+|v|)^{-3}$，可再使用该稿的可积支配。因 $\Omega_\omega(0)=\int\omega^2$，即得 (4)。

筛选只会减小末端的整个积分，
$$
        0\le\int K_Z(y) C_f(d_*y_1,y_2,0)\,dy
                   \le\int K_Z(y) C_Y(d_*y_1,y_2,0)\,dy .          \tag{5}
$$
可以先在每个有限 $T$ 上比较 $\int K_X(h)C_f(Dh)\,dh$ 与未筛选的版本。$C_f$、$C_Y-C_f$ 两个卷积核均为正算子，因为所用乘子分别是 $|\varphi|^2$ 与 $1-|\varphi|^2$ 乘原正谱。对任一大立方压缩后，与 $K_X$ 压缩相乘的迹均非负，各核在固定盒上平方可积。除体积送大盒，由绝对可积性得到所需比较。再除以 $\epsilon_T$ 送 $T$ 得 (5)。这一证明不需在纵向常值核上单独定义迹。

合并 (1)–(5)，用[预算 (1)](budget.md)换回作用一。先送 $\ell$，再送 $A$，最后送 $\eta$。$\ell^{1-2\alpha}$ 消失，$(\int\omega^2)/(1-4\eta)$ 趋一。上盖因而恰为[首项稿 (2)](limit.md)的右边。该稿的紧性及[下盖 (1)](lower.md)完成所述极限。
