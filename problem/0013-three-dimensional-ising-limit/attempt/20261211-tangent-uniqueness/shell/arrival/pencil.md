# 移动带内的自伴一次族和二次型族

Lacia，t16v。用[平均空间 (1)–(3)](space.md)、[双侧输入 (1)–(6)](inner.md)及所引实际切线候选前提。用 02 [型微分与强预解 (2)–(4)](../../../20261211-ising-c4-02-entropy/front/velocity.md)的同一证明、[联合比较 (1)–(7)](../../../20261211-ising-c4-02-entropy/edge/joint.md)、t16y [矩阵传播 (1)–(7)](../../../20261211-scale-rigidity/sphere/velocity.md)。所有系数在此极限空间中重新定义。

## 结论

在[双侧输入 (1)](inner.md) 的输出重数 $\mathcal O$ 上有两族
$$
 \begin{aligned}
    C(r)&=C(0)+rD,\\
    H(r)&=(H_0(r),\mathbf H(r))=H(0)+rB+r^2\tau .
 \end{aligned}                                                     \tag{1}
$$
第一行是自伴算子有界扰动，第二行按能量的共同闭型域 $\mathcal V$ 读。对几乎处处实 $r$，五者强对易，是平均空间中 $C$ 和 $(E,\mathbf p)$ 的纤维分解，具有
$$
 \boxed{\quad
      H_0\ge|\mathbf H|,\qquad
      2(H_0-n\cdot\mathbf H)\ge (n^\perp\cdot C)^2,\qquad
      2H_0\ge |C|^2 .
     \quad}                                                        \tag{2}
$$
逐型不等式对每个实 $r$ 成立。$D,\tau$ 是五个强对易的有界自伴算子，逐联合谱点有
$$
 \boxed{\begin{gathered}
    |D|\le1,\quad |\boldsymbol\tau|\le\tau_0\le1,\qquad
    2(\tau_0-n\cdot\boldsymbol\tau)\ge(n^\perp\cdot D)^2 ,
       \\
    2(\tau_0-D\cdot\boldsymbol\tau)\le1-|D|^2,\qquad
     |D|=1\ \Longrightarrow\ (\tau_0,\boldsymbol\tau)=(1,D).
 \end{gathered}}                                                    \tag{3}
$$
对上半面任意 $z$，$U(z)$ 为[双侧输入 (3)](inner.md)的内函数。令 $f$ 有限角行、质量在正紧段，$A_i(z)$ 用该稿 (5)–(6)，则
$$
  \boxed{\begin{aligned}
       U(z)f&\in\mathcal V,\qquad C_i(z)U(z)f=U(z)A_i(z)f,\\
       H_0(z)U(z)f&=U(z)(z^2+M)f,\qquad
       H_i(z)U(z)f=zU(z)A_i(z)f .
  \end{aligned}}                                                    \tag{4}
$$
末行左侧是从 $\mathcal V$ 到其反对偶的有界型算子。右侧恰可用普通向量表示。输入的质量允许连续谱，$U(z)$ 在离开实轴后不要求等距。

## 在极限空间重取速度

由[平均空间 (3)](space.md)，$e^{ih C_i}$ 的传播宽度至多 $|h|$。实向量 $c$ 的组合亦有 $|h||c|$，因为在极限一参数群中等于沿 $c$ 的同一推进。$\cos(h\sqrt{H_u})$ 对未来因果 $u$ 有传播宽度 $|h|\sqrt{u^0+|\mathbf u|}$，其中 $H_u=u^0 E-\mathbf u\cdot\mathbf p$。02 的 Bernstein 差商证明适用于全实轴的 $R$，用 $W_s=e^{isR}$ 给
$$
       W_s^* C_i W_s=C_i-s D_i,\qquad
       W_s^* H_u W_s=H_u-s B'_u+s^2\tau_u .                        \tag{5}
$$
第一项在共同算子域，$D_i$ 有界；第二项在原型域，$B'_u$ 为连续型。先在能量域极化后按 $u$ 线性读。按相位加法，$D_i,\tau_u$ 与 $R$ 强对易。它们也与 $S$ 强对易，因 $S$ 与 $W$ 交换仅差标量，且 $S$ 与被共轭者交换。故 $D_i,\tau_u$ 都只在 $\mathcal O$ 上作用。取 $s\to+\infty$，
$$
      s^{-1} W_s^* C_i W_s\to-D_i,\qquad
      s^{-2} W_s^* H_u W_s\to\tau_u
$$
强预解。第二式用 02 速度稿的预解测试，因 $H_u$ 非负、二次系数有界、一次系数受判别式控制。五者原来已强对易，可直接取联合相位酉极限，故新速度也强对易。由 (2) 的联合谱约束得 (3) 首行的零旋转式。$\tau_0\le1$ 由 $E$ 的余弦宽度，$|D|\le1$ 同理。

为核对联合传播，固定实二阶矩阵 $Y$，取 t16y 的 $F_{hY}$，在正能锥为收缩。$\mathcal P(x)$ 及 $g_Y(n)=\sqrt{\operatorname{tr}(Y^t\mathcal P(1,n)Y)}/2$ 如其 (4)。对 $\delta>0$，在平均空间的
$$
            F_{\delta Y}(H)\,e^{i\delta c\cdot C}
