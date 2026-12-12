# 三站虚场与全图任意实背景

本端 ising-c4-09。以下把 [t13w 两站稿 (2)](../20261211-scale-rigidity/zero/pair.md) 推到三站。实外场和探测方向均允许作用在整个有限图上。输入为[三阶稿 (1)](third.md)，无需几何估计。参见[坐标角稿 (4)–(5)](angle.md) 的实背景问题。

## 定理

任取无场有限铁磁 Ising 图和三个不同站 $1,2,3$，写 $Z(z)=E_0 e^{z\cdot\sigma}$，$M(v)=Z(iv)$，$m_i(h)=E_h\sigma_i$，$G_{ij}=E_0\sigma_i\sigma_j$。令 $0\le v_i<\pi/2$，令 $v$ 在其它站为零，并假设
$$
                B=\sum_{1\le i<j\le3}G_{ij}\tan v_i\tan v_j<1.
$$
这正是三站窗在首根以前的条件，因为 $M(v)=(1-B)\prod_i\cos v_i$ 且沿正射线 $B$ 非减。对任意全图实外场 $h$ 及 $|w|\le v$，有
$$
 \boxed{\displaystyle
       |Z(h+iw)|\ge Z(h)\, M(v)
                   \prod_{l=1}^3\sqrt{1+m_l(h)^2\tan^2 w_l}.}      \tag{1}
$$

特别地，三站虚场不论符号，实背景下均有共同的无零域。实背景不必支在这三个站。$B=1$ 的非负下界按连续性理解。

## 证明

写 $t_l=\tan w_l$，$z_l=1+\mathrm i d_l$，$d_l=m_l(h)t_l$。对 $\{l,j,k\}=\{1,2,3\}$ 定义
$$
      R_l=\Gamma_{jk}(h)t_j t_k,\quad r_l=|R_l|,\qquad
      b_l=G_{jk}|t_j t_k|,\quad
      T=\kappa_{123}(h)t_1t_2t_3 .
$$
则 $0\le r_l\le b_l$，$\sum b_l\le B$。由三阶稿
$$
                          T^2\le4 r_j r_k (b_l-r_l).              \tag{2}
$$
直接按中心矩展开，有
$$
 \frac{Z(h+\mathrm i w)}{Z(h)\prod_l\cos w_l}
           =z_1z_2z_3-\sum_l R_l z_l-\mathrm i T .                 \tag{3}
$$

固定 $l$，设 $\rho=r_j+r_k$、$s=\sqrt{r_j^2+r_k^2}$、$U=\sqrt{d_j^2+d_k^2}$。当 $r_j r_k>0$，
$$
 \begin{aligned}
 \frac{|R_j z_j+R_k z_k+\mathrm i T|^2}{|z_jz_k|^2}
 &\le\frac{\rho^2+(s U+|T|)^2}{1+U^2}
 \le \rho^2\!\left(1+\frac{T^2}{2r_jr_k}\right).
 \end{aligned}                                                      \tag{4}
$$
末步将交叉项上盖为 $2r_jr_k U^2+s^2T^2/(2r_jr_k)$，并用 $s^2+2r_jr_k=\rho^2$。开根后，由 (2) 及 $\rho\le1$，(4) 的根至多
$$
                 \rho\left(1+\frac{T^2}{4r_jr_k}\right)
                         \le \rho+(b_l-r_l).
$$
当 $r_jr_k=0$，(2) 给 $T=0$，用 $|z_j|,|z_k|\ge1$ 直接得同一上界。故
$$
      \left|\frac{\sum_l R_l z_l+\mathrm i T}{z_1z_2z_3}\right|
           \le r_l+\rho+(b_l-r_l)\le B.
$$
将 (3) 除以三因子，取反三角不等式，再用 $\prod\cos w_l\ge\prod\cos v_l$ 即得 (1)。

## 全图探测的曲率

固定 $v$ 如上，令 $C(v)=-\nabla^2 \log M(v)$，$G$ 为全图零场二点矩阵，$G_l=G e_l$。取 $w=v$，把 (1) 的对数在 $h=0$ 取二阶导数，则
$$
            C(v)\succeq G+\sum_{l=1}^3 (\tan v_l)^2 G_lG_l^T.      \tag{5}
$$
这是整个站空间上的半正定序。又由 [坐标角稿 (4)](angle.md) 的单站实平移论证，当 $l$ 为这三个站之一时
$$
                         \partial_l C(v)\succeq0 .                  \tag{6}
$$
该证明只需允许虚场在已指定的三站上变化。若 $v$ 至多有两个非零坐标，可将任意额外站取为第三站，故此时 (6) 对全体 $l$ 成立。上述 (1)、(5)、(6) 都能对固定支撑外场、有限探测表按自由盒耗尽传到无限格。

这里没有推出全部偶阶 Taylor 系数逐项半正定，(5) 也不能替换成三个延展窗。有限个站经磁化场定标会消失，仍需处理站数随格距变大的窗。
