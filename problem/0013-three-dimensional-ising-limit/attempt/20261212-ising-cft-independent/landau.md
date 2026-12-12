# 第一条 Landau 曲线之后的正双跃

取[小正能量差上的真实分波 (1)–(4)](spin.md)。$s=S+h,\ S=4m^2,\ 0<h<h_0$，$t$ 为第二通道。将 $s$ 上下边缘之差除以 $2i$ 得 $D(s,t)$，先在前向小角定义，再按全纯延拓。令
$$
       T(s)=4S+\frac{4S^2}{s-S},\qquad
       L=\operatorname{arcosh}(1+2t/h)
                         -2\operatorname{arcosh}(1+2S/h).
$$
在 $t=T(s)$ 附近取正实支，所以 $L=0$ 在该曲线上。存在共同 $\epsilon>0$，使 $|L|<\epsilon$ 内
$$
 \boxed{\quad
      D(s,t)=B_h(L)+\frac{1}{8\pi^2\sqrt s}
                         \int_0^{2\epsilon}\frac{g_h(r)}{r-L}\,dr ,
     \quad
      g_h(r)=\int_0^r f_h(x)f_h(r-x)\,dx ,
     \quad}
 \tag{1}
$$
其中 $f_h$ 取[交叉低段 (4)](spin.md)，$B_h$ 全纯、对实 $L$ 取实值。故 $0<L<\epsilon$ 上，
$$
 \boxed{\quad
      \frac{D(s,t+i0)-D(s,t-i0)}{2i}
         =\frac{g_h(L)}{8\pi\sqrt s}
            \ \sim\ \frac{(32\pi^2 m)^2}{8\pi\sqrt s}\,
                           \frac{L}{\log^4 L}>0 .
          \quad}
 \tag{2}
$$
渐近指 $L\downarrow0$，对上述 $h$ 一致。$L<0$ 的这一跃度为零。$D$ 从左侧到曲线本身有有限值和有限一阶导数，二阶导数无界。双跃的次序固定，先取 $s$ 物理吸收，再延拓转移。没有预设两种次序相同。

交叉阈值与高自旋、双跃及产生粒子的关系可比较 Correia、Sever、Zhiboedov 的[第 3–6 节](https://arxiv.org/pdf/2006.08221#page=28)。该文第 4.2 节说明标准 Aks 论证使用的额外解析性。以下仅用[联合减法](joint.md)已经达到的邻域和真实低能酉性，把这一方向的双跃直接算出。

## 平方以后只留一个实积分奇点

令 $\theta=\operatorname{arcosh}(1+2t/h)$，$\alpha_0$、$a_h$ 如[分波稿](spin.md)。由该稿 (3)，对每个正偶数 $n$ 有
$$
         I_n(s)=\frac{e^{-2n\alpha_0}}{4\pi^2\sqrt s}
             \int_{[0,a_h]^2}e^{-n(x+y)}f_h(x)f_h(y)\,dx\,dy
                    +O(e^{-n(2\alpha_0+d)}).
 \tag{3}
$$
这是对实 $s$ 将两边缘相乘，用 $I_n=|M_n|^2/(16\sqrt s)$。交叉低段为实。取 $0<4\epsilon<\min(d,\inf a_h,1)$。在
$$
                 D(s,t)= I_0(s)+
                     \sum_{n=2,4,\ldots} I_n(s)
                                    (e^{n\theta}+e^{-n\theta})
$$
中，负指数项、零项和 (3) 的误差均在 $|L|<\epsilon$ 全纯。$x+y\ge2\epsilon$ 的正指数项同理。对 $r=x+y<2\epsilon$ 及 $\operatorname{Re} L<0$，先求正偶次几何和，得到
$$
             \frac{1}{e^{2(r-L)}-1}
                    =\frac{1}{2(r-L)}+\text{全纯项}.
$$
全纯项在所用范围一致有界。代入 (3) 即得 (1)。这一路径沿 $0<t<T(s)$ 的超物理实角从[正矩域](martin.md)继续而来，途中由[精确收敛环](spin.md)无其它阻挡。

## 跃度及端点

$f_h(x)$ 在 $x>0$ 的该小段实解析，近零导数由[低段导数](length.md#吸收部分可以先越过交叉阈值)或在卷积两半仅微分远离零的那一因子即可。因此 $g_h$ 在开段上局部光滑，普通 Cauchy 主值给 (2) 的等式。$f_h>0$ 来自 $I_0>0$ 及 Chebyshev 正项。作 $x=r y$，用
$\log^2 r\,f_h(r y)\le C$
及 $0<y<1$ 上的逐点极限即得 (2) 的常数。最后在 $L\uparrow0$ 时，(1) 中一阶导数的奇部按 $\int dr/(r\log^4 r)$ 可积，二阶则按 $\int dr/(r^2\log^4 r)$ 发散。由于 $dL/dt>0$ 在该点有限，同样的端点结论适用于 $t$。
