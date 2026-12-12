# 早期共同位移在当前小盒内的再利用

固定正整数 $k$。取[中间尺度](../clock/window.md)的配平记录，$S=kR$，此处 $J(T)=J_{R,k}(T)$。采用[早期磁首项 (1)](projection.md)、[局部报告包络 (1)–(3)](envelope.md)、[空间增量 (5)](../limit/space.md)及[下尾 (7)](../clock/tail.md)的全部输入。特别地，上游全尺度估计、有号投影、任意有序边界的相对投影均按工作稿使用。无须尺度律。

## 结论

存在 $0<\theta<1$，$T_0,C,c>0$，使所有足够大的 $R$ 和
$$
                  T_0\le T\le c R^3/u_R^2
$$
均有
$$
 \boxed{\qquad J(T)\ge \frac cT\int_0^{T^\theta}J(s)\,ds,
             \qquad T J(T)\ge c\exp\{c(\log\log T)^2\}.\qquad}     \tag{1}
$$
可调小常数使 $T_0>e$。常数允许依赖 $k$。第一个式子的右侧不收费于 $R$ 的正幂，第二个式子把[原下尾](../clock/tail.md)中的 $T^{-1}$ 提高任意固定的对数幂。按[固定时间传递](../limit/transport.md)，沿固定倍率的两场极限也有 (1)，上端时间不限。这个下界还不足以排除[历史上盖](../clock/window.md)中的分离。

## 同一终端耦合的两种作用

按[正交补全 (1)–(4)](../clock/completion.md)，在时刻 $T$ 使用配平时钟的同一记录作两端有序耦合，完整报告的额外布朗运动也共用。写 $E_*$ 表该耦合，$E$ 表未定权真实试验，$H_T=E_T F_+=E_T F_-$，$H_0=E F_+$。两端记录的密度为 $H_T/H_0$。用物理密度单位，对每个位置 $z$ 和 $s\le T$ 置
$$
 \begin{split}
 d_s(z)&=\min(p_s(z),q_s(z))
                 [q_s(z)\Delta X(z)+p_s(z)\Delta Y(z)],\\
 \vartheta_s(z)&=\frac{\min(a_s(z),b_s(z))}{a_s(z)+b_s(z)} .
 \end{split}
$$
$d_s$ 是两条完整报告在该点的共同位移速度，$d_s\ge0$。对任一块 $B$，令 $d_s(B)=\int_B d_s(z)dz$。于是
$$
 \begin{aligned}
    H_0 E_* d_s(B)&=E\int_B\min(a_s,b_s)\,dz,\\
    d_s(z)&\le\sqrt2\,\vartheta_s(z)\,\Delta(X+Y)(z),\\
    \Delta\mathcal R_T^e(B)&\ge\int_0^T d_s(B)ds
                  \qquad (e=X,Y).                                \tag{2}
 \end{aligned}
$$
第二式仅用 $\sqrt{a_s^2+b_s^2}\ge(a_s+b_s)/\sqrt2$。对第三式，第一层先在细胞逐项比较再合并到母胞即可。

另一方面，写 $m_z^e$ 为本层完整末值的后验均值，如[包络稿](envelope.md)。给定配平记录和两层完整报告的末值，原后验是两层各自只加实场的乘积，见[补全 (7)](../clock/completion.md)。因 $F$ 的系数非负，故
$$
     a_T(z)\ge E_T[F m_z^X]= H_T E_*[\Delta m_z^X\mid\mathcal Z_T],
        \quad
     b_T(z)\ge E_T[F m_z^Y]= H_T E_*[\Delta m_z^Y\mid\mathcal Z_T].    \tag{3}
$$
$H_T=0$ 时右侧取零。关键是用同一份耦合读 (2) 与 (3)，无需假设它最优。

## 块的选择

沿用[磁首项稿](projection.md)的 $L_h,\lambda_h=h^3L_h^2$。给定稍后选定的小 $\epsilon>0$，在 $m=1,2,4,\ldots$，$m/R\le1/64$ 中取满足
$$
               h=m/R,\qquad T\lambda_h\le\epsilon
$$
的最后一个。$T\le c R^3/u_R^2$ 保证起点可取。对 $T_0$ 充分大，最后一档 $m/R\asymp1$ 不满足上界，且由相邻量可比与滑动幂，
$$
          c\epsilon\le T\lambda_h\le\epsilon,\qquad
                      h\le C T^{-1/(3-2a)} .                        \tag{4}
