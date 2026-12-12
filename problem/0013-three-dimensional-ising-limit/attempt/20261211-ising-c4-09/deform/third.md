# 任意纯虚背景的三阶界

沿用[三站传递](transfer.md)的 $q,C,R$。令 $v$ 为任意实虚窗，$M(v)\ne0$。$T_{ij\ell}=\partial_{v_j}C_{i\ell}$ 全对称。有限图上任意三站均有
$$
 \boxed{\qquad
       T_{ij\ell}^2\le4 C_{i\ell} C_{j\ell}(C_{ij}-G_{ij}).
       \qquad}                                                      \tag{1}
$$
这是[任意实场三阶](../third.md)对应的虚场版本，背景的各坐标可以同时取任意符号与大小，允许越过较早的根。还有
$$
 \left(\frac{T_{ij\ell}}{2}-q_j G_{ij}C_{j\ell}\right)^2
   \le (C_{i\ell}-G_{ij}C_{j\ell}) C_{j\ell}
                             [C_{ij}-G_{ij}(1+q_j^2)].             \tag{2}
$$
此页的 $T$ 对虚坐标求导，等于复三阶累积量乘 $\mathrm i$。所有指标可重合。各个 $C$ 均在同一虚窗下计算。

## 只用模比较的证明

固定 $\ell$，令 $v'=v+t e_\ell$，$b=\sin t/(\cos t-q_\ell\sin t)$。在分母非零时，
$$
 \begin{aligned}
             M(v')&=M(v)(\cos t-q_\ell\sin t),\\
             q_i(v')&=q_i+b C_{i\ell},\\
             C_{ij}(v')&=C_{ij}+b T_{ij\ell}+b^2 C_{i\ell}C_{j\ell}.
 \end{aligned}                                                       \tag{3}
$$
从第一式对 $v$ 求对数导数得到第二式，再求导并用 $\partial_{v_j}b=b^2 C_{j\ell}$。实 $b$ 可取遍整个实轴。由[模比较 (7)](modulus.md)知最后一个二次多项式恒不低于 $G_{ij}$，得到 (1)。

## 三站传递的加强

把 (3) 的活动坐标换成 $j$。由[三站传递 (2)](transfer.md)，
$$
 \begin{aligned}
 0\le C_{i\ell}(v+t e_j)-G_{ij} C_{j\ell}(v+t e_j)
    ={}&C_{i\ell}-G_{ij}C_{j\ell}\\
       &+b(T_{ij\ell}-2 q_j G_{ij} C_{j\ell})\\
       &+b^2 C_{j\ell}(C_{ij}-G_{ij}(1+q_j^2)).
 \end{aligned}
$$
这里 $b$ 用 $q_j$ 定义，且 $C_{jj}=1+q_j^2$。判别式给 (2)。若 $C_{j\ell}=0$，(1) 已给 $T=0$。其余情形用两维 Cauchy–Schwarz 将 (2) 右边开根后加 $|q_j|G_{ij} C_{j\ell}$，即可恢复 (1)。

## 多站与实际切线

对任意三枚非负窗 $f,g,u$ 有
$$
      |T(f,g,u)|^2\le 4 C(f,u) C(g,u)
                                 [C(f,g)-G(f,g)].                  \tag{4}
$$
这是把 (1) 开根、用非负权求和，再用
$\sum_{i,j,\ell} a_{i\ell} b_{j\ell} c_{ij}\le
\|a\|_2\|b\|_2\|c\|_2$，取 $a_{i\ell}=\sqrt{f_i u_\ell C_{i\ell}}$、$b_{j\ell}=\sqrt{g_j u_\ell C_{j\ell}}$、$c_{ij}=\sqrt{f_i g_j(C_{ij}-G_{ij})}$。探测窗若有号，可在右侧使用绝对值。虚背景 $v$ 无须非负或取绝对值。

对沿途 $M(v(t))\ne0$ 的逐站非减光滑实窗路径，从 $v(0)=x$ 到 $v(1)=y$，还有
$$
 \left|\sqrt{(C_y-G)(f,g)}-\sqrt{(C_x-G)(f,g)}\right|
       \le \sqrt{(q_y-q_x)(f)(q_y-q_x)(g)}                         \tag{5}
$$
对非负 $f,g$ 成立。在根号内先加 $\epsilon>0$，用 (4) 于 $u=v'(t)$，以 Cauchy–Schwarz 沿路径积分，送 $\epsilon\downarrow0$ 即得。右侧两个差都非负，由 (7) 的逐项下盖。只要 $x\le y$ 的直线段上配分非零即可。

在固定三维临界无限格上，有限站表可自由耗尽。对任意实际磁切线，(4) 和直线版 (5) 对实光滑紧支窗成立，$G$ 取该切线的零场二点。用格胞积分保序，沿给定网格列由[混合矩传递](../../20261211-critical-magnetic-path/paper/field.tex)取极限即可。只要求指定虚背景处或所用紧线段上配分不为零，故分母在充分晚的近似中有统一正的模下界。