$$
将 $R\le b$ 传至
$$
               R\le b+\delta\max_n(2g_Y(n)+c\cdot n).
                                                                    \tag{6}
$$
确实在物理空间输入 $2\sqrt P\le t+b$，推进为 $-2\delta c/t$，其谱上端沿 $n$ 乘 $1+\delta c\cdot n/t+O(t^{-2})$，再加 $2\delta g_Y(n)$。余项先在固定 $b,\delta,c$ 下送 $t\to\infty$。输入两端用紧支连续谱窗再穷尽。$F_{\delta Y}(H)$ 的识别由 $E$ 谱紧，亦可先用有界连续平移乘子的紧谱逼近。取 $\delta=1/s$，用 $W_{s\xi}$ 共轭，同 t16y (6)–(7) 在 $\xi$ 的 Fourier 端保留 (6) 的单向支撑。极限为
$$
      F_{\xi Y}(\tau)\exp(-i\xi c\cdot D).
$$
$F_{\xi Y}(\tau)$ 由正的正交群平均给出，最大频率和最小频率绝对值均为 $\operatorname{tr}\sqrt{Y^t\mathcal P(\tau)Y}$。故此值加 $c\cdot D$ 至多为 (6) 的最大值。用 t16y 的消推进或直接取 $2g_Y$ 在 $D$ 的凹切平面，得
$$
   \operatorname{tr}\sqrt{Y^t\mathcal P(\tau)Y}
            \le\sqrt{\operatorname{tr}(Y^t\mathcal P(1,D)Y)} .
$$
对全部矩阵成立。取 $Y=\mathcal P(1,D)^\dagger\sqrt{\mathcal P(\tau)}$ 并先在核上测试，即得 02 [两点表示 (1)](../../../20261211-ising-c4-02-entropy/edge/atom.md)。这给 (3) 第二行的矩阵式。$|D|=1$ 时 $\boldsymbol\tau=\tau_0D$，取 $n\cdot D\uparrow1$ 用零旋转式给 $\tau_0=1$。

## 取共同型域

在 (1) 的实频率表示中，(5) 的左侧为把原纤维参数从 $r$ 改成 $r-s$。这里详细说明逐纤维取多项式。固定 $s$ 时，全空间的型域相等及图范数比较传给几乎所有纤维。可将正型序化成预解序后取可数有理常数，等式用两侧的共同域和极化。对自伴算子加有界扰动的等式亦可取预解后传递。一次型 $B'_u$ 可由 $s=\pm1$ 两式的差定义。取 $u=e_0$ 及有限个张成三维的未来向量，先在能量型域上作。两变量 $(s,r)$ 可测，例如先以一组可数向量经 $(1+E)^{-1}$ 取图稠密截面，比较可用可测的截断谱积分。由 Fubini 可选一条基准纤维 $r_0$，使改到几乎所有 $r=r_0-s$ 时共同域和 (5) 同时成立。在 $r_0$ 处选定 $B'_u$，展开 $s=r_0-r$，即得 (1)。谱序中的统一图比较还给
$$
             |\sqrt{H_0(r)[v]}-\sqrt{H_0(s)[v]}|
                                 \le |r-s|\,\|v\|
           \qquad(v\in\mathcal V).
$$
这里 $[\cdot]$ 表二次型。等价图范数故在全部实参数给出闭型。由 $|C|^2\le2H_0$，$\mathcal V$ 在两根 $C(0)$ 的域内。逐向量对多项式取极限得 (2) 的型版本。若需要实轴上的强对易版本，先对 $C_i$ 与 $H_0\pm H_i$ 作强预解连续延拓，后一对先改用 $2H_0\pm H_i$ 以保持共同图等价，再用联合谱演算。得到每个实点的同一闭型所对应的强对易表示。

## 复参数的定义域

由[双侧输入 (5)](inner.md)，(4) 在几乎所有实点成立。为在上半面恢复 $\mathcal V$，取任意 $b>0$。对 $|z|\le b$，存在 $c_b$ 使 $H_0(z)+c_b$ 在 $\mathcal V$ 上一致强制，因
$$
        \Re H_0(z)[v]=H_0(\Re z)[v]-(\Im z)^2\tau_0[v]
                       \ge\tfrac12 H_0(0)[v]-2b^2\|v\|^2.
$$
可取 $c_b=2b^2+1$。故其从反对偶到 $\mathcal V$ 的逆存在且全纯，按有界型的逆和局部 Neumann 级数。在上半圆盘内比较
$$
     U(z)f,\qquad
     (H_0(z)+c_b)^{-1}U(z)(M+z^2+c_b)f .
$$
两者作为普通向量有界全纯，在实直径有相同边值。由标量配对的边界唯一性，在盘内相同。右边在 $\mathcal V$ 中亦有界全纯，且边值可在该域读取。这样 $C_i(z):\mathcal V\to\mathcal O$ 与 $H_i(z):\mathcal V\to\mathcal V^*$ 都可直接用边界唯一性恢复交织。放开 $b$ 得 (4)。

**尚缺。** (3) 单独容许 $\boldsymbol\tau=D,\ 2\tau_0=1+|D|^2,\ |D|<1$。这个极限只针对选定的半波。即使极限中取得等号，也要另证怎样传回原来的磁场律。