$$
先按每方向 $m$ 至 $2m$ 个粗胞分段，将 $D$ 剖为矩形小块 $B$。对每个 $B$ 只沿第一坐标向盒内平移 $6m$ 个粗胞得到 $I_B$，取使其仍在盒内的任一方向。因此 $B,I_B$ 满足[局部报告包络](envelope.md)的几何要求，$I_B$ 的覆盖重数至多二，因为只有两个平移向量。令 $E_B$ 为两端中至少一端不在当地好集的事件。对 $z\in I_B$，由 (2) 和[包络 (3)](envelope.md)，在 $E_B^c$ 上有
$$
           \min(\Delta m_z^X,\Delta m_z^Y)
               \ge c_* L_h^2\int_0^T d_s(B)ds .
$$
对 (3) 两侧取小，用取小的凹性及 $\Delta m\ge0$，在 $I_B$ 上积分、对记录取期望再加总，得
$$
    A J(T)\ge c_1 \lambda_h H_0
             \int_0^T\sum_B E_*[\mathbf1_{E_B^c}d_s(B)]\,ds .       \tag{5}
$$
这里 $c_1$ 只用 $c_*$ 和几何常数。

## 异常位置在早期响应下的代价

记 $\bar a_B,\bar b_B$ 为 $a_s,b_s$ 在块上的平均，$v_B=\min(\bar a_B,\bar b_B)/(\bar a_B+\bar b_B)$。对非负数直接有
$$
   (a_s+b_s)|\vartheta_s-v_B|
                          \le 2(|a_s-\bar a_B|+|b_s-\bar b_B|).
$$
对 $s$ 时记录可测的非负权 $w$，有 $H_0 E_*[w\Delta(X+Y)(z)]=E[w(a_s+b_s)(z)]$，由均值增量和鞅性即得。于是用 (2)、[空间增量 (5)](../limit/space.md)，
$$
 H_0 E_*[\mathbf1_{E_B}d_s(B)]
 \le \sqrt2 H_0 |B| L_h E_*[v_B\Delta U\,\mathbf1_{E_B}]
                       + C |B|(1+s)h^{\xi} ,                      \tag{6}
$$
$U=(M_B^X+M_B^Y)/L_h$。这里用空间稿的多项式时间常数，$\xi>0$ 固定。$s$ 小时可用上盖一的时段。

按[有序包络 (1)–(2)](envelope.md)，$\Delta U\mathbf1_{E_B}\le\Delta G_B$，其中 $G_B$ 递增，$\|G_B\|_4\le\eta$。故
$$
             H_0 E_*[v_B\Delta G_B]=E[v_B E_s(FG_B)] .
$$
右边只用一端在真试验下的局部读数。对它应用[早期磁首项 (1)](projection.md)。因 $E_s(F M_B^X)=\bar a_B$，另一层同理，
$$
 L_h E[v_B E_s(FG_B)]\le
 C_2\eta\,E\min(\bar a_B,\bar b_B)
     + C_{\epsilon}(1+\sqrt s) h^\gamma .                           \tag{7}
$$
已用 (4) 化简误差。首项 $C_2$ 可依 $k$ 与几何，包括包络的支撑倍率 $L$，却不依赖 $\eta,\epsilon$。用空间增量将式中的两枚块平均再换回逐点，误差至多 $C(1+s)h^\xi$。于是
$$
     H_0\sum_B E_*[\mathbf1_{E_B}d_s(B)]
           \le C_3\eta\,A J(s)+C_\epsilon(1+s)h^{\gamma'} ,         \tag{8}
$$
$\gamma'=\min(\gamma,\xi)>0$。该步不以末端坏事件的概率直接乘原自旋振幅，亦无需它与所选有序耦合独立。

先选 $\eta$ 使 $C_3\eta\le1/4$，再按包络取 $\epsilon$，此后全部固定。由[下尾 (7)](../clock/tail.md)，$J(s)\ge c/(1+s)$ 在此段成立。根据 (4)，只要 $0<2\theta<\gamma'/(3-2a)$，提高 $T_0$ 后，所有 $s\le T^\theta$ 时 (8) 的第二项至多 $A J(s)/4$。由 (2) 得此段 (5) 中保留至少半数期望，结合 (4) 证明 (1) 第一式。

## 迭代

写 $V(x)=\int_0^{e^x} J(s)\,ds$。在上述有效区间有 $V'(x)\ge c V(\theta x)$。在 $[x/2,x]$ 积分得 $V(x)\ge c x V(\theta x/2)/2$，只要求 $x/2\ge\log T_0$。迭代 $n=\lfloor(\log x)/(2\log(2/\theta))\rfloor$ 次，大 $x$ 时所有区间都有效，且
$$
          V(x)\ge(c x/2)^n(\theta/2)^{n(n-1)/2} V(0)
                                  \ge c' e^{c'(\log x)^2}.
$$
$V(0)$ 由下尾正下盖。取 $x=\theta\log T$ 并再用一次 (1) 第一式，便得第二式。
