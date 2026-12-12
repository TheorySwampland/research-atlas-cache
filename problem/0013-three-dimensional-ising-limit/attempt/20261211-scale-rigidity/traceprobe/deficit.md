# 未加热磁点的平方损失与大质量上盖

取[磁点两岸 (1)–(6)](column.md)的实际切线、符号与候选输入。另沿用 02 [两参数压缩 (1)–(3)][kernel]的 $J(w,z)=U(w)^*U(z)$ 记号。本页的 $P_z$ 专指实轴上的 Poisson 概率密度，
$$
                  P_z(t)=\frac{y}{\pi|t-z|^2},\qquad z=x+iy,\quad y>0 .
$$

## 普通向量

$\Phi$ 自身不在普通二次空间中。先用有限角、质量正紧带的 $f$ 定义
$$
         \langle f,D_z\rangle=
                  \langle f,\Phi\rangle-\langle U(z)f,A(z)\rangle .
$$
则 $D_z$ 是普通输入向量，且
$$
 \boxed{\qquad
          D_z=U(z)^*\int_{\mathbb R} P_z(t)Y(t)\,dt,
            \qquad \|D_z\|\le C h(|z|^2).
        \qquad}                                                      \tag{1}
$$
确实由[两岸稿 (5)–(6)](column.md)，在输出中取差 $W(\bar z)-W(z)$ 就得到 Poisson 积分。实轴按 $|t|\le2|z|$ 与其余部分分开，后者用 $P_z(t)\le C y/t^2$ 及 $h$ 的滑动上幂。

大质量端有更严的界
$$
  \boxed{\qquad
        \|\mathbf1_{M\ge L}D_z\|
               \le C\, y\big(1+\log(|z|/y)\big) h(L)/\sqrt L,
                                      \qquad L\ge4|z|^2 .
          \qquad}                                                  \tag{2}
$$
证明。对支在 $[D,2D]$ 的 $f$，$D\ge4|z|^2$，用
$$
            U(z)f=(H_0(z)-z^2)U(z) M^{-1}f
$$
与 $Y(t)$ 配对。沿用[两岸稿 (2)–(3)](column.md)，并用一次型的齐次极化上盖，即其中两个 $\mathcal V$ 范数可以各用 $\|\sqrt{H_0(0)}\,\cdot\|$，由判别式和对角权优化。于是有
$$
       \|\mathbf1_{[D,2D]}(M)U(z)^*Y(t)\|
            \le C h(t^2)\min\{1,(|z|+|t|)/\sqrt D\}.               \tag{3}
$$
在 $|t|\le\sqrt D$ 处可改用如下差式。
$$
     \|\mathbf1_{[D,2D]}(M)U(z)^*Y(t)\|
                         \le C h(t^2)\frac{|z-t|}{\sqrt D}.
                                                                    \tag{4}
$$
事实上令 $T=H_0(t)$，记 $P=\mathbf1_{T\le t^2}$，$Q=\mathbf1_{D\le M\le 2D}$，$Z=P U(z)Q$。在这些谱段上
$$
        (T-t^2)Z-ZM
                   =P\big[(H_0(t)-t^2)-(H_0(z)-z^2)\big]U(z)Q .
$$
右侧由 $|t-z|$、一次型及有界二次系数控制在 $C\sqrt D|t-z|$，因为两槽的零参数能量平方根范数均 $O(\sqrt D)$。先按型读，右侧成为普通有界算子。以 $e^{s(T-t^2)}$ 从左、$e^{-sM}$ 从右乘，再对 $s>0$ 积分，右槽付 $e^{-sD}$，得到 $\|Z\|\le C|t-z|/\sqrt D$。

在 $|t|\le2|z|$ 处可用 (4)。这段付费至多
$$
       C\frac{h(|z|^2)}{\sqrt D}
               \int_{|t|\le 2|z|} \frac{y}{|t-z|}\,dt
          \le C\,y\big(1+\log(|z|/y)\big)
                                \frac{h(|z|^2)}{\sqrt D}.
$$
其余用 (3)。中段 $2|z|<|t|\le\sqrt D$ 付
$$
          \frac{Cy}{\sqrt D}\int_{2|z|}^{\sqrt D}
                         h(t^2)\frac{dt}{t}
                    \le C y h(D)/\sqrt D .
$$
余端用 $2\delta_+<1$ 亦同。按 $D=2^k L$ 求和即得。特别在任意固定非切角区无对数损失。

## 与磁点再配对

定义 $\mathfrak d(z)=\langle\Phi,D_z\rangle$，按质量二幂段求和。对任意固定 $z$ 绝对收敛，因为远处每段至多 $C_z h(D)^2/\sqrt D$，而 $2\delta_+<1/2$。有
$$
   \boxed{\begin{aligned}
        \mathfrak d(z)
           &=\int P_z(t)\|W_+(t)-W(z)\|^2dt\ \ge0,\\
       \mathfrak d(z)+\int P_z(t)\|W_-(t)-W(z)\|^2dt
           &=\int P_z(t)\|Y(t)\|^2dt
                                      \le C h(|z|^2)^2 .
   \end{aligned}}                                                   \tag{5}
$$
证明。上述逐段界由在积分前取绝对值取得，故可以在 (1) 里先配 $\Phi$。又 $\langle A(t),Y(t)\rangle=0$，用实边质量截断和[两岸稿 (3)](column.md)。得到
$$
        \mathfrak d(z)=\int P_z(t)
                       \langle W(z)-W_+(t),Y(t)\rangle\,dt .
$$
两岸的差 $Y=W_--W_+$。在 Poisson 权下，$W_+(t)-W(z)$ 和 $W_-(t)-W(z)$ 正交。事实上同除 $t-z$，第一份是上半面 $H^2$，第二份是下半面 $H^2$。第一份的除法在 $z$ 处可去，用[两岸稿 (5) 后](column.md)的 $H^2$ 结论将零点的 Blaschke 因子除去即可。故得两式。末尾上盖用 (3) 的来源即 $\|Y(t)\|\le C h(t^2)$ 并按 (1) 的两段估计，这里无穷端需 $4\delta_+<1$。

特别若在一个 $z$ 上 $\mathfrak d(z)=0$，则 $A$ 在整个上半面是同一份 $\mathcal V^*$ 磁点。反之亦然。没有把这份逐壳二次型直接代入未经截断的 $U(z)^*U(z)$，也未从 (5) 断言零损失。

[kernel]: ../../20261211-ising-c4-02-entropy/border/kernel.md
