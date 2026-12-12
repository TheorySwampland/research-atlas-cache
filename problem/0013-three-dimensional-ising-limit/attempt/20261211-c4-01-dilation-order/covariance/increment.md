# 任意实背景追加小磁化增量

Lacia，`ising-c4-01`。有限图候选。用 ising-c4-09 [有号图相位比较 (1)–(2)](../../20261211-ising-c4-09/signed.md) 和[鬼点相位 (1)](../../20261211-ising-c4-09/ghost.md)。

## 结论

有限铁磁图，$f\ge0$，$F(f)$ 为 $E_0 e^{it\sigma(f)}$ 首个正根的倒数，$f=0$ 时约定为零。$h,a$ 为任意实向量，$|a|\le b$。记
$$
       M_h(z)=E_h e^{i z\sigma(f)},\qquad
       m=E_b\sigma(f),\qquad
       L(z)=\log\frac{M_{h+a}(z)}{M_h(z)},\qquad L(0)=0 .
$$
若 $F(f),m\le1/8$，则
$$
             \boxed{\quad |L(z)|\le\frac{32}3 m |z|
                             \le\frac{64}3 m\qquad (|z|\le2).\quad} \tag{1}
$$
$h,a$ 都不要求与 $f$ 同号或同支撑。还可对实际图用任意有号实键，只要逐键绝对值由比较图上盖，并且 $F(f),m$ 在比较铁磁图上计算。实际读数的 $f$ 也可换成任一逐站绝对值至多 $f$ 的实向量。

## 证明

只写同一铁磁图及非负 $f$。由有号图稿 (1)，在 $|\Re z|F(f)<1$ 的单连通竖带内两函数无零点，故 $L$ 有上式所选的全纯分支。特别地 $L(i y)$ 在整条虚轴上为实数。取 $z=x+i y$，$|x|\le4$。令 $\Phi_x(u)$ 为 $Z(u+i x f)$ 自零虚场起的连续相位，$\phi_{b/2}(t)=\Phi_t(b/2)$，$t\ge0$。按 GKS 和鬼点相位 (1)，
$$
      0\le\phi_{b/2}(|x|)
              \le \frac{|x|E_{b/2}\sigma(f)}{1-x^2 F(f)^2}
              \le \frac{4}3 |x|m\le\frac23<\frac\pi2 .
$$
这一步保证可以使用有号图稿 (2)。将其中的实际增量取 $B=a/2$、中间背景取 $H=h-y f+a/2$、比较增量取 $b/2$，虚窗取 $x f$，比较虚窗取 $|x|f$。因 $\Phi_x(-u)=-\Phi_x(u)$，得
$$
  \begin{aligned}
       |\Im L(z)|
           &=|\Phi_x(h+a-y f)-\Phi_x(h-y f)|\\
           &=|\Phi_x(B+H)+\Phi_x(B-H)|\\
           &\le 2\phi_{b/2}(|x|)\le \tfrac83 |x|m\le\tfrac{32}3m .
  \end{aligned}                                                    \tag{2}
$$
首行从 $i y$ 水平续相位，两份正实归一化不影响相位。故此处为提升后的实数不等式。

在半径四的圆盘内令 $A=32m/3$，$P=A+iL$ 则 $\Re P\ge0$、$P(0)=A$。若 $A>0$，对 $(P-A)/(P+A)$ 用 Schwarz 引理，得 $|L(z)|\le 2A|z|/(4-|z|)$，在半径二内即 (1)。若 $A=0$，由 (2) 得 $L$ 恒零。有号版只须把实际的 $\Phi$ 和 $y f$ 换成有号图及其实际窗的相应项，比较相位仍用原来的 $b/2$ 和 $|x|f$。

## 伸缩和系数

一般可取任意 $r>0$ 使 $r F(f)<1$ 且
$$
              A_r=\frac{2r E_{b/2}\sigma(f)}{1-r^2 F(f)^2}<\pi .
$$
则同一竖带 $|\Re z|\le r$ 有 $|\Im L(z)|\le A_r$。对任一 $y\in\mathbb R$，将 $L$ 换成 $L(i y+z)-L(i y)$，以 $i y$ 为中心可得
$$
   |L(i y+z)-L(i y)|\le \frac{2A_r|z|}{r-|z|},\qquad
   \frac{|L^{(k)}(i y)|}{k!}\le\frac{2 A_r}{r^k}\quad(k\ge1).
$$
第二式由 $A_r+i(L(i y+z)-L(i y))$ 实部非负，在半径小于 $r$ 的圆周取第 $k$ 个 Fourier 系数，实部的常数项为 $A_r$。若有比较余量，通过有限表的自由耗尽和[磁场矩及指数矩收敛](../../20261211-critical-magnetic-path/paper/field.tex)可传递 (1)，分母无零由相位比较 (1) 的模下盖保证。只在同一图或逐键绝对值受控的图之间使用。
