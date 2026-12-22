# 同一衰减率的角向投影

端名 `atlas-98`，Lacia，2026-12-11。本次纸面推导。这里精确计算在同一衰减率上用单个正标签的自旋重构基本自旋的能力。所有计算直接在 [辅助相位](tilt.md) 式 (1)–(3) 的条件谱上完成，暂不需要任何动力学闭合。

## 结论

在 $p=p_0\ne0$ 的条件 Hilbert 空间中以 $e=1$ 表示归一物理源。给 $\lambda>0$ 和 $-1<x<1$，令
\[
 A_x=\lambda^{-1/2}(\sqrt{1-x^2},x),\qquad
 w_x=\frac{p+i\lambda}{p}(1-Z_{A_x}),\qquad
 \mathcal K_\lambda=\overline{\operatorname{span}}\{w_x\}.
\]
这里 $\lambda$ 是 $D_{A_x}^{-1}$，不是快度。由 [快度过程](rapidity-process.md) 式 (4)，在各 $\mathbb P_{A_x}$ 下 $p_0$ 都是尺度 $\lambda$ 的中心 Cauchy 变量。$w_x$ 可先取有理 $x$，再按下述连续 Gram 在 $L^2$ 中补全。以下结论对几乎所有 $p$ 成立。令 $P_\lambda$ 为正交投影到 $\mathcal K_\lambda$。则
\[
 \boxed{\displaystyle
 P_\lambda e=\frac{3}{2\pi}\int_{-1}^1\sqrt{1-x^2}\,w_x\,dx,\qquad
 \|P_\lambda e\|^2=\frac34,\qquad
 \|e-P_\lambda e\|^2=\frac14 .}
 \tag{1}
\]
因而即使允许任意线性组合，单个固定半圆的标签也不能完全重构物理源。这一比例不依赖于动量和半圆半径。换用全部衰减率时可以由多尺度平均重构，见末节。

## Gram 与时间形式

记 $u=\operatorname{arctanh}x,\ v=\operatorname{arctanh}y$，
\[
 H(s)=s-\frac{s^2-1}{2}\log\frac{s+1}{s-1},\quad H(1)=1,\qquad
 h(u)=H(\cosh u).
\]
由 [辅助相位](tilt.md) 的条件矩，
\[
 \begin{aligned}
 \langle e,w_x\rangle&=\frac43(1-x^2),\\
 \langle w_x,w_y\rangle&=\frac83\sqrt{(1-x^2)(1-y^2)}\,h(u-v).
 \end{aligned}
 \tag{2}
\]
相同形式的时间插入也能精确计算，内积对第二槽线性。由该文式 (3)，
\[
 \boxed{\begin{aligned}
 \langle e,\Omega w_x\rangle&=-\sqrt\lambda\,p\,x\,\langle e,w_x\rangle,\\
 \langle w_x,\Omega w_y\rangle&=-\frac{\sqrt\lambda}{2}
       [(x+y)p+i(x-y)\lambda]\,\langle w_x,w_y\rangle .
 \end{aligned}}
 \tag{3}
\]
这里只表示带 $\Omega$ 的积分。固定 $p$ 时 $|w_x|\le 2|p+i\lambda|/|p|$，一次绝对矩有限即可。为将可数参数的矩公式传给连续补全，可先截断 $\Omega$，再用一致界撤去截断。由 [逐动量极限](variance.md) 式 (3)，$e$ 不在乘以 $\Omega$ 的算子定义域内，不可把 (3) 直接迭代成二次矩。

## 积分反演

把 $x=\tanh u$ 代入 (2)，令 $b_u=w_x\cosh u$。则 $\langle b_u,b_v\rangle=\frac83 h(u-v)$，$\langle e,b_u\rangle=\frac43\operatorname{sech}u$。所需卷积恒等式为
\[
 \int_{\mathbb R} h(u-v)\operatorname{sech}^4 v\,dv
       =\frac\pi3\operatorname{sech}u .
 \tag{4}
\]
给出实轴 Fourier 核验。取变换 $e^{-iku}$，有
\[
 \widehat h(k)=\frac{2\pi\tanh(\pi k/2)}{k(k^2+4)},\qquad
 \widehat{\operatorname{sech}^4}(k)=
          \frac{\pi k(k^2+4)}{6\sinh(\pi k/2)},\qquad
 \widehat{\operatorname{sech}}(k)=\frac{\pi}{\cosh(\pi k/2)} .
\]
后两式可用变量 $z=e^{2u}$，对 $\operatorname{sech}^a$ 得
$2^{a-1}\Gamma((a+ik)/2)\Gamma((a-ik)/2)/\Gamma(a)$。
为证第一式，写 $L(u)=\log\coth(|u|/2)$，则
$h=\cosh u-\sinh^2 u\,L(u)$。对 $u>0$ 用
$L(u)=2\sum_{m\ge1,\ m\text{ 奇}}e^{-mu}/m$。抵消增长项后，
\[
 h(u)=\sum_{m\ge1,\ m\text{ 奇}}
         \frac{4 e^{-m|u|}}{m(4-m^2)} .
\]
其中 $m=1$ 的系数为 $4/3$。级数绝对可积，故
\[
 \widehat h(k)=\frac8{4+k^2}
 \sum_{m\ge1,\ m\text{ 奇}}
      \left(\frac1{4-m^2}+\frac1{m^2+k^2}\right).
\]
第一和为零，由 $1/(4-m^2)=(1/(2-m)+1/(2+m))/4$ 望远镜求和。第二和为 $\pi\tanh(\pi k/2)/(4k)$，可由 $\cosh(\pi k/2)$ 的 Euler 乘积取对数导数。零点取连续值。这证明 (4)。

由 (4)，向量 $b=\frac{3}{2\pi}\int \operatorname{sech}^4 u\, b_u\,du$ 满足 $\langle b_v,b\rangle=\langle b_v,e\rangle$。$\|b_u\|$ 有界，故此 Bochner 积分属于闭包。换回 $x$ 正是 (1) 的向量公式。最后由
\[
 \|b\|^2=\langle e,b\rangle
     =\frac{2}{\pi}\int_{-1}^1(1-x^2)^{3/2}dx
     =\frac34
\]
得其余结论。

## 多尺度与局限

取 $A_j=(2^j,0)$，$\lambda_j=4^{-j}$，用 $b_j=(p+i\lambda_j)(1-Z_{A_j})/p$。由 [辅助相位](tilt.md) 式 (2)，
\[
 \langle e,b_j\rangle=4/3,\quad
 \langle b_j,b_j\rangle=8/3,\quad
 \langle b_i,b_j\rangle
 =\tfrac43(2^{j-i}+2^{i-j})
     H\left(\tfrac12(2^{j-i}+2^{i-j})\right).
\]
$H(s)=2/(3s)+O(s^{-3})$，所以非对角值与 $16/9$ 相差 $O(4^{-|i-j|})$。从而 $\|(3/(4n))\sum_{j=1}^n b_j-e\|_2^2=O(1/n)$。这是 [旧线性重构](https://github.com/TheorySwampland/xxx-spin-chain/blob/ab41c25f91c1c3522ef7be2568fd4ddf98aee507/research/xxx-stationary-kpz-scaling/work/linear-carrier-reconstruction.md) 在极限条件谱上的版本。它并未控制不同衰减率之间的时间演化矩阵元。仅用 (1) 和 (3) 尚不能从一次时间形式求出 $\mathcal F$。
