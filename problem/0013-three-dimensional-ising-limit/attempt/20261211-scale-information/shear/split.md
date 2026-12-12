# 以平移小盒分离中间频带

ising-04，Lacia。用 [预算 (1)–(6)](budget.md)、[局部替换 (1)–(6)](local.md) 和所列候选前提。始终先给定第二层。记 $P=\mu_{X,w}$，$w=\lambda P_nY_D$ 支在 $B$，$S=S_X$，第一层的 $m,\chi,m^\circ$ 如预算稿。

## 筛选

取固定实偶函数 $0\le\varphi\le1$，光滑紧支于 $\{k: |k_\perp|>0\}$。令 $h$ 为其 Fourier 逆变换，$k=D^{-\mathsf T}q$。写
$$
     \widehat w_1(q)=\varphi(k)\widehat w(q),\qquad w_0=w-w_1 .
$$
$w_1(x)=\lambda W(Dx)$，$W$ 是[局部替换 (4)](local.md)的第二层滤波。它只在频率 $|q|\ge c_\varphi T$ 有值，空间上无需紧支。取 $0<\eta<1/10$，$b=1-4\eta$。选内缩固定比例的光滑非负小盒权
$$
    \omega\in C^\infty_c((-1/2,1/2)^3),\qquad
       \int\omega=1,\qquad \int\omega^2\le1+\eta .
$$
取固定 $\ell\ge2$，$r=\ell/T$。用 $A_z$ 表中心 $z$、边长 $r$ 的小立方，$\omega_z(x)=\omega((x-z)/r)$。

用[剖面稿的根盒和分割][profile]，$\chi=\sum_i\psi_i$，支撑各在边长一的 $U_i$ 内半盒的更内区域。对每个 $U_i$，选使 $\int_{U_i}|m-\sigma_i|^2$ 最小的 $\sigma_i=\pm1$，由[预算 (2)](budget.md)，这些积分之和至多 $CS$。令
$$
  u_{iz}=\sup_{A_z}\psi_i,\qquad
  v_{iz}(x)=\omega_z(x)\frac{\psi_i(x)}{u_{iz}}\, w_1(x)
           \quad (x\in A_z).
$$
省去 $u_{iz}=0$ 的项，所有用到的盒均包含在 $U_i$ 中。定义
$$
      \mathcal A=\int\sum_i u_{iz}\, b\,E_P
        \log E_{P_{A_z}^{\sigma_i}}
        \exp\left\{b^{-1}\left(X(v_{iz})-
                                  E_{P_{A_z}^{\sigma_i}}X(v_{iz})\right)\right\}
                            \frac{dz}{r^3}.
$$
内层条件是小盒外部。以下要用的上盖为
$$
 \boxed{\begin{aligned}
     \Lambda_X(w)
      &\le k_X|B_X^+|+C_\eta|\partial B_X^+|
        +o(\epsilon_T)|B_X^+|
        +\tfrac12\int L_T(q)|\widehat w(q)|^2dq_*+\mathcal A,\\
     L_T(q)
      &=G_{X,\eta}(q)(1-\varphi(k))^2
           +C_{\eta,\omega,\varphi}\epsilon_T\ell^{1-2\alpha}
                                                 \varphi(k)^2 .
 \end{aligned}}                                                     \tag{1}
$$
$G_{X,\eta}$ 在[预算 (3)](budget.md)中定义。对固定参数和充分大的 $T$，$0\le L_T\le1$，因第二项只在 $|q|\ge c_\varphi T$ 上出现。这里 $\ell^{1-2\alpha}$ 趋零所需的 $\alpha>1/2$ 来自实际二点的滑动下幂。

## 细盒的对数矩母函数

记 $G_{A_z}^\sigma(x)$ 为常源 $\sigma$ 条件下的磁化密度，它是边界记录的函数。取
$$
          m_r(x)=\sum_i\psi_i(x)\int
                      \omega_z(x) E_P G_{A_z}^{\sigma_i}(x)
                                             \frac{dz}{r^3}.
$$
积分只在有效盒上取。由 Gibbs 熵不等式，
$$
 \begin{aligned}
      \langle w_1,m^\circ-m_r\rangle
         &\le b\int\sum_i u_{iz}D_{\sigma_i}(A_z)
                         \frac{dz}{r^3}+\mathcal A\\
         &\le b(1+2\eta) S+\mathcal A .                             \tag{2}
 \end{aligned}
$$
首行将盒内读数在真实条件律下的期望，减去它在同一外部记录下常源条件律的期望。次行中 $\sum_i u_{iz}\le1+Cr$，由有界重数与各 $\psi_i$ 的共同一阶上盖。使用[局部替换 (1)–(3)](local.md)，令其中 $\eta$ 取本页的 $\eta/2$。全部带权误差合计至多 $C_\eta r^3g_X(r)^2 S$，$T$ 足够大时便有 (2)。此处每个小盒使用上确界 $u_{iz}$，使条件熵只付接近一份；不能把根盒的有限重数乘到该项主系数上。

## 粗平均的高频上盖

有
$$
      \boxed{\quad
       \|\mathbf1_{|q|\ge c_\varphi T}\widehat m_r\|_2^2
        \le C_{\omega,\varphi} T^{-2} r g_X(r)^2 S
                      +C_{\omega,\varphi}T^{-12}|B_X^+| .
        \quad}                                                    \tag{3}
