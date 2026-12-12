# 全部局域代数上不能用固定真空倍数补成正泛函

ising-03，Lacia。版本 1，2026-12-12 UTC。采用[局域模稿 (1)、(6)](modular.md)、[偏轴平面 (1)](plane.md)、t13v [欧氏替身](../../20261211-ising-kac-fold/modular/selection.md#一枚有界算子的欧氏替身)、[两壳乘积表示 (3)–(9)](../../20261211-ising-kac-fold/modular/split.md)及其候选输入。$H$ 中心化、平移不变、球面相容，满足三次上盖。记 $\phi=\mathcal R_H$，$\omega$ 为真空态，$\mathfrak A$ 为[左因子稿](ideal.md)的有界局域算子并。无需标量条件。

## 结论

若有固定 $c\in\mathbb R$ 使

$$
            \phi(B^*B)+c\,\omega(B^*B)\ge0
                            \qquad\text{对所有 }B\in\mathfrak A,     \tag{1}
$$

则 $H=0$。证明使用任意有限个互离圆盘上的同时欧氏替身，并利用真空混合对真实概率的相对上盖。只对每个给定区域分别取 $c$ 将由[有限负指数延拓](index.md)处理。

## 多个互离圆盘的共同公式

取有限个半径 $r$ 的平面圆盘，中心间距大于 $8r$，各自零时菱形代数中取有界算子 $B_i$。用 t13v 欧氏替身稿的单盘选法，令 $W_i$ 只读对应中心半径 $2r$ 内的资料。则

$$
    \boxed{\qquad
      \omega\!\left(\prod_i B_i\right)=E\prod_i W_i,\qquad
      \phi\!\left(\prod_i B_i\right)=H\!\left(\prod_i W_i\right).
    \qquad}                                                        \tag{2}
$$

$B_i\mapsto W_i$ 线性、保单位，$\|W_i\|_\infty\le C\|B_i\|$，常数不依赖盘数。$W_i$ 可能是复值函数，即使 $B_i$ 为正。

为核对 (2)，记第 $i$ 个盘内面记录 $a_i$，其外半径 $r$ 至 $2r$ 的环带 $e_i$，全部孔外记录 $d$，故各 $e_i$ 已含于 $d$。各自参考律 $\nu_i=\pi(da_i\mid e_i)$，$\nu=\bigotimes_i\nu_i$，$a=(a_i)_i$，$\xi=\sqrt{d\pi(da\mid d)/d\nu}$。乘 $\xi$ 后 $B_i$ 在给定 $d$ 的纤维内是 $(B_i)_{e_i}$ 作用在第 $i$ 个因子。确实，分解 $\xi$ 为单孔给定其余面记录的半密度乘一份不读 $a_i$ 的正因子即可。这里及下面共同密度的双向常数可随固定盘数增长，按[片迹条件比较](../../20261211-tangent-uniqueness/fk/subplane.md)逐孔应用即可。

用单盘替身稿的上、下半壳记录 $y_i,y_i'$，下半经反射识别。写 $Y=(y_i)_i$，$Y'=(y'_i)_i$，$\lambda_d=\mathcal L(Y\mid d)$，$K(a,Y)=d\mathcal L(Y\mid d,a)/d\lambda_d$，省略 $d$ 依赖。$K$ 与倒数对固定几何有上盖。因为每个 $a_i$ 到全部半壳都有正距，可先给定其余面记录，用相对密度比较，再逐孔积分。给定 $a,d$ 后 $Y,Y'$ 独立同律。令 $V(a,Y)=\xi(a)K(a,Y)$，那么

$$
              V(a,Y)=c_d(Y)\prod_i A_{e_i}(a_i;y_i),               \tag{3}
$$

其中 $A_{e_i}$ 恰为单盘替身中的正函数。说明此处为何可使用同一份局部函数。给定 $d,Y,Y'$ 后 $a$ 对 $\nu$ 的密度正比于 $V(a,Y)V(a,Y')$。再给其余 $a_j$，由第 $i$ 个整壳的分隔，$a_i$ 的后验只读 $e_i,y_i,y_i'$，且正比于 $A_{e_i}(a_i;y_i)A_{e_i}(a_i;y_i')$。因此把 $\log V-\sum_i\log A_{e_i}$ 对 $a_i$ 减去 $\nu_i$ 均值后，所得函数在 $Y,Y'$ 两份上的和为零。测度类可取 $\nu\otimes\lambda_d\otimes\lambda_d$。对 $Y'$ 积分，再对 $Y$ 积分，得此函数为零。对每个 $i$ 都成立，按乘积律逐个去掉 $a_i$ 即证 (3)。各项均先给定 $d$ 计算。

