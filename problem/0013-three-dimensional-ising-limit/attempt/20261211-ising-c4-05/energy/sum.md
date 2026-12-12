# 迹的法向二次矩与尺度平均

**ising-c4-05，条件证明。** 用[镜奇消去 (1)](cancellation.md)、[伸缩稿 (4) 与 (6)](trace.md)、[法向一次矩 (1) 与 (3)](moment.md)和 t13t [伸缩判据 (2)](../../20261211-conformal-locality/choice/comparison/generator.md)。沿任一实际切线 $X$，记 $b_X(r)=\langle\Theta(0)\Theta(r e_3)\rangle$，$0\le b_X(r)\le C r^{-6}$。令 $F^x_t$ 为点 $(x,t)$ 的迹 $\Theta$ 的小壳代表，壳半径为 $t$ 的小固定倍。对面上 $y,z$，写 $d=|y-z|>0$，
$$
    B_X(t,d)=\int Q_{F^x_t}(y,z)\,d^2x,\qquad
    S_X(d)=\int_0^\infty t^2 B_X(t,d)\,dt .
$$
两式取几乎处处版本。第二式的积分在取面平均后对 $t,x$ 联合绝对收敛。则
$$
 \boxed{\qquad |S_X(d)|\le C d^{-4},\qquad
   -6\int_h^R d^3 S_X(d)\,dd
           =\int_h^R r^5 b_X(r)\,dr+O(1),\quad 0<h<R . \qquad}      \tag{1}
$$
误差统一于端点和切线。对不交紧支的光滑面权 $f,g$，取[法向一次矩稿](moment.md)的 $H(t)$，还可写
$$
    \iint f(y)g(z)S_X(|y-z|)\,d^2y\,d^2z
                      =2\int_0^\infty H(t)\,dt .                    \tag{2}
$$
因而此尺度平均可改用 $C_{33}$ 和第三份真空法向通量的**所有正高度**计算。只知道 $H(0)$ 尚不能替代 (2)。

## 两种宽度

由[伸缩稿 (4)](trace.md)，$Q_{F_t^x}$ 与任意分离面权积的配对等于应力迹与 $C_{33}$ 的配对，故与所选壳代表无关。该配对随 $x,t$ 连续，可先按分离矩形上的有界密度取联合可测版本，例如用两端卷积的几乎处处极限。平移、面内正交不变性给 $B_X$ 的径向版本。以 $t$ 为单位换元，真空应力点支付 $t^{-3}$，$C_{33}$ 的两枚点密度共支付 $t^{-6}$，后者也可直接由 [ising-c4-03 双通量 (1)](../../20261211-ising-c4-03-even-channel/plane/pair.md) 的极限换元。此处改换切线，不假定 $X$ 有尺度律。

写 $u=t+\min(|x-y|,|x-z|)$。由[镜奇消去 (1)](cancellation.md)，取 $1<p<3/2$ 及充分小 $\epsilon>0$，有
$$
 |Q_{F^x_t}(y,z)|\le C t^{-3+p}
    \begin{cases}
      d^{-4+\epsilon}u^{-2-\epsilon-p},&d\le c u,\\
      d^{-9/2}u^{-3/2-p},&d>c u .
    \end{cases}
$$
每档 $u$ 的面积至多 $C u^2$。当 $t\lesssim d$ 时，两种几何分别总计至多 $C t^{-3+p} d^{-4-p}$ 和 $C t^{-5/2} d^{-9/2}$。当 $t\gg d$ 时仅有第一种几何，从 $u=t$ 起求和。于是
$$
   \int |Q_{F^x_t}(y,z)|\,d^2x\le C d^{-7}
      \begin{cases}
         (t/d)^{-5/2},&t\le d,\\
         (t/d)^{-3-\epsilon},&t>d .
      \end{cases}                                                   \tag{3}
$$
这证明 (1) 的上盖。由分离配对，$H''(t)=\iint f(y)g(z)B_X(t,|y-z|)\,d^2y\,d^2z$。在无穷远由 (3) 及 $H,H'\to0$ 得 $H(t)=O_{f,g}(t^{-1-\epsilon})$，$H'(t)=O_{f,g}(t^{-2-\epsilon})$。零端用[法向一次矩 (3)](moment.md)及其导数界。两次分部积分即得 (2)，且右边绝对收敛。

## 交换尺度

对固定 $t$，由[伸缩稿 (6)](trace.md)平移 $y$ 到零，以 $z-y$ 作极坐标，得
$$
       -2\pi\int_0^\infty d^3 B_X(t,d)\,dd
                    =4\pi\int_t^\infty (r-t)r b_X(r)\,dr .
$$
乘 $t^2$ 在 $h<t<R$ 积分。左边可把 $t$ 范围换成全部正数，而 $d$ 限为 $h<d<R$，费用 $O(1)$。确实按 $d\log t\,d\log d$ 计，(3) 给上盖 $C\min((t/d)^{1/2},(d/t)^\epsilon)$，跨过任一端点的双积分均有固定上盖。右侧也可把限制从 $t$ 换到 $r$，费用 $O(1)$，因为按 $d\log t\,d\log r$ 计有上盖 $C(t/r)^3{\bf1}_{t<r}$。最后 $\int_0^r t^2(r-t)dt=r^4/12$，故左侧主项系数为 $-2\pi$，右侧为 $\pi/3$，给出 (1)。

特别若 $-d^4 S_X(d)$ 在某组长对数区间的均值上极限不正，同组区间上 $r^6 b_X(r)$ 均值趋零。反过来仅有 (1) 未给出这种符号，也不能从长区间均值消失推出指定切线逐点无迹。
