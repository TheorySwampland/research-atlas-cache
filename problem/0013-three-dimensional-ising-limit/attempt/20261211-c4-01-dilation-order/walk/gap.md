# 全部零点到连续逆谱的统一夹角收缩

`ising-c4-01` · Lacia。使用[热迹稿 (1)–(4)](heat.md)、t13s 的[任意排名定价 (1)][count]、[全尺度泡界][bubble]和[滑动幂][power]，沿用这些候选证明的前提。下面的谱隙引理本身只要 (1)。可在两条未给尺度律的实际切线之间应用，亦可在同一切线上比较不同窗。缺的是反向比较，未证 C。

## 正根的相对幂

固定非零非负实 Schwartz 窗 $f$，用 $X$ 的任一正常数单位。正根记为 $y_n$，倒数 $\lambda_n=y_n^{-1}$。存在 $C,c>0$ 及 $1/2<\gamma\le\Gamma<1$ 使
$$
          c(k/j)^\gamma\le y_k/y_j\le C(k/j)^\Gamma
                   \qquad (k\ge j\ge1) .                          \tag{1}
$$
常数对全部实际切线统一，允许固定的不同窗使用同一组较宽常数。对归一化无要求。

确实，按 t13s 的[定价 (1)][count]及[全尺度泡界][bubble]，在原格 $R$ 对每个固定 $n$ 取 $s_n=R n^{-1/3}$，未归一根与 $b_{s_n}\asymp s_n^{-3}/g_{s_n}$ 可比，$g_s$ 为二点平方根，比较常数与 $n$ 无关。非紧支窗适用同一证明，由定价稿末段的可和上盖和内平台下盖。若
$$
        c(r/R)^b\le g_R/g_r\le C(r/R)^a,\qquad
                  1/2<a\le b<3/4 ,
$$
可取 $\gamma=1-b/3>3/4$、$\Gamma=1-a/3<5/6$。在同一格距对任意固定 $k,j$ 取比，送到实现场律的子列。每个固定排名用整函数局部一致收敛和实轴单根传递，故全体整数对在极限中都有同一常数。并未要求格上同时控制超过有效范围的高排名。

## 速度的谱隙

对所有满足 (1) 的正数列，记
$$
 \Theta(x)=\sum_{n\ge1} e^{-x y_n^2},\qquad
      (P a)(x)=\frac{\sum_n e^{-x y_n^2}a_n}{\Theta(x)}.
$$
取 $\sum_n a_n^2 y_n^{-2}<\infty$，$d=\sum_n a_n y_n^{-2}/\sum_n y_n^{-2}$。有 $0<\rho<1$ 只依赖 (1) 的常数，使
$$
 \boxed{\quad
   \int_0^\infty |P a(x)-d|^2\Theta(x)\,dx
       \le\rho^2\sum_n (a_n-d)^2 y_n^{-2}.
 \quad}                                                             \tag{2}
$$
特别是[热迹稿 (8)](heat.md)右端可统一乘 $\rho^2$。这适用于一次或三轴同时膨胀。在同窗任意大的三轴等比膨胀上，仍可使用相同常数，因为等比膨胀后再标准化还属于实际切线族。

**证明。** 先对每个 $x$ 写加权方差，再用非负和式积分。记未扣平均的二次损失为 $D$，有
$$
 D=\sum_n a_n^2 y_n^{-2}-\int_0^\infty |P a|^2\Theta\,dx
   =\sum_{m<n}(a_m-a_n)^2\int_0^\infty
                     \frac{e^{-x(y_m^2+y_n^2)}}{\Theta(x)}\,dx.       \tag{3}
$$
$D$ 不随加常数改变。取 $I_l=[2^l,2^{l+1})\cap\mathbb Z$、$Y_l=y_{2^l}$、$W_l=2^l/Y_l^2$，$l\ge0$。若 $m,n\in I_l\cup I_{l+1}$，只在 $Y_l^{-2}\le x\le2Y_l^{-2}$ 积分，分子由 (1) 有正的统一下界，分母至多 $C' 2^l$。后者只须分组后求和 $\sum_{r\ge0}2^r\exp(-c^2 2^{2\gamma r})<\infty$。故每一对的系数至少为 $c' 2^{-l}Y_l^{-2}$。

