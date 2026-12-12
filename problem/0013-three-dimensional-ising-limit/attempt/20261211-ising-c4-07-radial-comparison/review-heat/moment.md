# 第一谱点的统一高矩

沿用[底态 (1)–(4)](ground.md)的全部候选输入。记 $B=D^*(1+|y|^2)D$，$\lambda$ 是中心化谱底。取非零的递增投影 $v=P_\lambda f/\|P_\lambda f\|$，$f$ 来自[递增类](strict.md)，故 $v$ 翻号前后的正负部都可按下述方法处理。存在与切线和 $f$ 无关的常数 $\epsilon>0,C<\infty$ 使

$$
                 \boxed{\qquad \|v\|_{2+\epsilon}\le C .\qquad}    \tag{1}
$$

## 截尾的右导数

令 $k\ge1$，$w=(v-k)_+$，$F(k)=Ew^2$。有 $-F'(k)=2Ew$。先证存在统一的 $k_0,\delta>0$ 使 $k\ge k_0$ 时

$$
                         k E w\ge \delta F(k).                       \tag{2}
$$

在 $F(k)>0$ 处若 $k Ew\le\delta F(k)$，$0<\delta\le1$，则

$$
         \|D w\|^2\le\|B^{1/2}w\|^2
                =\langle Bv,w\rangle=\lambda(F(k)+k Ew)
                                      \le 2C F(k).
$$

这里用截断的链式法则和等值集局部性。写 $f(t)=\langle w,P_t w\rangle$，谱 Jensen 给 $f(t)\ge e^{-2Ct} F(k)$。同[底态 (3)](ground.md)，当 $s=t^{3/4}$、$t\ge t_0$ 且 $t_0$ 为固定充分大的数时，

$$
          -f'(t)\le C\frac{(s/t)^{p_*}}s f(t)
                         +s^{-2}\lambda(f(t)+k E w).              \tag{3}
$$

外部项用 $0\le Dw\le Dv$、$D P_t w\ge0$、$v\le w+k$ 和 $\langle Bv,P_t w\rangle=\lambda\langle v,P_t w\rangle$。为核对非有界变量，$v$ 是有界递增热演化的中心化正倍数在 $B^{3/2}$ 图中的极限。故[底态 (2)](ground.md)可对这种 $v$ 及其有界截尾用二次和无权梯度收敛、非负下极限传递。具体先用有界递增逼近 $v_j$ 和 $(v_j-k)_+\wedge m$，前者在算子图收敛，后者在二次范数收敛，$D P_t$ 是有界算子。最后送 $m\to\infty$。内区可直接先用 $w\wedge m$ 作[严格隙 (5)](strict.md)的乘积分部，固定 $t$ 后用型收敛和二次收敛。无需 $w$ 本身在算子域。

(3) 中 $f(t)$ 的系数在 $[t_0,\infty)$ 可积。乘积分因子得

$$
                   (Ew)^2\ge c F(k)-C' k Ew .
$$

取 $\delta$ 使 $C'\delta<c/2$，上式与 $(Ew)^2\le\Pr(v>k)F(k)\le k^{-2} F(k)$ 在 $k\gg1$ 时矛盾，证明 (2)。

因此 $F(k)\le C k^{-2\delta}$。对 $-v(-\xi)$ 同理，此变换保持递增类与算子。两尾合并给 $\Pr(|v|>2k)\le C k^{-2-2\delta}$，任取 $0<\epsilon<2\delta$ 即得 (1)。不使用首谱点的单重性，也没有调用加权热浴的超压缩。

## 递增近本征列

对于一列切线和各自的有界递增中心化单位向量 $v_n$，若 $\|(B_n-\lambda_n)v_n\|_2\to0$，则 $|v_n|^2$ 一致可积。仍写 $F_n(k)=E[(v_n-k)_+^2]$。沿抽出的分布收敛子列，可取 $F_n(k)\to F(k)$ 对每个固定 $k\ge1$ 成立，因这些函数一致有界且等度连续。一次截尾随分布收敛，故 $F'(k)=-2E[(v_\infty-k)_+]$，其中 $v_\infty$ 是分布极限。上述证明中的能量上盖和 (3) 只各增加 $\|(B_n-\lambda_n)v_n\|_2\sqrt{F_n(k)}$，后式还乘 $s^{-2}$。若 $F(k)>0$ 且 $kE[(v_\infty-k)_+]<\delta F(k)$，先在各个大 $n$ 上推到积分因子不等式再取极限即可取得同一矛盾。故 $F(k)\le C k^{-2\delta}$。对负部同样证明，双极限尾部消失即所需结论。最后这段未给原列的统一高矩。
