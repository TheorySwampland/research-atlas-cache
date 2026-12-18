# 一份可由中心坐标展开的读数只有一种主变化率

在[扩充极限 (4)–(6)](limit.md)及[速度 (3)](speed.md)的慢支，写 $r_j=|x_j|\sim b j^{-\kappa}$。考虑实序列 $a_j$，要求对每个固定 $A>0$ 有实多项式 $P_A$，使
$$
                      a_j=P_A(x_j)+O_A(j^{-A}).                    \tag{1}
$$
多项式不必预先相容。记 $\delta a_j=a_{j+1}-a_j$。若 $a_j\to0$，则恰有以下两种情形之一。

* 对每个 $A>0$ 都有 $a_j=O_A(j^{-A})$。
* 有一枚实数 $\alpha\ge\kappa$，$a_j$ 最终严格同号，且对每个固定整数 $q\ge1$，
$$
      \boxed{\quad
         \frac{j^q\delta^q a_j}{a_j}\longrightarrow
                (-1)^q \alpha(\alpha+1)\cdots(\alpha+q-1) .\quad}   \tag{2}
$$
此时 $\log|a_j|/\log j\to-\alpha$，$a_{\lfloor\lambda j\rfloor}/a_j\to\lambda^{-\alpha}$ 在正紧倍率段上一致。若 $a_j$ 不绝对可和，必属第二种且 $\kappa\le\alpha\le1$。

## 多项式下盖和商

若第一种情形不成立，沿一列有 $|a_j|\ge c j^{-p}$，取子列固定符号，以正号说明。选 $M$ 使 $\kappa M>p$，取 $A>\kappa M$。对 $P_A(x)-|x|^M$ 的严格正开集用[过线 (6)](limit.md)，可取 $M\ge1$，沿所选列距补集至少为 $c' j^{-p}$。故最终 $a_j\ge r_j^M/2$。这是整条尾上的正幂下盖。

对满足 (1) 的两份序列 $a_j,c_j$ 及任意实 $u$，若 $a_j$ 有上述下盖，则
$$
                    j^u c_j/a_j
$$
在扩充实轴有极限。说明用 (6) 的方式。可将 $j^u$ 换为 $(b/r_j)^{u/\kappa}$，因相对因子趋一。取固定足够大 $l$ 使 $l,l-u/\kappa\ge1$。将
$$
           (r_j^l a_j,\,b^{u/\kappa}r_j^{l-u/\kappa}c_j)
$$
的两份序列按 (1) 取足够高精度代换，误差比第一坐标的下盖小。代换后为一个可定义 Lipschitz 向量函数在 $x_j$ 的值，且有幂下盖。故单位方向存在极限，见[每步速度 (1)](speed.md)的证明。第一坐标最终严格同号，故斜率有扩充实极限。这里不要求这个极限事先有限。

## 取差

(1) 对加法、乘法和任意固定向前移位封闭，移位用[中心多项式 (4)](limit.md)及 $r_{j+1}/r_j\to1$。因而 $j\delta a_j/a_j$ 有扩充实极限。若为正，包括正无穷，则 $|a_j|$ 最终增加。若为负无穷，对每个 $L>0$ 最终有 $|a_{j+1}|\le(1-L/j)|a_j|$，与幂下盖矛盾。故极限为 $-\alpha$，$\alpha$ 有限。取对数求和得
$$
          \log|a_j|=-\alpha\log j+o(\log j),\qquad
    \log |a_{\lfloor\lambda j\rfloor}/a_j|
                   =-\alpha\log\lambda+o(1)
$$
在所述紧段一致。因为 (1) 的常数项为零，有 $a_j=O(j^{-\kappa})$，所以 $\alpha\ge\kappa>0$。

$\delta a_j\sim-\alpha a_j/j$ 仍有幂下盖，且对数除以 $\log j$ 趋于 $-\alpha-1$。对它再用同一证明，极限系数必须为 $\alpha+1$。如此逐次得到 (2)。$\alpha>1$ 时绝对可和。这里未声称 $\alpha=1$ 时必发散。
