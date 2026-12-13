# 两个距离变量上的正定核与全部阶数

Lacia，ising-max-02。采用[任意双参数 (1)–(4)](kernel.md)及其候选前提，题定模型的每条实际切线，以 $K_X(1)=1$ 为磁规范。$\mathcal F_d$ 的径向变量始终取**平方频率**，原变量取普通半径 $r$。写 $A_X$ 为[剪切势 (1)](potential.md)中双磁线段分布的二次原函数。$A_X$ 对 $w\mapsto1-w$ 对称。$H_X(a,b)$ 指上一页的预解交叉核，两个参数都是质量的平方单位。

## 直接反演

对 $u,v>0$ 定义
$$
      \mathcal B_X(u,v)=(u+v)^{3/2}
          A_X\left(\sqrt{u+v},\frac{v}{u+v}\right).
$$
这里 $u=r(Y-y)$，$v=r(z-Y)$ 或互换。以分布读，取上页的零延拓和二幂求和。对 $\alpha_1,\alpha_2>0$，
$$
 \boxed{\quad
   \int_0^\infty t^{5/2} e^{-t}
                H_X(t\alpha_1,t\alpha_2)\,dt
    =\frac1{64\sqrt\pi}
       \left\langle \mathcal B_X(u,v),
                        e^{-(\alpha_1 u+\alpha_2 v)/4}\right\rangle .
 \quad}                                                            \tag{1}
$$
故 $H_X$ 唯一确定整份 $A_X$，再对 $w$ 求两次导即得全部线段分布。并有
$$
 \boxed{\qquad
        \langle\mathcal B_X,\overline{\phi(u)}\phi(v)\rangle\ge0
              \quad\big(\phi\in C_c^\infty(\mathbb R)\big).
 \qquad}                                                           \tag{2}
$$
这里没有断言 $\mathcal B_X$ 是逐点非负函数。

证明。先用交叉核稿 (1) 检验沿射线 $(t\alpha_1,t\alpha_2)$ 的紧支光滑 $t$ 权。代换后的径向变量 $d=t((1-w)\alpha_1+w\alpha_2)$ 对 $t$ 导数严格为正。由此检验定义的函数在两参数正紧段光滑，再对 $\alpha_i$ 作测试，与已证的双参数分布式相同，故可逐个参数使用。写 $d_0=(1-w)\alpha_1+w\alpha_2$。对一般径向输入 $A$，七维 Gaussian 变换给
$$
    \int_0^\infty t^{5/2}e^{-t}(\mathcal F_7 A)(t d_0)\,dt
        =2\pi^{7/2}\int_0^\infty r^6 e^{-d_0r^2/4}A(r)\,dr .
$$
这是用 $e^{-|p|^2}$ 测试 $\widehat A(\sqrt{d_0}\,p)$，两侧约去球面积。撤 $t$ 的截断需核对低端。在左端由单位变换
$$
           H_X(ta,tb)=t^{-4}K_X(1/\sqrt t)\,
                         H_{X_{1/\sqrt t}}(a,b),                   \tag{3}
$$
得 $0<t<1$ 时连同权至多 $C t^{\alpha-3/2}$，$\alpha>1/2$ 为体磁下幂。式 (3) 也直接由交叉核稿 (1) 和 $A_X(lr,w)=l K_X(l) A_{X_l}(r,w)$ 得出。右端同样可撤，具体对 $t\asymp l^{-2}$ 的光滑二幂块，换 $r=l r'$ 后，七维频率测试在新单位变成固定环测试，权另给 $l^{-7}$，总费用 $C l K_X(l)$，$l\ge1$ 可和。大 $t$ 端由 Gaussian 迅降。此核对排除了从 $t=0$ 另来的分布项。最后 $r^6 dr\,dw=\tfrac12(u+v)^{3/2}du\,dv$，代回系数得 (1)。

$\mathcal B_X$ 是支在闭正象限的温和分布，近原点的延拓由前稿同样的二幂控制确定。Laplace 变换在两参数右半平面全纯，值在正实轴给出后唯一，取固定实部后的 Fourier 反演即辨认分布。由 (1) 左侧的正定性，(2) 对实指数的有限复线性组合成立。为推至测试函数，在正半轴令 $x=e^{-u/4}$，$G(x)=\phi(-4\log x)$ 在零附近恒零。用多项式在 $[0,1]$ 上连同足够多阶导数逼近 $G(x)/x$（先逼近最高导数再积分）。乘回 $x$ 得有限正整数指数和，误差及所需各阶 $u$ 导数有共同的 $o(1)e^{-u/4}$ 上盖，并可在 $u=0$ 附近略向负侧延伸同一逼近。乘积在分布配对下收敛，证得 (2)。

## 各阶的矩阵

对 $i,j\ge0$，记
$$
             A_{ij}(r)=\int_0^1 (1-w)^i w^j A_X(r,w)\,dw .
$$
积分包括端点。每个 $a>0$ 都有正半定矩阵
$$
 \boxed{\quad
    \left[\frac1{(4\pi)^{i+j}}\,
            (\mathcal F_{7+2i+2j} A_{ij})(a)
           \right]_{i,j\ge0}\succeq0 .
 \quad}                                                            \tag{4}
$$
各项在正频率上是实解析函数。由交叉核稿 (1)，这个矩阵除以 $64\pi^4$ 就是
$[(-1)^{i+j}\partial_a^i\partial_b^j H_X(a,b)|_{b=a}]$。确实先把第二个参数写成 $a+h$，在 $a$ 的紧支测试下可以逐次求 $h$ 导，因径向测试仅平移 $wh$；第一参数独立变化同理。再用
$$
           \partial_a\mathcal F_d =-(4\pi)^{-1}\mathcal F_{d+2},
$$
它在径向 Schwartz 函数上由 Gaussian 变换及其宽度导数得到，或由 Bessel 递推。对此处的分布可先作光滑紧支近似，再在正频率段上用任意逆变换 Schwartz 窗及原点二幂控制取极限。正定性用同一核上取有限差分再趋于导数。

特别 $\mathcal F_7 A_{kk}$ 在 $a>0$ 的第 $2k$ 阶导数非负，且对每个 $0\le i\le 2k$ 有
$$
              (-1)^i\partial_a^i(\mathcal F_7 A_{kk})(a)\ge0 .
                                                                    \tag{5}
$$
从最高阶积分到无穷即可，积分常数均零。具体最高阶按 (3) 的参数导数有 $O_k(a^{-4+\beta-2k})$ 大端上盖，逐次积分所得解衰减至零。差是次数小于 $2k$ 的多项式，而 $\mathcal F_7 A_{kk}$ 在 $a$ 的大倍率环上测试有同样的 $O_k(a^{-4+\beta})$ 分布上盖，由 $A_X$ 的换元直接得到。故该差为零。$k=0$ 情形就是已知对角。