$$
Fourier 范数用 $dq_*$。这里允许的常数可依赖内缩比例。以不同粗细的类似平均作望远镜和。取固定大 $a>1$，使粗盒内任意 $\omega$ 有效位置到边界的距离大于粗盒边长的 $3/a$。比较边长 $s$ 和 $s/a$，$s\le1/8$。在同一位置两权支撑相交时，小盒闭包在大盒内。对同一 $i$，两个条件平均在有效位置的差及任一一阶导数的差分别至多为
$$
              C_\omega s^{-j}g_X(s)
                       \sqrt{D_{\sigma_i}(\mathcal A_s(z))},
                   \qquad j=0,1,                                  \tag{4}
$$
$z$ 为较大盒中心。这用[剖面 (5)][profile]和[实际尺度换算][shell]的同一条件平均比较。小盒平均只读它的面，给定大盒外按同一常源作条件期望便是大盒平均。先用[内区估计][interior]于有效位置处内接的固定比例盒，再由迭代条件期望取得边界读数及其导数的本质上确界。由 Pinsker 比较两份大盒条件律，再按真实外部平均得 (4)。

对每个平均的差，另乘另一张权的积分一，写成双中心积分。对位置微分也可如此作，落在任一 $\omega$ 上的导数至多多付 $C_\omega/s$，仍保留平均之差。用有界重数、Jensen、每中心的有效位置体积 $O(s^3)$ 和[局部替换 (1)–(3)](local.md)，得
$$
     \|\nabla(m_{s/a}-m_s)\|_2
                      \le C_\omega s^{1/2}g_X(s)\sqrt S .           \tag{5}
$$
在此不需要主系数一。令最细尺度为 $r$，逐次放大 $a$ 倍直到落入 $[1/(8a),1/8]$。由滑动下幂，$\sum_{s\ge r}s^{1/2}g_X(s)\le C_\omega r^{1/2}g_X(r)$，求和只对这列尺度。最粗项有直到六阶的共同局部导数上盖和体积上盖，见[内区估计][interior]。对它用六阶、对 (5) 用一阶导数付高频，得 (3)。

由 (3)、Cauchy 和 Young，
$$
     \langle w_1,m_r\rangle
        \le \eta S+C_{\eta,\omega,\varphi}
                   T^{-2}r g_X(r)^2\|w_1\|_2^2
                     +T^{-4}\|w_1\|_2^2+C_{\omega,\varphi}T^{-8}|B_X^+|.
$$
而 $T^{-2} r g_X(r)^2\le C\epsilon_T \ell^{1-2\alpha}$，$T^{-4}$ 在 $\ell$ 固定后也可并入。最后对 $\langle w_0,m^\circ\rangle$ 用[预算 (3)](budget.md)配方，花掉 $\frac12\|m\|_2^2+\eta S$ 和面积误差。虽然 $w_0,w_1$ 各有空间尾，两项之和与 $m^\circ$ 配对时仍精确给原始读数。因为 $2\eta+b(1+2\eta)\le1$，由 (2) 即得 (1)。

## 保留的二次项

令方差只在**第一层零场先验**下计算，$Y$ 固定。则
$$
 \boxed{\quad
    E_{\mathbb Q_Y}\mathcal A
       \le \frac1{2b} \int \sum_i u_{iz}
               E_{\mathbb Q_Y}\operatorname{Var}_{\mu_X}X(v_{iz})
                                                \frac{dz}{r^3}
             +o(\epsilon_T)|B| .
         \quad}                                                    \tag{6}
$$
此页的 $o(\epsilon_T)|B|$ 均指除以 $|B|$ 后按预算稿的极限次序取上盖，$\ell,\varphi,\omega,\eta$ 固定。

先将 $W$ 逐值截断在 $[-K,K]$。用 [局部替换 (5)–(6)](local.md)，对数矩母函数至二阶的余项在每体积合计至多
$C_K r^{-3}(r^3g_X(r))^3=o_\ell(\epsilon_T)$，因为 $r^3g_X(r)^2=O_\ell(\epsilon_T)$ 且 $r^3g_X(r)\to0$。替换常源方差的误差亦为 $o(\epsilon_T)$，用同一 $O_\ell(\epsilon_T)$ 乘该稿的平均小量。最后撤截断。若凸函数 $A(v)$ 满足 $0\le A(v)\le C\|v\|^2$，则
$$
       |A(v)-A(v')|\le C'(\|v\|+\|v'\|)\|v-v'\|.
$$
这是在两点处沿差方向多走最大范数的一步作割线比较。对条件对数矩母函数用[局部替换 (6)](local.md)的次行，对零场方差用行和界，各自的平方上盖为 $C_{\omega,\eta}r^3g_X(r)^2\|v\|_2^2$，其中窗只支在内缩部分。按 $i,z$ 求和后 Cauchy，用[第二层的渐近一致可积性](local.md#第二层固定窗口)及 $\sum u_{iz}\le1+Cr$，先取大 $T$ 后送 $K$ 即得 (6)。

[profile]: ../band/penalty.md
[shell]: ../band/shell.md
[interior]: ../band/interior.md
