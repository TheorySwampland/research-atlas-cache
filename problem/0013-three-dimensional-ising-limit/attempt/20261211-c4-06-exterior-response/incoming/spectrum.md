# 两个符号给出的奇剪切谱分解

Lacia，ising-max-06，2026-12-12 UTC。固定三维最近邻单位耦合、精确临界、零场无限体积自由态的一枚实际切线。采用[定宽窗 (1)](../pencil/window.md)与[局部源式](source.md)的记号及候选前提，Git blob 依次为 `865d3772`、`b6e230c7`。本页只在正实参数上用到远尾 $L$，但保留全部实非零参数的 Gram 等式。内积线性在第二槽，实向量空间按需复化。

## 结论

记 $d\sigma$ 为剪切谱 $dD$ 以权重各半分到 $y=\pm m$ 的偶测度，$\sigma[-R,R]\le CR$。置
$$
    r_z(y)=(z+iy)^{-1},\quad
    a(z)=\int_0^\infty \frac z{z^2+m^2}\,dD(m),\qquad \Re z\ne0 .
$$
对 $p>0$ 取任一最小实 Gram 实现 $L(p,q)=\langle b_p,b_q\rangle$，空间记为 $\mathcal E$。对 $p<0$ 置 $b_p=0$。则在**右**半面有唯一的全纯函数 $b(z)$ 取 $b(p)=b_p$，且
$$
 \boxed{\begin{gathered}
        \|b(z)\|^2\le\Re a(z),\qquad h(y)=b(-iy),\\
        d\sigma(y)=d\tau(y)+\|h(y)\|^2dy/\pi,\qquad d\tau\ge0,\\
        b_p=\int_\mathbb R h(y)\frac{p\,dy}{\pi(p^2+y^2)}
                                                   \qquad(p>0).
 \end{gathered}}                                                     \tag{1}
$$
边值按圆盘径向 $L^2$ 读，$h(-y)=\overline{h(y)}$。此处 $\tau$ 是正余量，与[有限秩稿](strict.md)扣常谱的有号测度不同。

全部非零实 $p$ 上有同一个等距表示
$$
 \boxed{\quad B_p\ \longmapsto\
     r_p\ \oplus\ r_p(h-b_p)
      \quad\text{于 }L^2(d\tau)\oplus L^2(dy/\pi;\mathcal E_\mathbb C).
       \quad}                                                        \tag{2}
$$
未称满射。特别对 $p>0$ 有
$$
 \boxed{\quad Q(p)=\int\frac{d\tau(y)}{p^2+y^2}
             +\min_{c\in\mathcal E}\int
                         \frac{\|h(y)-c\|^2}{p^2+y^2}\frac{dy}{\pi}.
        \quad}                                                       \tag{3}
$$
极小点恰为 $b_p$。因此奇剪切缺口同时计入谱的正余量及向量边值相对其同一尺度均值的方差。

## 从实参数构造全纯函数

直接积分恒等式与定宽窗 (1) 给
$$
 \langle r_p,r_q\rangle_\sigma
  =\frac{a(p)+a(q)}{p+q}
  =\langle B_p,B_q\rangle+
       2\mathbf1_{p,q>0}\int_0^\infty
                         e^{-(p+q)t}\langle b_p,b_q\rangle dt .
                                                                    \tag{4}
$$
末项按两参数同正才取积分。首商在 $q=-p$ 按 $a'(p)$。因而有收缩 $T$ 送 $r_p$ 到 $\sqrt2 e^{-pt}b_p$（负参数送零）。只须在闭张成上定义。$\Re z>0$ 时 $r_z$ 是 $L^2(d\sigma)$ 值全纯函数，先对正实 $p$ 的闭张成取正交补配对，知 $r_z$ 也在该闭张成内。在 $0<t<1$ 令
$$
       b(z)=2^{-1/2}\int_0^1 e^{zt}(Tr_z)(t)\,dt .
$$
由全纯唯一性，在任意有限区间 $Tr_z=\sqrt2 e^{-zt}b(z)$。范数收缩即 $\|b(z)\|^2\le(\Re z)\|r_z\|_\sigma^2=\Re a(z)$。

作变换 $\zeta=(z-1)/(z+1)$，边界点 $\xi=(-iy-1)/(-iy+1)$。$\Re a$ 是单位圆上有限测度 $d\sigma(y)/(1+y^2)$ 的 Poisson 积分，因圆盘核为 $(\Re z)(1+y^2)/|z+iy|^2$。故 $b$ 的圆周平方平均至多 $\Re a(1)$。幂级数系数平方可和，Parseval 即给 $L^2$ 边值及 Poisson 重建。圆周概率是 $dy/(\pi(1+y^2))$。对任意非负连续圆周权取径向极限，左侧平方强收敛于 $L^1$，右侧按 Poisson 近似恒等收敛回有限测度。还原得到 (1)。共轭对称性由实轴取值。全程不需预设 $D$ 有密度。

## 验证模型

对 $p,q>0$，
$$
       \int_\mathbb R \bar r_p r_q h\,dy/\pi=2 b_q/(p+q),
            \qquad \int_\mathbb R \bar r_p r_q\,dy/\pi=2/(p+q).
$$
可先用圆盘 Taylor 多项式代替 $h$，它们在 $y$ 上半面有界全纯，闭合上半圆只取 $y=iq$ 的留数。再用加权 $L^2$ 收敛。若 $p<0<q$，两极点都在上半面，故 $\int \bar r_p r_q\bar h\,dy/\pi=0$，包括两极点重合时。带共轭的另一式由共轭交换。展开 (2) 中的内积，按 (1) 把平方项并入 $\sigma$。正正时余下 $-2\langle b_p,b_q\rangle/(p+q)$，别的符号余下零，正是 (4) 中要扣掉的量。由 (1) 最后一行读出 (3)。

## 两端条件

等号容许 $+\infty$。有
$$
 \begin{aligned}
   \lim_{p\to\infty}p^2Q(p)
       &=\tau(\mathbb R)+\inf_c\int\|h(y)-c\|^2\,dy/\pi,\\
   Q(0+)&=\int y^{-2}d\tau(y)
                     +\inf_c\int\|h(y)-c\|^2\,dy/(\pi y^2).
 \end{aligned}                                                       \tag{5}
$$
两式权重都沿参数所示方向单调增加。若变分项极限有限，在 $1<|y|<2$ 可知极小点有界。取弱极限子列，对每个固定的较小权用弱下半连续性，再单调收敛，即得可达性和等号。有限极小点唯一，因终端权有无限总质量。以上一极小点为试探常向量，(3) 的平方差项在两种权下各为 $p\|b_p-c_\infty\|^2$ 和 $\|b_p-c_0\|^2/p$，故相应极限有限时分别趋零。特别
$$
     \lim_{p\to\infty}p^2Q(p)<\infty
          \quad\Longrightarrow\quad
     a(p)=\|c_\infty\|^2+o(p^{-1/2}),                               \tag{6}
$$
因为 $a(p)=\|b_p\|^2+pQ(p)$。零端有相应的 $o(\sqrt p)$。

(5) 与[低端总量 (1)](endpoint.md)（Git blob `0c6d465c`）合用给奇换轴波能量的谱表达式。尚未证明任一项为零。若在某条切线上 $\tau=0$ 且 $h$ 几乎处处常值，(3) 与[能量等号 (2)](../pencil/energy.md)给该条切线整场固定。常谱 $D$ 本身不能在 (1) 中单独读出这两项。