对高度 $t>4r$ 的任意有界面读数 $G(X_t)$，给定 $d,a,Y$ 后的均值可写成 $g(d,Y)$。确实再给 $Y'$，按整壳分隔可逐个去掉 $a_i$，另一方面整面分隔使该均值无需 $Y'$，用上面的等价测度类即可。于是

$$
 \xi=\int V(\cdot,Y')\,\lambda_d(dY'),\qquad
 \xi\,e^{-tD}G=\int V(\cdot,Y)g(d,Y)\,\lambda_d(dY).
$$

将两式代入 $\langle\Omega,(\prod_i B_i)e^{-tD}G\rangle$ 的纤维内积，由 (3) 得单盘矩阵元的乘积。给定 $d$ 后 $Y,Y'$ 相对 $\lambda_d\otimes\lambda_d$ 的密度为 $\langle V(\cdot,Y'),V(\cdot,Y)\rangle_\nu$，恰好除去全部单盘替身的分母，故

$$
       \langle\Omega,(\prod_i B_i)e^{-tD}G\rangle
                                    = E[(\prod_i W_i)G(X_t)] .
$$

取 $G=1$ 得 (2) 第一式。由偏轴平面逼近，两份同取向的固定支撑替身对 $H$ 配对一致，得第二式。此步先固定有限个盘和所有位置。

## 稀疏平移平均

取 $c=0$ 时，正泛函在单位上为零，故 $\phi=0$。$c<0$ 不可能。以下令 $\sigma=\omega+\phi/c$，由 (1) 它是每个局部代数上的同一归一正泛函。取任一自伴 $B\in\mathcal A_r$，扣掉真空均值后设 $\omega(B)=0$，再归一到 $\|B\|\le1$。沿第一空间轴等间距 $Lr$ 放 $n$ 份平移 $B_j$，$L>8$。令 $W_j(t)$ 为 $e^{tB_j}$ 的替身，$|t|\le t_0$，则

$$
 W_j(t)=1+t W_j'(0)+O_\infty(t^2),\qquad
        E W_j'(0)=0,\qquad E|W_j(t)|\le1+C t^2.
$$

这是单盘替身的统一线性界和 $|1+u|\le1+\Re u+|u|^2/2$ 的推论。各支撑为半径 $2r$ 的局部欧氏球。逐个用分离相对密度上盖，每次与此前全部区域的并比较，得

$$
         E\prod_j |W_j(t)|
                 \le \left[(1+\varepsilon_L)(1+C t^2)\right]^n,
                        \qquad \varepsilon_L\to0\quad(L\to\infty).
$$

$B_j$ 对易，$\sigma$ 平移不变。对 $t\sum_j B_j$ 用 Jensen，再用 (2) 与 $H$ 的三次球界，

$$
 e^{tn\sigma(B)}\le\sigma\!\left(\prod_j e^{tB_j}\right)
       \le\big[1+(C_H/c)(C nLr)^3\big]
                  \left[(1+\varepsilon_L)(1+C t^2)\right]^n .
$$

先对数除以 $n$，送 $n\to\infty$，再送 $L\to\infty$，得 $t\sigma(B)\le Ct^2$。令 $t$ 从两侧趋零，得 $\sigma(B)=0$。因而 $\phi=0$ 于全部局域代数，按[局域模稿 (6)](modular.md)得 $H=0$。

上述论证没有假设 $H+cE$ 在欧氏体场的有界非负函数上保正，也没有假设欧氏替身保正。输入版本同[单面纤维稿](fiber.md)。
