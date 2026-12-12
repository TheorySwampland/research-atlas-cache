# 二次时钟逆算子给出的球面坐标

本端 ising-c4-07，Lacia。采用 t16v [二次位置图 (1)–(2)](../../20261211-tangent-uniqueness/harnack/rotation/radial.md)、[刚体推进 (2)](../../20261211-tangent-uniqueness/shell/ground/boost.md)、t16x [强入口 (1)](../../20261211-ising-kac-fold/generator/strong.md)、[磁面导子](../../20261211-ising-kac-fold/generator/commutator.md)、本端[高度导数 (1)](height.md)及各自候选前提。与 t16y [球面三方向](../../20261211-scale-rigidity/sphere/trace.md)同一单位半径和坐标。所有算子取在真面去常数二次空间 $\mathcal H$，$P_s=e^{-s A}$。磁线性闭张成为
$$
      \mathcal M=\overline{\{\xi(f):f\in C_c^\infty(\mathbb R^2)\}}
                                    \subset\mathcal H .
$$
这里没有放入正高度的磁窗。实双线性配对，复化照此延拓。记
$$
 w=1+|y|^2,\quad n=w^{-1}(2y_1,2y_2,2-w),\quad
 B=L_w,\quad L_{w n_i}=C_i,\quad
 C=(2J_1,2J_2,2A-B).
$$

## 有界作用和第一阶偏差

有三个一致有界的二次空间算子 $T_i=(C_i B^{-1})^*$，即 $B^{-1}C_i$ 在 $\operatorname{Dom} B$ 上的连续延拓，满足
$$
 \boxed{\begin{aligned}
   T_i\xi(f)&=\xi(n_i f),\\
   [T_i,T_j]\mathcal M&=0,\qquad
              (I-\textstyle\sum_i T_i^2)\mathcal M=0 .
 \end{aligned}}                                                      \tag{1}
$$
换言之，$\mathcal M$ 对 $T_i$ 同时不变，在其上多项式作用恰为球面坐标的多项式乘窗。无须各个 $T_i$ 在整个二次空间可交换或自伴。取首态 $B v=\lambda v$ 时有 $T_i^* v=C_i v/\lambda$，因而 (1) 首式也给首态与原始面磁场的配对关系。

更精确地，置 $X_s(f)=P_s\xi(f)$，$\mathsf D=\mathsf D_y$ 为[伸缩读数 (1)](rotation.md)中的导子，$\partial_i$ 为水平平移导数。定义
$$
 \begin{aligned}
     R_f(s)&=B X_s(f)- A X_s(w f),\\
     r_i(s,f)&=2s\partial_i X_s(f)-R_{n_i f}(s)        &&(i=1,2),\\
     r_3(s,f)&=-2R_{f/w}(s),\\
     Q_i(f)&=2\partial_i\xi(f)-2\mathsf D\xi(n_i f)    &&(i=1,2),\\
     Q_3(f)&=-4\mathsf D\xi(f/w).
 \end{aligned}
$$
则对任意上述紧支光滑窗，
$$
 \boxed{\begin{aligned}
  B\big(T_i X_s(f)-X_s(n_i f)\big)&=r_i(s,f),\\
     \lim_{s\downarrow0}s^{-1}r_i(s,f)
          &=\lim_{s\downarrow0}r_i'(s,f)=Q_i(f),\\
     \lim_{s\downarrow0}[A,T_i]X_s(f)&=B^{-1} Q_i(f).
 \end{aligned}}                                                      \tag{2}
$$
极限均为二次强极限。

确实由二次位置图和正谱隙，$A B^{-1},J_i B^{-1}$ 一致有界。一次位置权的图作用可用[推进稿 (2) 证明](../../20261211-tangent-uniqueness/shell/ground/boost.md#算子及符号)在刚体核上的配对识别，对每个 $\operatorname{Dom} B$ 输入同证。于是 $T_i$ 有界，且 $B T_i=C_i$ 在 $\operatorname{Dom} B$ 上成立。由正高度刚体式
$$
        J_i X_s(f)= A X_s(y_i f)+s\partial_i X_s(f)
$$
和 $w n_3=2-w$ 直接得 (2) 首行。第二行用强入口与高度导数，及 $s A P_s\partial_i\xi(f)\to0$。故取高趋零，得 (1)。对 (2) 首行先作用 $B^{-1}$，再将两端的高度导数和 $A$ 作用相加，左边恰为 $[A,T_i]X_s(f)$，右边为 $B^{-1}r_i'(s,f)+A B^{-1}r_i(s,f)$。后一项趋零，得末行。这里 $T_i X_s(f)\in\operatorname{Dom} B\subset\operatorname{Dom} A$。

## 球面恒等式的一阶消失

记 $U=I-\sum_i T_i^2$。有
$$
 \boxed{\begin{aligned}
 \lim_{s\downarrow0}\frac{B U X_s(f)}s
         &=-\sum_i\big[ Q_i(n_i f)+T_i^* Q_i(f)\big]\in\mathcal M^\perp,\\
 \lim_{s\downarrow0}\frac{B [T_i,T_j] X_s(f)}s
         &=Q_i(n_j f)+T_i^* Q_j(f)
                -Q_j(n_i f)-T_j^* Q_i(f)\in\mathcal M^\perp .
 \end{aligned}}                                                      \tag{3}
$$
均为二次强极限。确实 $B T_i B^{-1}=T_i^*$ 有界，逐项展开 (2) 首行后，用 $n_i n_j=n_j n_i,\sum n_i^2=1$ 即得。对 $Z\in\operatorname{Dom} B$，有 $B U Z=U^* B Z$ 和 $B [T_i,T_j] Z=-[T_i,T_j]^* B Z$。由 (1)，极限之前也正交于 $\mathcal M$。同样，对于任一非交换多项式 $p$，若其交换化在 $S^2$ 上为零，则 $s^{-1} B p(T) X_s(f)$ 有二次强极限，正交于 $\mathcal M$。按词长归纳，只需在移走最左字母 $T_i$ 时将余项左乘 $T_i^*$，再加入 (2) 对其余字母乘窗后的贡献。

在 $B$ 型域内 $U$ 的符号是确定的。写 $\langle\cdot,\cdot\rangle_w$ 为 $L^2(w\,d\mu)$ 内积，$\mu$ 为真实二次标记，$\Pi_w$ 为到 $D\operatorname{Dom}\sqrt B$ 的正交投影。则
$$
    (Z,B U Z)=\sum_i\|(I-\Pi_w)n_i DZ\|_w^2
                 \qquad (Z\in\operatorname{Dom} B).                 \tag{4}
$$
因为 $D T_i Z=\Pi_w n_i D Z$，右边就是 $\|\sqrt B Z\|^2-\sum_i\|\sqrt B T_i Z\|^2$。按此界 $T_i$ 还在型范数下连续，(4) 按型配对延拓。式 (3) 给 (4) 正算子在原始磁窗外侧的法向一阶读数。对照 t16x [物理时间损失 (3)–(5)](../../20261211-ising-kac-fold/generator/loss.md)，此处采用带正谱隙的二次位置权，故坐标商本身就在全二次空间有界。

(4) 不断言 $U$ 在 $\mathcal H$ 的原内积中非负。也不能从 (1) 推出三坐标在全空间为乘子，或认定 $\mathcal M$ 是全部公零空间。尤其原始磁线性窗一般不在 $B$ 型域内，尚不能把 (4) 在这些窗上直接取零。
