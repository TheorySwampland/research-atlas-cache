# 共同光荷的两种速度偏差等价

Lacia，ising-12。取任一实际三维单位键最近邻临界零场无限自由态磁切线，增广网，去真空。采用 02 [推进速度 (1)–(3)](../20261211-ising-c4-02-entropy/front/velocity.md)、t16y [联合限制 (1)–(2)](../20261211-scale-rigidity/sphere/velocity.md)及 t16x [推进和静止自旋 (2)](../20261211-ising-kac-fold/mellin/boost.md)的候选结论。$D$ 为两维推进速度，$(V_0,\mathbf V)$ 为能量动量二次项，均与 $P$ 及彼此强对易。本端与 t16x 独立得到 Hankel 梯度中保留自旋的加强，用 t16x 稿作依据。以下只对联合谱做代数运算。

## 定向比较

令 $v=4\mathbf V,\ u=4V_0,\ m=4\sqrt{V_0^2-|\mathbf V|^2}$，$x=|D|$。任一空间单位向量 $n$，记 $D_n=n\cdot D,\ V_n=n\cdot\mathbf V$。则
$$
 \boxed{\quad
         \tfrac12(1-D_n)\le 1-4V_n\le5(1-D_n),\qquad
         |D-v|\le 1-u\le \tfrac52(1-x^2),\quad
         m\le 2(1-x^2).
          \quad}                                                    \tag{1}
$$
所以关于任意正向量泛函、任意参数下共同酉搬运后的非负积分，两种定向偏差同时可积或同时不可积。特别 $D_n=1$ 与 $V_n=1/4$ 的谱空间相同，在该空间 $4V_0=1,\ D=4\mathbf V=n$。

写 $a=\sqrt{u+m}, b=\sqrt{u-m}$，$|v|=ab$。上游给 $0\le b\le a\le1$，$x\le a$，
$$
 \begin{aligned}
       |D-v|^2&\le (1-a^2)(1-b^2)=(1-u)^2-m^2,\\
       (b-a x)^2+2(x|v|-D\cdot v)
                &\le (1-a^2)(1-x^2),\\
       x^2+|v\times D|^2/m^2&\le a^2 .
 \end{aligned}                                                       \tag{2}
$$
首两式各由 $2(u-D\cdot v)\le1-x^2$ 配方，末式在 $m=0$ 解释为 $v\times D=0$ 且 $x\le a$。特别 $b\ge ax-\sqrt{(1-a^2)(1-x^2)}\ge2x^2-1$，这一步与 t16x 同想。故 $1-b^2\le4(1-x^2)$，而 $1-a^2\le1-x^2$。代入首式得 $|D-v|\le2(1-x^2)$，也有 $|D-v|\le1-u\le1-v\cdot n$。利用 $1-x^2\le2(1-D_n)$，两次三角不等式给定向界。$1-u$ 与 $m$ 的界直接用两平方的和差。

## 界的范围

仅在以上联合谱约束下，(1) 两个定向常数均不能改进。取 $D=x n,\ a=x,\ b=2x^2-1,\ v=ab n$，$x\in(1/\sqrt2,1)$，则上侧比值为 $2x^2+2x+1$，趋五。取 $a=b\in(1/\sqrt2,1)$，$v=a^2 n,\ D=(2a^2-1)n$，比值为 $1/2$。两者均令 $u=(a^2+b^2)/2$。这些是数值不等式允许的谱点，未构造满足全部物理前提的反例。仍须用其它条件排除 $x<1$。
