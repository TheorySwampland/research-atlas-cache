# 用一个同号的解析矩推动实右端

沿用[平移乘积和单切口色散 (1)–(8)](symmetric.md)及所列全部候选输入。这里 $s+t+u=1$，物理 $v=E_{\rm cm}^2/(4m^2)>1$，角吸收系数 $I_j(v)\ge0$。将乘积的参数范围扩至
$$
                     -1<b<1 .
$$
[初始色散证明](symmetric.md#初始小乘积的整函数)中的估计仍成立。事实上 $v+b>0$，在 $r=0$ 时切口的另两根 $-b,1+b-v$ 仍严格小于一，至少一根模小于一；$\partial_v y_b(v,0)=2v-1-b\ge 1-b$。基准椭圆右端 $(1+b)(v^2-b^2)$ 严格正，$H_b+v(v+b)$ 也有正下界。大 $v$ 根仍靠近 $-b$。各估计允许依赖固定 $b$，不在端点本身作延拓。

## 哪些实点算作已到达

令
$$
 \begin{aligned}
     r_b(v,t)&=(v+b)(t+b)(v+t-1-b),\\
     A_b&=(v+b)(v-1)^2/4,\quad
     H_b=(v+b)(v-1-2b)^2/4,\quad B_b=A_b-H_b,\\
     D_b(v,r)&=\sum_{j\in2\mathbb Z}I_j(v)
                    T_{|j|/2}\big(1+2(r-B_b)/A_b\big).
 \end{aligned}
$$
称右端可到 $R$，若对 $0<r<R$ 在每个紧 $v$ 段上都有
$$
             \int\sum_j I_j(v)
                     \cosh\big(j\lambda_b(v,r)\big)\,dv<\infty ,
             \qquad
       \lambda_b(v,r)=\operatorname{arsinh}
                          \sqrt{\frac{(r-B_b(v))_+}{A_b(v)}} .
 \tag{1}
$$
若 $r\le B_b$ 时，真实基准带仍可取。因 $-H_b\le0$，对每个 $0\le r<R$ 可在其邻域用稍大的 $r'$ 和[基准带 (5)](symmetric.md)取得所需角椭圆的紧内上盖。两端 $v\downarrow1$ 和 $v\to\infty$ 由[几何及积分前提](symmetric.md#几何及积分前提)统一处理。因此 (1) 允许在任一 $[0,r]$ 的复邻域用原稿 (6)–(7)，且在大正 $x$ 附近与原 Martin 公式相合。

在有限端点 $R>0$，称 $v$ 有余量，若在此 $v$ 的某个邻域，(1) 在 $R+\epsilon$ 对某个 $\epsilon>0$ 成立。无余量的集合 $K$ 闭且在 $(1,\infty)$ 的紧内段，由基准带有
$$
             B_b(v)+v(v+b)\le R \quad (v\in K).
 \tag{2}
$$
故 $R$ 严格在这些 $B_b$ 右侧。如果 $K$ 空，则可到更大的右端。

## 同号判据

设右端可到 $R$，取
$$
     y=y_b(v,r)=v^2-(1+b)v+b(1+b)+\frac r{v+b}.
$$
若存在多项式 $p$ 和整数 $a\ge \deg p+2$，使在整个 $K$ 有
$$
     \boxed{\quad
          \partial_v y_b(v,R)\,p\big(y_b(v,R)\big)>0 ,
                       \quad}
 \tag{3}
$$
则 $K$ 为空。特别地，对于 $v\ge\nu>1$，有
$$
             \partial_v y_b(v,r)>0
                   \quad (r<r_b(\nu,\nu)).
 \tag{4}
$$
因为 $\partial_v y=2v-1-b-r/(v+b)^2$，且 $r_b(v,v)=(v+b)^2(2v-1-b)$ 严格递增。故若 $R<r_b(\nu,\nu)$ 且所有 $v<\nu$ 都有余量，就可继续推动右端。

证明 (3)。取 $x_0$ 足够大的正实数，在 $0\le r\le R+1$ 附近，$x$ 在 $x_0$ 旁，原振幅按[大根处的延拓](symmetric.md#沿-r-延拓)全纯。对 $x$ 求一次或数次导数，按
$$
    \sum_{\zeta=s,t,u}\frac1{v-\zeta}
       =\frac1{v+b}+\frac{\partial_v y}{x+y}
$$
消去纯减法项。以常系数线性组合取出 $p(y)/(x_0+y)^a$，将分子按 $x_0+y$ 展开即可。由此在 $r<R$ 的实内段，
$$
        \int_1^\infty D_b(v,r)\,w(v,r)\,dv,\qquad
        w(v,r)=\frac{\partial_v y\,p(y)}{(x_0+y)^a}
 \tag{5}
$$
是一个可全纯越过 $R$ 的函数。无穷处权为 $O(v^{-3})$。为让 (3) 清楚地用于积分，只在含 $K$ 的有限个小闭段之并 $J$ 上保留 (5)，其余有共同余量故可解析越过。取 $J$ 使在其上 $w(v,R)>c>0$，$R>B_b(v)+c$。

对 $r_0<R$ 接近 $R$，写 $d_i(v)=[z^i]D_b(v,r_0+z)$。这些系数非负，因每个 Chebyshev 多项式在一右侧有非负 Taylor 系数。按[相切稿的系数归纳](turning.md#一次解析矩排除单侧阻挡)，$m_i=\int_J d_i$ 满足
$$
           (c/2)m_i\le C^{i+1}
                         +\sum_{k<i} C^{i-k+1}m_k ,
$$
其中 $C$ 可与 $r_0$ 无关。故 $m_i\le C_1^{i+1}$，正系数求和给 $J$ 上 (1) 在某个 $R+\epsilon$ 成立。$J$ 的内部含 $K$，矛盾。证明没有先假定高分波在实能量附近一致小。
