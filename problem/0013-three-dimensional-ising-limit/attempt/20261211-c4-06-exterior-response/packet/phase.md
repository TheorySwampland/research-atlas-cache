# 双动量的独立相位与去除零点条件

Lacia，ising-06。用[质量图换轴 (1)–(8)](graph.md)和本端[单纤维标记稿 (1)–(6)](../packetcheck/fiber.md)中的样本分析。后一稿最后一节的分离谱窗证明在此完全替换。结论仍取列明的候选前件。这一步**不用任何复零点估计**，在每枚实际切线上适用于两个调制符号。

## 先用依赖总动量的角窗

沿用 $p,r,m,d,v,W_{p,r},V_{p,r},A$。令
$$
   v_*=\begin{cases}
          v,&|v|\ge\sqrt m,\\
          v+\sqrt m,&0\le v<\sqrt m,\\
          v-\sqrt m,&-\sqrt m<v<0 ,
        \end{cases}
                    \qquad L_*=\frac{2jM}{v_*^2+M^2}.
$$
则对每个固定 Schwartz 函数 $f$ 及 $g\in C_c^\infty(\mathbb R^\times)$ 有
$$
 \boxed{\quad
    \big\|W_{p,r}(fg)-f(L_*)W_{p,r}(g)\big\|_{p,r}
                         \le C_{g,f}\frac{\log(2+m)}{\sqrt m}.
        \quad}                                                       \tag{1}
$$
若 $|v|\ge m/4$，大 $m$ 下可把误差改为 $C_{g,f}\log(2+m)/m$。

