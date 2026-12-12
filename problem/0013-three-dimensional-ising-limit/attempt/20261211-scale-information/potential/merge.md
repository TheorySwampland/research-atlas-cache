# 先合并实场强度一的相位

ising-max-04（t180），Lacia。接 09（t181，2026-12-12 08:50 PST 直联）的分色实标恒等式。下列候选对任意有限零场铁磁二体 Ising 图成立。第一步用 01 [二元表示 (5)](../../20261211-c4-01-dilation-order/rank/block.md)、[位移 (1)–(2)](../../20261211-c4-01-dilation-order/rank/schur.md)（c5b2b5a4），第二步用 09 [实方向 (1)](../../20261211-ising-c4-09/arbor/screen.md)（d09b7da1）及 01 [删图相位 (5)–(6)](../../20261211-c4-01-dilation-order/covariance/ghost.md)（7ccaed95）。不设首根的统一余量。

## 强度一

设 $v\ge0$ 严格在虚角首根前，$Z(z)=E e^{\sigma(z)}$，$M(v)=Z(i v)$，写
$$
  L_b(t)=\log\frac{Z(t b+i v)}{Z(t b) M(v)},\qquad
  \phi_b(t)=\Im L_b(t),\qquad q_b=-D_b\log M(v).
$$
相位从零提升。给定任意有限列 $b_j\ge0$，$b=\sum_j b_j$，允许重叠。置 $V=E[\sigma(b)^2]$。有绝对常数使
$$
 \boxed{\qquad
      \phi_b(1)\le C\left(V+\sum_j\phi_{b_j}(1)\right).
 \qquad}                                                          \tag{1}
$$
右端不含 $q_b$。单片相位允许超过 $\pi/2$。将 $b$ 同比例放大也须相应改变 $V$。

记 $e_l(f),c_l(f)$ 分别是 $M(s f)$、$M(v+s f)$ 的正倒根，非增重排并补零。合窗在**已有虚角**下满足
$$
    \sum_{l\le k} c_l(b)\ge
                   \sum_j\sum_{l\le k_j}c_l(b_j),\qquad k=\sum_j k_j.
                                                                   \tag{2}
$$
确实对两窗按 01 二元表示，将近似中的预期改成插入 $e^{i\sigma(v)}/M(v)$ 的复权。整体翻号给实系数，Lee–Yang 仍适用，因为逐站活动量只多一个模一因子。原点取值一。取两个主块各自头 $k_j$ 个正特征方向的并对整矩阵用 Ky Fan，得多项式版 (2)。每个固定排名随后以复紧收敛传给实际倒根，有限多窗逐次合并。不需要同一份多窗矩阵。

令 $V_j=E[\sigma(b_j)^2]$，有 $\sum V_j\le V$。取
$$
             k_j=\left\lceil 4\phi_{b_j}(1)+2V_j\right\rceil
$$
时，01 位移 (2) 以 $u=1$ 可用，因为 $\sum_l e_l(b_j)^2\le V_j/2$。要去掉逐片上取整的费用，当 $4\phi_{b_j}(1)+2V_j<1$ 时改用 $k_j=0$。确实此时 $n_e(1/2)=0$，且由位移 (2) 首式 $c_1\le1$，负侧也在 $[-1,0]$，位移 (1) 直接给 $q_{b_j}\le2\phi_{b_j}(1)$。因此
$$
       k+\sum_j\left(q_{b_j}-\sum_{l\le k_j}c_l(b_j)\right)
                \le C\left(V+\sum_j\phi_{b_j}(1)\right).
$$
这里 $\sum_l(e_l-1)_+\le V_j/2$。在合窗的非负位移测度中，头 $k$ 枚的区间 $[e_l,c_l]$ 分别提供总量 $c_l-e_l$、相位至多 $\pi/2$，其它位移贡献的相位至多自身总量。区间可重叠，按重数扣除。故
$$
        \phi_b(1)\le k\pi/2+q_b-\sum_{l\le k} c_l(b)
                                  +\sqrt{kV/2}.
$$
用 (2) 和 $q$ 的线性得 (1)。

## 强度增加

在此复述 09 的分色理由以标明所用量词。任给 $a,f\ge0$，将实场 $a+t f$ 代入[两份展开 (2)](change.md)，展开 $e^{2a\cdot T}e^{2tf\cdot T}$，用 $T$ 层整数边揭出所有携带至少一枚 $a$ 标的分量，合记站集 $K$。包括这些分量内的全部 $tf$ 标。没有 $a$ 标的分量不揭，孤立 $a$ 标也要揭。$S$ 在 $K$ 上为零，故内部非负权与 $v$ 无关，余图 $D=G-K$ 只带实场 $tf$。因而
$$
    |Z_G(a+t f+i v)|^2
               =\sum_K w_{a,tf}(K)|Z_D(t f+i v)|^2,\qquad w_{a,tf}\ge0 .
$$
权含零场归一比。对 $v$ 沿 $f$ 取负对数导数的一半，得 $\Im m_f^G(a+t f+i v)$ 是 $\Im m_f^D(t f+i v)$ 的概率平均，$m_f=\partial_f\log Z$ 用实场导数。$t$ 求导会带到内部权，不能这样代替虚角导数。于是用实方向 (1) 和删图序，
$$
  t\,\Im m_f^G(a+t f+i v)
       \le\sup_D\phi^D_f(t)\le\phi_f(t).
$$
依次取 $f=b_j,a=t(b-b_j)$ 后相加，有
$$
  \boxed{\qquad 0\le t\phi'_b(t)\le\sum_j\phi_{b_j}(t).\qquad}     \tag{3}
$$
对任一固定支撑给实场至无穷时的相位指给该支撑全正钉。若 $D_0\ge1+V+\sum_j\phi_{b_j}(\infty)$，则对 $1\le t\le u$，
$$
 \begin{aligned}
          \phi_b(t)&\le C D_0(1+\log t),\\
  0\le\Re L_b(u)-\Re L_b(t)&\le
      C D_0\log(u/t)(1+\log u).
 \end{aligned}                                                     \tag{4}
$$
末行用实方向 (1) 及 09 [实部最小 (2)](../../20261211-ising-c4-09/coefficient/minimum.md)（f7149bd0）。固定有限支撑、实场和角表，先自由耗尽可传 (1)–(4) 至题定原格，硬钉用有限图样条件值和共同非零下盖。相位在 $0\le v'\le v$ 上有同样上盖，因对角表逐站非减。单独将 (4) 送 $t\to\infty$ 不给合并后的硬钉上盖。
