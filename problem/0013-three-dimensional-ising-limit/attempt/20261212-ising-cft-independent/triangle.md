# 固定三角形上三点的首项与临界角

采用[三点 Fermat 指数](fermat.md)、[三壳 (1)](cubic.md)及[两壳 (1)](twoleg.md)的同一候选前提。$x_i$ 三点互异，固定三枚非负非零紧支光滑窗。写 $U_L=U_f(Lx_1,Lx_2,Lx_3)$，$\mathcal S$ 为三点的 Fermat 长度。以下等价号均为**相对**误差趋零，首项系数严格正。只固定形状后令 $L\to\infty$，不在角度同时趋临界时主张一致性。

## 三角都小于 $120^\circ$

设 $o$ 为内点 Fermat 解，$l_i=|x_i-o|$，$n_i=(x_i-o)/l_i$，$\sum n_i=0$，
$$
               H=\sum_i\frac{1-n_i n_i^t}{l_i}.
$$
此处 $1$ 指三维恒等矩阵。则
$$
  \boxed{\quad
    U_L\sim
       \frac{g_3\prod_i M_i(mn_i)}{(4\pi)^3\prod_i l_i}
        \frac{(2\pi/m)^{3/2}}{\sqrt{\det H}}\,
                       L^{-3/2}e^{-mL\mathcal S}.
           \quad}
 \tag{1}
$$

## 第三角大于 $120^\circ$

包括第三点在另两点之间的共线情形。置 $o=x_3$，对 $i=1,2$ 定义 $l_i,n_i$ 同上，$n_3=-(n_1+n_2)$，故 $|n_3|<1$，$\mathcal S=l_1+l_2$。有
$$
   \boxed{\quad
        U_L\sim
         \frac{g_2(n_1,n_2)\prod_i M_i(m n_i)}
                   {(4\pi)^2l_1 l_2}\,
                         L^{-2}e^{-mL\mathcal S}.
              \quad}
 \tag{2}
$$
这里第三腿的权包括尚未取到第三枚极点的整份传播，不能在 (1) 中只将 $l_3$ 换成常数。

## 第三角恰等于 $120^\circ$

仍取上段的记号，此时 $a=n_1+n_2$ 是单位向量，$n_3=-a$。写
$$
      H_0=\sum_{i=1,2}\frac{1-n_i n_i^t}{l_i},\qquad
                     q=a^t H_0 a=\tfrac34(l_1^{-1}+l_2^{-1})>0 .
$$
则
$$
  \boxed{\quad
        U_L\sim
          \frac{g_3\prod_i M_i(m n_i)}{(4\pi)^3l_1 l_2}
          \frac{\pi}{m}\sqrt{\frac{2\pi}{m q}}\,
                          L^{-3/2} e^{-mL\mathcal S}.
           \quad}
 \tag{3}
$$
当从内点形状趋向这一形状时，$\det H\sim q/l_3^2$。故 (3) 的系数恰为 (1) 从该侧取极限所得系数的一半。

## 实空间求首项

令 $o=0$，依[去低极点 (2)–(3)](fermat.md)写
$$
       U_L=\int W(u,v)\prod_{i=1}^3 G(Lx_i-w-s_i)
                                 \,d^3u\,d^3v\,d^3w,
        \qquad (s_1,s_2,s_3)=(u,v,0).
 \tag{4}
$$
$G$ 为有限个 Yukawa 核的卷积，最低项 $c_1 Y_m$，$c_1>0$。$W$ 的直径指数 $m_*>\sqrt3 m$。先将 $|u|+|v|$ 截至 $L^{1/10}$，相对于 $e^{-mL\mathcal S}$ 的误差小于任意反幂。具体由三点距离和不等式
$$
       \sum_i |Lx_i-w-s_i|
             \ge L\mathcal S-\mathcal S(u,v,0)
             \ge L\mathcal S-\sqrt3\max(|u|,|v|,|u-v|)
