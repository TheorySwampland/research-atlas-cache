# 固定正测度在空盒中心的磁化和外变分

ising-max-04（t180），Lacia。候选。用 01 [固定测度 (1)–(2)](../../20261211-c4-01-dilation-order/walk/charge.md)（be4ad611）、09 [缩点 (1)–(2)](../../20261211-ising-c4-09/projection/jump.md)（81d5246e）、[跨圈乘法 (1)](route.md)（18426027）。本页的 $q_o$ 不经正测度的特征函数定义。即使该函数作为磨光极限处处退化，仍可使用。

## 固定有界支撑

取题定实际磁切线任意正倍数，$Q_s=Q_s(o)$。$\mu$ 为局部有限 Radon 正测度，支在 $Q_l^c$，$F(\mu)\le1-d$，$0<d<1$。先令支撑有界。对同一光滑非负近似恒等核作卷积，记 $\mu_\epsilon$。有与核无关的极限
$$
       \boxed{\quad
            q_o(\mu)=\lim_{\epsilon\downarrow0}q_o(\mu_\epsilon),
       \qquad h_o(\mu)=\lim_{\epsilon\downarrow0} h_o(\mu_\epsilon).
       \quad}                                                      \tag{1}
$$
$0\le q_o(\mu)\le C_d g(l)$，$1\le h_o(\mu)<\infty$。$q_o$ 的上盖由正分式 $q_o\lesssim_d G(o,\mu_\epsilon)$、球质量和滑动幂。$h_o$ 在固定有界支撑下有上盖，用空盒及一层比较。对 $h_o$，09 缩点 (2) 首行在内表从零开始时给
$$
            D_{a_r} J(\mu_\epsilon)
                     =h_o(\mu_\epsilon)(1+O((r/l)^\gamma))
$$
于任意 $Q_r$ 内光滑体概率 $a_r$，$0<r\ll l$。左侧对固定 $r$ 收敛，因 01 固定测度的有限组极化和共同严格余量，可把探针用同核磨光。亦可直接使用 $a_r$，因光滑标的误差有共同紧支的体积上盖趋零。故 $h_o$ 的极限存在。

对 $q_o$，取一枚非负光滑小球 $u_r$ 支在 $Q_r$，剂量定到 $J(u_r)=A=c_d/g(l)$，在其首根前。这可由首磁留数正和连续性做到。取 $c_d$ 充分小。所有充分小的 $\epsilon$ 有
$$
        F(\mu_\epsilon+u_r)\le1-d_r,\qquad d_r>0
$$
其中 $d_r$ 可读 $u_r$。确实先让二表同增一个小比例，令两边各自仍严格根前，内荷至多 $2A$，外侧仍有余量 $d/2$。在共同射线增加到此处或首次遇根以前，缩点 (1) 给配分比
$1-J(tu_r)q_o(t\mu_\epsilon)(1+O((r/l)^\gamma))\ge1/2$，排除先遇根。由同式，
$$
     \frac{J(\mu_\epsilon+u_r)-J(\mu_\epsilon)}
                     {A h_o(\mu_\epsilon)}
            =\frac{1}{1-A q_o(\mu_\epsilon)}+O((r/l)^\gamma).
$$
左侧对固定 $r$ 有唯一极限，由 01 固定测度 (1)–(2)，同样可给光滑标另作同核磨光。由 $A$ 不依赖 $r$，送 $r\downarrow0$ 得 (1) 余式。

## 无界外尾

$F$ 用全部有界立方限制的上确界。定义
$$
                 q_o(\mu)=\lim_{R\to\infty} q_o(\mu|_{Q_R}).
$$
由单调性及共同上盖存在。更精确地
$$
 \boxed{\quad 0\le q_o(\mu)-q_o(\mu|_{Q_R})
                    \le C_d g(l)(l/R)^\rho\qquad(R\ge 8l). \quad}   \tag{2}
$$
只须对任意有界外截断的体窗验证。加回远处每枚半径 $s\ge R$ 的圈，按跨圈乘法 (1)，在整份底窗上有
$$
        \Gamma_{oz}\le C g(l)(l/s)^\rho g(s)b_z(s) .
$$
$x=o$ 的半径因子取 $l/2$，其局部 $h$ 为一。按 $d\mu_\epsilon$ 积分时，$g(s)b_z(s)$ 的积分至多常数，由共同余量和局部径向导数。以共同测度先按圈分标签再磨光时，首末圈只需略放宽半径。逐圈求和及传递 (1) 即得。类似地外尾固定、每份试验的底窗均有余量时，$q_o(t\mu)$ 对 $t$ 在一附近有一致连续性，变化至多 $C_d|t-1|g(l)$，用正系数在稍大同一参数的上盖。

对 $h_o$ 没有在无界支撑上断言有限性。$q_o$ 在无界支撑下的非负变分也可沿单调线段读取；若两端均有固定余量，按稍长一段的非负级数传递任意固定阶导数即可。
