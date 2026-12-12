# 第三条边的行列式投影相等

这里证明[第三条边](side.md)式 (10) 的三项递推。连同该文的投影化简和矩阵配对，得到对每个正整数 $r$ 成立的结论

$$
 \boxed{\displaystyle
 \sum_{l=0}^{2r}\frac{(-1)^l}{\binom{2r}l}
 \frac{[q_{az}^l q_{bw}^l q_{aw}^{2r-l}q_{bz}^{2r-l}q_{zw}^r] R}{(r!)^{10}}
 =\frac{m_r^8}{\binom{2r}r} .}
$$

$R$ 可取[原始四端响应](wick.md)的任一个，$m_r=\binom r{r/2}$ 在 $r$ 为偶数时取值，奇数时定义为零。这只是一个加权和。以下变量 $z$ 为实积分变量，与端点标签无关。

## 留数表示

令 $i+j=r$，$i,j\ge0$。用[有向树公式](root.md)式 (9) 的 $Q_i$，记

$$
 q_i=\sum_{k=0}^{2r}
 \frac{(-1)^{r+k}}{\binom{2r}k}
 [\lambda^k] Q_i(\lambda;1,1).
$$

置

$$
\begin{aligned}
 h&=s-z,\qquad f(x)=x(1-x),\\
 A&=(p-z)(q-s),\qquad B=(q-z)(p-s),\\
 L&=y(1-y)s-(1-y)pq+z(p-y)(q-y),\\
 D&=f(p)f(q)f(y)h .
\end{aligned}
$$

令 $\mathcal I$ 为对 $p,q,y,h$ 在零处分别取留数后再从 $0$ 到 $1$ 积分 $z$ 的泛函。取留数前把 $s$ 换成 $z+h$。有

$$
 q_i=(-1)^r(2r+1)\mathcal I\left(
 \frac{L^r A^i B^j}{D^{r+1}}
 \right). \tag{1}
$$

**证明。** 由 beta 积分及齐次性，

$$
 q_i=(-1)^r(2r+1)\int_0^1 Q_i(-z;1-z,1-z)\,dz.
$$

用 $p=x/(1+x),q=x'/(1+x')$ 分别代换 $Q_i$ 中提取 $r$ 次的两个变量。原来的两个乘积除以 $(1+x)(1+x')$ 后变成 $p-z,q-z$，附加项除以该因子后是

$$
 R=-z(1-p)(1-q)/u+(1-z)pq/v .
$$

每个提取变量的雅可比和幂合成 $dp/f(p)^{r+1}$ 或 $dq/f(q)^{r+1}$。剩余常数项为

$$
 \operatorname{CT}_{u,v}(1+u+v)^r
 \big[(p-z)(q-z+R)\big]^i
 \big[(q-z)(p-z+R)\big]^j.
$$

将 $v/u=x_0=y/(1-y)$。先提取 $u$ 次数零，再对 $x_0$ 取常数项，等价于令 $u=t(1-y),v=ty$，对 $t$ 取常数项，并对 $y$ 带 $dy/f(y)$ 取留数。确实第一步是整数单项式换元，固定 $x_0$ 时 $u$ 的伸缩不改常数项。此时

$$
 R=\gamma/t,\qquad
 \gamma=\frac{(1-z)pq}{y}-\frac{z(1-p)(1-q)}{1-y}.
$$

按 $t^{-1}$ 的幂逐项计算，对任意多项式 $\phi$ 都有

$$
 \operatorname{CT}_t (1+t)^r\phi(\gamma/t)
 =\operatorname{Res}_{h=0} \frac{(h-\gamma)^r}{h^{r+1}}\phi(-h)\,dh .
$$

这里没有除以可能为零的 $\gamma$。利用 $f(y)(h-\gamma)=L$ 即得 (1)。右端只在各坐标超平面附近取有限阶系数，结果关于 $z$ 为多项式。

## 散度证书

目标是

$$
 j^3 q_{i+1}-i^3 q_{i-1}+
 (j-i)(ij+r/2)q_i=0. \tag{2}
$$

越界项按零处理。引入

$$
 e(p,q)=2pq-ps+pz-p-2qs-sz+2s
$$

及五个系数

$$
\begin{aligned}
 w_p &= i^2Bh+j^2 A(q-2s+z)+ij B(q-s),\\
 w_q &=-i^2 B(p-2s+z)-j^2Ah-ij A(p-s),\\
 w_y &=(i^2B-j^2A)h,\\
 w_z &=-\big(i(p-s)-j(q-s)\big)(iB+jA),\\
 w_h &=i^2 B e(p,q)-j^2 A e(q,p)
       +ij(p-q)(p-s)(q-s)(2z-1).
\end{aligned}
$$

在坐标 $p,q,y,z,h$ 取向量场 $V$，分量为

$$
 V_p=f(p)w_p,\quad V_q=f(q)w_q,\quad
 V_y=f(y)w_y,\quad V_z=f(z)w_z,\quad V_h=h w_h.
$$

在坐标 $p,q,y,z,s$ 中把末分量改为 $V_s=V_z+V_h$，散度不变。记 $V\log P=V(P)/P$，此为有理式记号。所需的两个代数恒等式为

$$
\begin{aligned}
 \operatorname{div}V - V\log(DAB)&=(j^2-i^2)AB,\\
 r V\log(L/D)+ i V\log A+j V\log B
 &=2(j^2 A-i^2 B)(j A+i B).
\end{aligned} \tag{3}
$$

这是有限多项式计算。核对时对 $L,p-z,q-s,q-z,p-s$ 分别将 $V(P)$ 除以 $P$，余式均为零。对 $D$ 直接用 $V\log D=\sum_{x=p,q,y}(1-2x)w_x+w_h$。代入后按 $i,j$ 的二次、三次项分别展开即为 (3)。[projection.py](projection.py) 在七个独立不定元的整数多项式环中逐式复算，无参数采样。

将 (3) 相加并乘上 $L^r A^{i-1} B^{j-1}/D^{r+1}$，得到

$$
 \operatorname{div}\left(
 \frac{L^r A^{i-1} B^{j-1}}{D^{r+1}}V\right)
 =
 \frac{L^r}{D^{r+1}}
 \left(2j^3 A^{i+1}B^{j-1}
 -2i^3 A^{i-1}B^{j+1}
 +(j-i)(2ij+r) A^iB^j\right).
$$

对 $i=0$，$V$ 的每个分量都含 $A$，故左边乘积的 $A^{-1}$ 已约去。$j=0$ 同理由 $B$ 约去。右边的零倍项直接略去。因而两端都不引入额外极点。

对等式施行 $\mathcal I$。在 $p,q,y,h$ 四变量上，导数的留数均为零。固定 $h$ 后，$z$ 分量的留数仍含 $z(1-z)$，两端均为零，不会有移动极点产生的附加项。故左边为零，右边由 (1) 正好给出 (2)。又 $(j-i)(ij+r/2)=2i^3-3ri^2+(r^2-r)i+r^2/2$，完成证明。

复算用 `uv run --with sympy python -B projection.py`。
