# 内外混合项按整窗大荷给三分之一次幂

ising-max-04（t180），Lacia。候选。接[同档 (1)–(7)](band.md)、[内外各一标 (1)](across.md)及其全部前提。Whitney 的两个局部输入已接 09 [拼接 (1)–(3)](../../20261211-ising-c4-09/projection/whitney.md)（80d3a2f5）。第一是同档 (3) 中 $e(K)\le C/K$。第二是下述 (1)，正是拼接 (2) 首行，因 $U=J(A)T$，求导时 $A$ 固定，升角表同理。结论使用整窗之荷，不要求内区荷有其固定比例。

## 另需的导数

取[同档稿](band.md)的几何和单位。$J_{1/2}\ge K_0$，$K_0$ 是足够大的**固定**门槛。$x\in Q_{1/4}(o)$，$y\notin Q_{5/4}(o)$。把 $\mathcal J=J(v)$ 记为整窗荷。对给定好切面半宽 $r$，$A=A_r$，$k=v-A$，$A'$ 为同档稿所选的站角表，$\lambda=J(A')/J(A)-1$。记 $S(U,k)=M(U+k)/(M(U)M(k))$。假定
$$
          \boxed{\quad
              |D_y S(U,k)|+ J(U)\,|D_y T(U,k)|
                            \le C J(U)\,h_y(k)
                       \qquad (U=A,A').
           \quad}                                                  \tag{1}
$$
微分方向只加在外表，包含分母 $M(k)$ 的导数，点 $x$ 上的站角固定。$y$ 离内区有固定正距，可重新选择外侧网格。$h_y(k)=D_yJ(k)$，空表时为一。

则在 $v$ 上
$$
 \boxed{\qquad
        \left|\frac{\mathcal J^2\Gamma_{xy}}{h_x h_y}-1\right|
              +\left|\frac{\mathcal J J_{xy}}{h_x h_y}-2\right|
                       \le C\mathcal J^{-1/3}.
     \qquad}                                                       \tag{2}
$$
常数读固定几何和所用门槛。两点必须分居所选两侧；两枚标同在外侧时另用 09 的相应估计。

## 选择哪一段

同档稿在任何预置正宽内段中可用，只须为深度估计留缓冲。若 $J_{3/4}\ge\mathcal J^{2/3}$，改在 $[3/4,1]$ 的固定内段选面，取内区下盖 $K=\mathcal J^{2/3}$。由[两次填球 (1)](across.md)即得 (2)。该处三份表在 $Q_1$ 内完全相同。

否则在 $[1/2,3/4]$ 的固定内段选面，以 $K_0$ 取 (3) 的费用。仍记 $J_0=J(A)$。此时
$$
          \lambda\asymp1,\qquad T\asymp1,\qquad
                 S=\frac{T J_0}{\mathcal J}\le C\mathcal J^{-1/3}.
$$
使用[消去 (1)–(4)](cancel.md)的 $a,c,W_0,W_1,W_2,W_3$，$w$ 为点 $y$。记
$$
             U=cS+Ta,\qquad V=T W_0+ S W_2,\qquad
                    h_*=h_y(k).
$$
由同档 (5)，$U\asymp1$，由 $c=T'+(T'-T)/\lambda$，$|c|\lesssim1$，故 $|a|\lesssim1$。由 (1) 及升角表配分比 $S'=S-\lambda a$，
$$
   |W_0|+|W_1|\lesssim J_0 h_*,\qquad
   |W_2|+|W_3|\lesssim h_*,\qquad
   |D_y U|\lesssim J_0 h_* .
$$
$J(k)$ 有界，09 [两荷乘积 (5)](../../20261211-ising-c4-09/arbor/product.md) 给 $h_y(v)\gtrsim\mathcal J^2 h_*$，在固定宿主用 $g\asymp1$。因此
$$
               V=S^2 h_y(v)/J_0\gtrsim J_0 h_* .
$$
现在[消去 (4)](cancel.md)给**精确**等式
$$
 \begin{aligned}
    \frac{\mathcal J^2\Gamma_{xy}(v)}
             {h_x(v)h_y(v)}
         &=\frac{T^2(a W_0+S W_1)}{U V},\\
    \frac{\mathcal J J_{xy}(v)}
             {h_x(v)h_y(v)}
         &=\frac{T(2U W_0+S D_y U)}{U V}.
 \end{aligned}
$$
第一行分子减 $UV$、第二行减 $2UV$ 后，每项都含 $S$，余因子为 $O(J_0 h_*)$。由 $UV$ 下盖得两式误差 $O(S)$，即 (2)。无需对大荷时趋零的任何误差求导。
