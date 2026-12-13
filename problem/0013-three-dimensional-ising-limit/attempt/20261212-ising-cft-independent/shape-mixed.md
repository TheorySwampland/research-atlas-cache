# 互离形变测量位移的全部分离累积量

取[总变差导数 (1)、(3)](shape-graph.md)。在直线上选 $m\ge2$ 个两两正距的紧区间 $I_i$，各自作该页的 $h_i f_i$ 变形，变差按该页限制。$H\subseteq [m]$ 时只改变其中这些区间，格配分比用 $Z_H/Z_\varnothing$ 记，相对于未动直线取局部填充权的期望。则沿同一磁列，对固定且充分小的各 $h_i$，有
$$
       L_X(h_1,\ldots,h_m)=
            \lim_R\sum_{H\subseteq[m]}(-1)^{m-|H|}
                                     \log(Z_H/Z_\varnothing).               \tag{1}
$$
极限仅依赖磁切线及各弧，且
$$
    \boxed{\quad
       \frac{L_X(h_1,\ldots,h_m)}{\prod_i h_i}
          = \int_{\prod I_i}
            \left\langle\prod_{i=1}^m
              [v_i(z_i)\cdot\mathbb D(z_i)]\right\rangle_{\mathcal L}^{\rm tr}
                            \prod_i dz_i
                       + O\left(\sum_i |h_i|^\eta\right).
            \quad}                                                          \tag{2}
$$
$v_i$ 为该页的横向剖面，tr 表联合累积量。各非零 $h_i$ 可以独立趋零。特别
$$
       \boxed{\quad
          \lim_{h,k\to0}\frac{1}{hk}\lim_R
                       \log\frac{Z_{12}Z_\varnothing}{Z_1Z_2}
           =\int_{I_1\times I_2} v_1(z)\cdot v_2(w)\,
                                  C_X(|z-w|)\,dz\,dw .
                   \quad}                                                   \tag{3}
$$
$C_X(r)\asymp r^{-4}$。同一切线有 D 时为 $C_X(1)r^{-4}$。这里两弧是同一条线上的局部替换，与[两个分离闭圈](line-limit.md)的配分比不同，未声称任意移动方向的相互作用为正。

## 取连续极限

在原直线背景记每个局部替换的归一权为 $W_i$，各自投影到互不相接的窄棱柱外为 $1+B_i$。投影只读各自的壁。由[总变差稿 (3)](shape-graph.md)，固定小 $h_i$ 时格距极限上确界满足 $\limsup_R\|B_i\|_\infty\le C |h_i|$。联合矩
$$
              P_H=E_0\prod_{i\in H}W_i= E_0\prod_{i\in H}(1+B_i)
$$
因空间 Markov 性相同，一致离零。用 $P_H$ 替换 (1) 中配分比，恰好不改变交替和，因为只除去单独的各份配分。以下证 $P_H$ 自身收敛。单元素时为一。

给 $H$ 中的一段套一层开球壳，中心在其中点，半径比其半长略大，隔开其棱柱和其它棱柱。可先缩小全部棱柱。记内侧的投影因子为 $U$，其余因子之积为 $V$。按[穿线报告 (2)–(3)](line-markov.md)，给定任意 $\rho>0$，可在开壳内选一份**有限维**光滑磁窗加独立高斯噪声的报告 $Q$，使
$$
           \limsup_R
           \big|E_0 UV-E_0[E_0(U\mid Q) E_0(V\mid Q)]\big|
                                                           \le \rho .        \tag{4}
$$
所引估计在取有限秩以前适用于任意一致有界的格读数。取有限秩也只需参考报告的密度和分别乘 $U,V$ 的密度在一次范数逼近。该稿的平方误差估计把两个读数的副本按上确界提出，适用于随格距变化的壁函数。若以 $p,u,v$ 记三密度，所求积分为 $\int uv/p$，$|u|,|v|\le C p$。此函数在该锥上对三变量共同 Lipschitz，包括 $p=0$ 处按零延拓，故以上逼近足够。

$Q$ 读数在每个棱柱外。因此乘 $U$ 或 $V$ 的报告密度，正是改变相应真弧后的报告密度，乘相应较小集合的 $P$。后者归纳已收敛，前者按[带线场](line-limit.md)及固定高斯卷积在一次范数中收敛。$\rho$ 任意，(4) 证明所需唯一极限。这一步没有从弱收敛直接推出微观壁条件核收敛。

## 只抽取每个变量至少一次的项

在 $E_0\prod_{i=1}^m(1+t_i B_i)$ 的对数中展开。交替和恰保留每个 $t_i$ 至少一次的项并取 $t_i=1$。每个恰一次的系数是 $\kappa(B_1,\ldots,B_m)$。其余合计至多 $C_m\prod_i\|B_i\|_\infty\sum_i\|B_i\|_\infty$，因为各按自身上确界归一后，对数在固定小多圆盘内有界。零范数时可直接消去。按[格上一阶式 (3)](shape-graph.md)，$B_i/h_i$ 可换成
$$
       E_0\left[\frac1R\sum_{j/R\in I_i}
                    v_i(j/R)\cdot\mathbb D_R(j/R)
                    \,\middle|\,\text{第 $i$ 份柱外}\right],
$$
格距极限的上确界误差为 $O(|h_i|^\eta)$。这些投影自身有统一上盖。在各不相接小管上再次用条件独立，各自只出现一次，所有子集的矩均不受撤去投影影响。由[位移分离收敛 (1)–(2)](displacement-ward.md)作 Riemann 和极限便得 (2) 和 (3)。没有用到两个插入相碰时的乘法定义。