以 $b_l,v_l$ 表 $a$ 在 $I_l$ 上等权平均和方差。对同组对及相邻组对分别求和，得到
$$
                  D\ge c''\sum_l W_l\,[v_l+(b_l-b_{l+1})^2] .    \tag{4}
$$
而 $W_l/W_i\le C' 2^{-(2\gamma-1)(l-i)}$ 于 $l\ge i$。所以
$$
 \begin{aligned}
   \sqrt{W_l}|b_l-b_0|
      &\le C'\sum_{i<l}2^{-(\gamma-1/2)(l-i)}
                        \sqrt{W_i}|b_{i+1}-b_i|,\\
   \sum_l W_l|b_l-b_0|^2
      &\le C''\sum_i W_i|b_{i+1}-b_i|^2 .
 \end{aligned}
$$
第二式由首式的可和卷积核或逐移位用三角不等式得出。因此
$$
         \sum_n (a_n-d)^2 y_n^{-2}
            \le\sum_n(a_n-b_0)^2 y_n^{-2}
            \le C''' D
$$
由每组内权的固定倍比较和 (4) 得到。将 (3) 用于 $a-d$ 即证 (2)。

## 两条切线的夹角

对任一满足 (1) 的正倒根向量 $\lambda\in\ell^2$，按[热迹稿](heat.md)定义 $T,F$，写 $\mathcal F(\lambda)=F\in L^2(0,\infty)$。只用正数列即可，不要求存在相应的场。由该稿 (2)，$\|\mathcal F(\lambda)\|_2=\|\lambda\|_2$，且 $\mathcal F$ 正齐次。两个正向量间的夹角写作
$$
      \angle(u,v)=\arccos\frac{\langle u,v\rangle}{\|u\|\|v\|}.
$$
若 $\lambda,\mu$ 对应的两列正根满足共同的 (1)，则
$$
 \boxed{\qquad
   \angle(\mathcal F(\lambda),\mathcal F(\mu))
                        \le\rho\,\angle(\lambda,\mu).
 \qquad}                                                             \tag{5}
$$
特别是两枚实际切线只要在固定窗上的标准化一维律不同，就在这一夹角中有严格损失。该结论与哪条切线的首根较大无关。

**证明。** 先取两个原向量为单位向量，$\theta=\angle(\lambda,\mu)\in(0,\pi/2)$。沿单位球的弧
$$
          q(t)=\frac{\sin(\theta-t)}{\sin\theta}\lambda+
                          \frac{\sin t}{\sin\theta}\mu
                     \qquad (0\le t\le\theta)
$$
插值。零夹角时无须插值。正线性组合保留 (1) 的全部常数，且 $\|q'(t)\|_2=1$。在任一内紧段上 $a_n=-q'_n/q_n$ 一致有界，$\sum_n a_n q_n^2=0$。对 $y_n=1/q_n(t)$ 用[热迹稿 (4)](heat.md)的后两式，逐项求导只需上述界。故
$$
       \|\partial_t \mathcal F(q(t))\|_2^2
           =\int_0^\infty |P a|^2\Theta\,dx
           \le\rho^2\|q'(t)\|_2^2=\rho^2 .                         \tag{6}
$$
在内紧段内，逐点对数速度绝对值不超过 $\sup |a_n|$，所以差商可用一个固定二次可积函数上盖，导数及其连续性都在二次空间成立。在两端，由 $q(t)$ 的逐项收敛及 $\ell^2$ 连续性，对每个 $x>0$ 的 $T_{q(t)}(x)$ 都收敛，故严格单调反演给出每个 $c$ 的 $F$ 收敛。再用二次范数均为一获得强收敛，例如对两平方函数用非负密度的一次收敛。因而整条像曲线长至多为 $\rho\theta$。单位球面夹角不超过曲线长，得到 (5)。

## 适用边界

(5) 是从一组根倒数到另一种读数的严格收缩。后者仍可由[热迹稿 (1)](heat.md)无误恢复前者，未给出反向等距性。若能把反演后的读数在原切线族上以不缩小相应距离的方式再实现为普通倒根谱，并保持同一套 (1) 常数，才可迭代压低直径。现无此输入。本稿不能仅靠换一个度量就推出 C。

[count]: ../../20261211-tangent-uniqueness/field/zero.md
[bubble]: ../../20261211-tangent-uniqueness/higher/bootstrap.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