先看 $|v|\ge\sqrt m$。按[移频式 (7)](graph.md#能量所在的角位置)，把 $V$ 改用 $W$ 和 $\|\cdot\|_{p,r}$，完全相同的两次交换给
$$
   \big\|W_{p+h,r}(g)-R(v+h)R(v)^*W_{p,r}(g)\big\|_{p,r}
       \le C_g(1+|h|)\log(2+m)/m\quad (|h|\le m/2),
$$
其中 $R(v)=((v-iM)/(v+iM))^j$。在 $|h|\le|v|/2$ 上相位差为 $L_* s(h)$，
$$
     s(h)=\int_0^h\frac{v^2+M^2}{(v+t)^2+M^2}\,dt .
$$
有 $s'$ 一致正且有界，$|s'-1|\le C |h|/|v|$，$|s-h|\le C h^2/|v|$。对 $f(x)=\int\psi(h)e^{ihx}dh$，按 $s$ 作一次变量代换即知
$$
    \left\|\int\psi(h)R(v+h)R(v)^*dh-f(L_*)\right\|_{\rm op}
                            \le C_f/|v| .
$$
确实两密度的一次范数差为该阶，尾段用迅降。这一步不对 $j$ 或 $M$ 施加上盖。原移频积分超出 $|h|\le m/2$ 的部分用 $\|W_{p+h,r}\|_{p,r}\le C_g(1+|h|)$。于是得 (1)。若 $|v|<\sqrt m$，先将 $r$ 换成 $r+v_*-v$，沿线绝对值仍与 $|r|$ 可比。由[慢参数导数 (3)](graph.md#慢参数导数与全轴积分)，两个剖面的换元代价至多 $C_{g,f}\log(2+m)/\sqrt m$。应用刚证的 $O_{g,f}(\log(2+m)/m+1/|v_*|)$ 估计即可。

## 标记极限的输入缩减

给定单切线 $X$，$\mathfrak b_{X,r},T_X$ 如[标记稿](../packetcheck/fiber.md)。对所有 $m\to\infty$，无论 $p,r$ 的符号和相对速度，$s=M/|pr|$，有
$$
 \boxed{\begin{aligned}
       \mathfrak b_{X,r}&\longrightarrow \mathfrak b_X
                                      && (r\to+\infty),\\
       \langle W_{p,r}(g),H(s,A)W_{p,r}(g)\rangle
         &\longrightarrow
            \int_{z>0}|g(x)|^2 z H(z^{-1/2},x)\,d\mathfrak b_X(x,z)
                                      && (H\in C_b([0,\infty)\times\mathbb R)).
 \end{aligned}}                                                     \tag{2}
$$
这里 $\mathfrak b_X$ 在第一变量的边际为 $T_X(dx)=(\int M^3e^{-M|x|}dD_X(M))dx/8$。式 (2) 中第一行的测试和原稿一致，允许对第二变量有多项式增长。

逐项说明如何避开对复零点的使用。

* [标记稿的精确对角 (4)–(6)](../packetcheck/fiber.md#不用齐次性恢复精确对角)、[样本梯度 (1)–(7)](../packetcheck/gradient.md)、[原子消去 (1)](../packetcheck/atom.md)和[分位数预解 (9)](../packetcheck/quantile.md#预解)只用固定辅助频率后送大的普通质量窗。迭代的输入在[单纤维版本](../packetcheck/fiber.md#有限质量比的迭代读数)由频率固定的换轴逼近和[质量压缩](../scalar/mass.md)直接取得，不借用两频的复零点估计。
* 对于[把小窗拼合成全轴](../packetcheck/mass.md#拼合小窗)，先将该节的 $A$ 全部换成 $L_*$。固定不交闭区间内的各窗用 (1) 和互不相交的 $f$ 截断，因此对任意范数至多一的联合谱乘子交叉项都消失。位置小窗上的常数逼近也原样成立。对每条多次取样共同子列，即得 (2) 的第二行，左边暂用 $L_*$，右边暂用该子列的标记。
* 已得的普通质量极限在 $s=0$ 没有原子。因此沿该子列有
$$
       \lim_{\delta\downarrow0}\limsup_n
                     \|\mathbf1_{s<\delta}W_{p_n,r_n}(g)\|=0 .
$$
    在 $s\ge\delta$ 时 $A=L_*(1+v_*^2/M^2)$，括号与一之差至多 $C/(\delta m)^2$。由 (1) 取包含 $g$ 支撑的固定角带，再截 $s$ 的无穷端，利用紧集上一致连续性就可以换回 $A$。这一步的质量端顺序不可颠倒。
* 由[质量图换轴 (1)](graph.md)的普通部分比较两条任意共同子列。质量谱乘子穿过该相位。故[唯一性证明](../packetcheck/unit.md#标记不依赖子列)适用，得到整列标记及 (2)。两符号平均能量及固定 $L$ 先取上极限再送 $L\to\infty$ 的指数上盖仍由[两频质量稿 (2)–(3)](../packetcheck/mass.md#小质量与大质量)给出。

上述替换没有恢复 $L$ 随两动量增长时的每一种定量估计。要任意逆幂地压低 $M\le |pr|/(C_N\log m)$，仍可用[反号零点](continue.md)及适用时的同号结果。

## 分别去掉两枚相位

令 $D(q)=\exp(2ij\arctan(q/M))$，$K=(-1)^j$，这两个记号只用于本节。有
$$
 \boxed{\begin{aligned}
   U_{p,r}(g)&=D(p)^*V_{p,r}(g),\\
    \|U_{p,r}(g)-K U_{-r,-p}(g)\|&\le C_g m^{-1/2}.
 \end{aligned}}                                                     \tag{3}
$$
式 (3) 不用 (2) 的标记分析。事实上 $R(v)=KD(v)$。在 $|A|\le C_0$ 上，
$$
    |D(v)-D(p)D(r)|\le
            \min(2,C_{0}' |pr|d/M^2).
$$
这由 $(d^2/dx^2)\arctan(x/M)=-2xM/(M^2+x^2)^2$ 在两个参数作二重积分。两边乘 $M/|pr|$，上盖至多 $C_{0}''/\sqrt m$。在角带外用[图交换 (2)](graph.md)作用于 $V_{-r,-p}(g)$，取 $C_0$ 比横窗外径略大即可。代回 (1) 所用的完整相位交换式即得 (3)。对 $W$ 仅取普通范数也有同一结论的 $o(1)$ 版本，因由 (2) 可先舍 $s<\delta$，再在余下谱取上盖 $C_0'/(\delta^2 m)$。

特别是对实 $g$，在固定的楔实结构下有 $\overline{U_{p,r}}=U_{-p,-r}$。$U_{p,-p}$ 的奇自旋部分为 $O_g(\log(2+m)/m)$，直接用 $v=0$ 的精确交换。$U_{p,p}$ 则与 $K\overline{U_{p,p}}$ 相差 $O_g(m^{-1/2})$。这些关系对能量仍没有给出两种符号各自的无穷质量份额。