$$
留下 $e^{-c(|u|+|v|)}$。当 $|w|>C L$ 时还可留 $e^{-c' |w|}$ 的余量。确实求和的第三项单独至少 $|w|-L|x_3|$，取足够大的 $C$ 再与上式平均即可。分母三个 $|Lx_i-w-s_i|^{-1}$ 的局部奇性只给多项式费用，按 $(w+u,w+v,w)$ 分别积分，在各单位立方用它们的绝对一阶积分上盖。

内点情形，$w=0$ 是未平移时严格极小点。由正定 $H$、紧环和无穷远增长，其距离和超额至少 $c\min(|w|^2/L,|w|)$。$|w|\ge L^{1/2+1/12}$ 的代价远大于 $O(L^{1/10})$ 的位移误差，仍可忽略。保留区域内三腿都长，用最低 Yukawa 项，距离和为
$$
             L\mathcal S-\sum_i n_i\cdot s_i
                       +\frac{w^t H w}{2L}+o(1)
$$
误差一致。三个分母乘积渐近 $L^3\prod_i l_i$。对 $w$ 作高斯积分，另两变量给
$\mathcal W_f(mn_1,mn_2,mn_3)$，由[三重系数](cubic.md)乘 $c_1^3$ 正为 $g_3\prod_i M_i$。带绝对值的权仍可积，故即使 $W$ 有号也能控制误差。得 (1)。

角大于临界时，第三腿保留 $G(w)$。其余两腿的线性下界给 $e^{m(n_1+n_2)\cdot w}$ 倍，$|n_1+n_2|<1$ 使 $w$ 尾可积。可先将 $w$ 截至 $L^{1/5}$，余项仍指数小。两长腿的分母渐近 $L^2 l_1 l_2$，指数只需保留线性项。因此系数为
$$
       c_1^2\mathcal W_f(m n_1,m n_2,m n_3)
           \int G(w)e^{-m n_3\cdot w}\,d^3w
               =g_2(n_1,n_2)\prod_i M_i(m n_i)
$$
再乘 (2) 所列的几何因子。得 (2)。

恰在临界角，仍只将前两腿展开到二次。$H_0$ 正定，距离和超额除二次下盖外还有非负项 $|w|-a\cdot w$，故同内点情形可先令 $|w|\le L^{1/2+1/12}$。第三腿较高的 Yukawa 项在 $e^{m a\cdot w}$ 权下积分有界。最低项除 $c_1/(4\pi)$ 后所需的积分是
$$
             \int |w|^{-1}e^{-m(|w|-a\cdot w)}
                     e^{-m w^t H_0w/(2L)}\,d^3w .
$$
置 $w=t a+z$，$z\perp a$，$b=|w|-t$，横向极角为 $\varphi$。体元除以 $|w|$ 恰为 $dt\,db\,d\varphi$，$b\ge|t|-t$，$|z|^2=b^2+2bt$。负 $t$ 部分有界。正 $t$ 置 $t=\sqrt L\,u$，再除以 $\sqrt L$，由 $e^{-mb-c u^2}$ 支配，极限
$$
                \frac{2\pi}m\int_0^\infty
                           e^{-m q u^2/2}\,du
                    =\frac\pi m\sqrt{\frac{2\pi}{m q}} .
$$
两长腿给 $L^{-2}/(l_1 l_2)$，所以实际总幂为 $L^{-3/2}$。再按三壳取值即得 (3)。

## 临界角附近的过渡

固定第三点为零，另两点的长度趋于正数，方向趋于两个夹角为 $120^\circ$ 的单位向量。若形状随 $L$ 变化而
$$
                  \lambda_L=\sqrt L\,(|n_1+n_2|-1)
$$
保持在固定紧段，可在 (3) 中用**当时的** $l_1+l_2$ 替代指数中的 $\mathcal S$，把系数的最后一项换为
$$
                 \frac{2\pi}{m}
                    \int_0^\infty
                       \exp\{-m q u^2/2+m\lambda_L u\}\,du .
$$
其余系数在极限形状读取。确实取 $a=(n_1+n_2)/|n_1+n_2|$，两长腿的指数多出 $m\lambda_L t/\sqrt L$。截断 $u,v,w$ 时，大距离上 $c\min(|w|^2/L,|w|)$ 足以吸收 $O(|w|/\sqrt L)$，有界区域超额至多损失常数。更明确地，实际最短长度与 $l_1+l_2$ 相差至多 $C/L$，由未缩放的强凸二次下盖和 $O(L^{-1/2})$ 的斜率差即得。因此初始去掉大 $u,v$ 的估计不变。最后的支配函数只需换为 $C e^{-mb-c' u^2}$。这也给出固定界内任意收敛的 $\lambda_L$ 所对应的过渡系数。
