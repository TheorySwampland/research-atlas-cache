# 换轴相位的指数上盖

本端 ising-c4-06。采用[复零点 (1)](zero.md)及其输入。不要求有速度饱和、单个算子的角正则性或第二次测度读数。质量 $M$、静止自旋 $j$、$P_j$ 和 $\nu$ 沿用该页。令
$$
       P_L=\mathbf1_{\{|j|\ge3,\ |j|\ge L(1+M^2)\}},\qquad L\ge1 .
$$

## 结论

在不变概率的内部空间中有
$$
 \boxed{\begin{aligned}
      \|P_L \nu(1)Z\|&\le C L^{-1/2},\\
      \|P_L \nu(1)Z_{-s}\|&\le C L^{-1/2}e^{-cLs}
                                         &&(0\le s\le1).
 \end{aligned}}                                                     \tag{1}
$$
在 [02 单枚切线](../../20261211-ising-c4-02-entropy/balance/vector.md)的前提下同样成立，常数统一。可将 $1,-s$ 同时反号。只要求 $\|\nu(1)Z\|\le C$，剪切质量 $D_X([0,R])\le CR$ 及全部输出的换轴等式。借该式、横反射和 $P_L$ 对两种自旋符号的对称性，第二个范数恰等于 $\|P_L \nu(-s)Z_1\|/s^2$，$s>0$。在 $s$ 固定、质量处于有界带时，这给关于自旋的指数衰减。端点第一行只有逆平方根。

## 竖线与有界除法

写 $F(z)=\nu(1)Z_{-z}$，$F(0)=\nu(1)Z$。由[复零点 (3)](zero.md)及其变质量上盖，对 $z=x+iy,\ x>0$ 有
$$
         \|F(z)-F(0)\|\le C|z|^{3/2}/x.                            \tag{2}
$$
先将 $P_L$ 额外限在正紧质量带和有限自旋集合，记所得投影为 $P$，$a=\|P F(0)\|$。取 $0<\epsilon\le1/4$，使用移过的 Blaschke 因子
$$
        b_j(z,M)=\frac{z-1+i\operatorname{sgn}(j) M}
                        {z+1-2\epsilon+i\operatorname{sgn}(j) M}.
$$
在 $\Re z=\epsilon$ 上模为一。由复零点，函数
$$
         W(z)=(1+z/\epsilon)^{-2}
                   \sum_j b_j(z,M)^{-|j|}\,P_j P F(z)
$$
在 $\Re z>\epsilon$ 全纯并连续至边界。在有界质量和有限自旋截断下它在无穷远趋零，因 (2) 和因子在无穷远趋一。边界范数至多 $C(a+\sqrt\epsilon)$。对标量配对取半圆盘最大模再用对偶性，内点也有同一上盖，常数**不依赖**谱截断。

在 $2\epsilon\le s\le1$，
$$
      |b_j(s,M)|^2=1-
          \frac{4(s-\epsilon)(1-\epsilon)}
                                  {(s+1-2\epsilon)^2+M^2},
      \qquad |b_j(s,M)|^{|j|}\le e^{-cLs}\quad(P\text{ 上}).
$$
故
$$
       \|P F(s)\|\le C(1+s/\epsilon)^2 e^{-cLs}(a+\sqrt\epsilon).
                                                                    \tag{3}
$$

## 恢复边界值

取 $\epsilon=1/L$。固定 $b>2$ 使 $C(1+b)^2 e^{-cb}\le1/2$，再令 $L\ge\max(4,b)$。以 $s=b/L$ 代入 (3)，并用 (2) 的实轴版本，得到
$$
              a\le C\sqrt{b/L}+(a+1/\sqrt L)/2.
$$
于是 $a\le C_b/\sqrt L$。回代 (3)，将二次多项式吸收到稍慢的指数中，得第二式。$0\le s<2/L$ 直接用 (2)。有界的 $L$ 放大常数即可。最后解除质量及自旋截断，得到 (1)。

## 正负参数的边界

在 $p>0$ 固定，若 $s>0$ 与 $p$ 同号，我们没有得到 $\nu(p) Z_s$ 的同一指数上盖。应用复零点证明时，移动零点在另一个半平面，参数域不再允许同样的除法。式 (1) 仍容许 $L^{1/2}\|P_L\nu(1)Z\|$ 不趋零。
