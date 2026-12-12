# 振幅有界时只需检查两磁系数的核

固定有尺度律的实际切线 $Q$。$b,\rho,z$ 用[短窗稿](bootstrap.md)的记号。$M$ 是能量三翻号偶标量空间，$c_Q$ 为两磁系数，$\ell=\log2$。定义 $p,B,\nu$ 如下，不预设非退化性。

* 总可取 $p=2$，$B(y)=2\pi\ell\, C_Q(\cdot,y,y)$，按径向内积升指标。
* 若 $C_Q=0$，还可取 $p=3$，$B(y)=(2\pi\ell/3)D_Q(\cdot,y,y,y)$。这项使用[三次外圈](../choice/beta/shell.md)的候选公式。
* 两种都取 $\nu=1/(p-1)$。

设有常数 $C_*,\delta_*>0$，使**任一实际切线**的伸缩轨道在任意有限段 $[s,t]$ 满足
$$
    \sup_{u\in[s,t]} b(u)\le\delta_*
               \quad\Longrightarrow\quad
                 |\log\rho_s(t-s)|\le C_* .                       \tag{1}
$$
这里不要求原格已有纯幂，也不要求涨落在长段的两端相消。t13s [立方共同最大点](../../20261211-tangent-uniqueness/field/cube.md)蕴涵 (1)，见[倍率换算](../choice/beta/amplitude.md)，不必用到共同比较的其余结论。

**充分条件。** 设 (1) 成立且
$$
 \begin{aligned}
  &\dim {\bf1}_{(0,3)}(D)\mathcal H_c=1,\\
  &y\in\ker c_Q,\ \ B(y)=\lambda y,\ \lambda\ge0
                                      \quad\Longrightarrow\quad y=0 .
 \end{aligned}                                                      \tag{2}
$$
则有 Comparator C。特别地，若 $M$ 一维且 $c_Q\ne0$，**对三点和四点型没有任何要求**。一般 $p=2$ 时，因 $B(-y)=B(y)$，可等价要求在 $\ker c_Q$ 中无非零向量使 $B(y)$ 与 $y$ 平行，包括 $B(y)=0$。本页不主张 (1)–(2) 已在实际模型证明。

## 只对连续轨道作停留估计

沿用[停留稿 (2)–(4)](../choice/beta/residence.md)。该稿非退化只用于排除完整梯度轨道，这里改用 (1)。具体说，固定 $c>0$，若对趋零的 $\delta_i$ 有连续实际轨道满足
$$
       b(t_i)\ge c\delta_i,\qquad
       b(t_i+u)\le\delta_i\quad
             (|u|\le L_i\delta_i^{1-p}),\qquad L_i\to\infty,
$$
则按停留稿在 $\tau=k\delta_i^{p-1}$ 上放 $A(P_{t_i+k\ell})/\delta_i$，抽取有界完整解 $\dot y=B(y)$，$y(0)\ne0$。可在每个有限反例段先用同一原格逼近，取 $b$ 上盖为 $2\delta_i$，下界减半，所有需用的 $z,\log\rho$ 值误差至多 $\delta_i^{p+2}$。这样得到的极限也等于真实 $z/\delta_i$ 的同一插值极限。

在相应的内部由[一次展开](../choice/drift/affine/taylor.md)和[倍率公式](../choice/drift/affine/virtual.md)有
$$
             \log\rho_{t_i+k\ell}(\ell)
                      =4\pi\ell\,c_Q(z(t_i+k\ell))+O(\delta_i^2).   \tag{3}
$$
对任意固定 $\tau$ 区间 $[a,b]$，左侧求和有 (1) 的上盖。乘 $\delta_i^{p-2}$，右侧误差趋于零，得
$$
      \left|4\pi\ell\int_a^b c_Q(y(u))\,du\right|
         \le C_* \quad (p=2),\qquad
      \int_a^b c_Q(y(u))\,du=0 \quad(p=3).
$$
因 $\dot y=B(y)=\nabla V(y)$，$V(y)=\langle y,B(y)\rangle/(p+1)$，任一有界完整解都恒定。事实上 $\dot V=|B|^2$，两端都可抽取 $B\to0$ 的子列，沿这些子列 $V\to0$，故 $V$ 恒为零。于是 $B(y(0))=0$，而任意长区间的振幅积分上盖迫使 $c_Q(y(0))=0$。由 (2) 的 $\lambda=0$ 部分矛盾。

因此仅在连续切线集内已有[停留稿 (1)](../choice/beta/residence.md)和[内部轮廓 (1)](../choice/beta/profile.md)。后者只用倍增选点。特别地，小邻域内完整双向轨道只有 $Q$。

## 反向首项

若 C 失败，原格必反复离开该小邻域。否则所有切线的完整轨道都留在其中，已得 C。按[单侧返回](../choice/beta/return.md)抽取一枚非常值实际轨道 $P_{-T}\to Q$。此处只在抽取后的连续半轨道上应用刚证的轮廓估计，得 $b(-T)\le C T^{-\nu}$。按[反向首项](profile.md)的证明，$T^\nu z(-T)$ 的每一聚点 $y$ 满足 $B(y)=\ell\nu y$，且没有零聚点。该处只需轮廓、一步公式和 (2) 的低能假设。

若某个聚点 $c_Q(y)\ne0$，取 $T_i\to\infty$ 取得它。在每个固定 $L>0$ 的区间 $[T_i,e^L T_i]$ 上有
$$
             \sup_{T_i\le T\le e^L T_i}
                           |T^\nu z(-T)-y|\to0.
$$
这是[反向稿 (4)](profile.md)有限时间比较用于方程的常值解，实时间与等差网格的误差同该稿。按 (3) 的短窗版本，沿该段每步
$$
         \log\rho_{-T}(\ell)
                 =4\pi\ell\,T^{-\nu}\big(c_Q(y)+o(1)\big)
$$
一致成立。取等差步长 $\ell$ 从早端走至晚端，(1) 支付全部和。$\nu<1$ 时任一固定 $L>0$ 已矛盾；$\nu=1$ 时和趋于 $4\pi L c_Q(y)$，再取足够大固定 $L$ 矛盾。故 $y\in\ker c_Q$，违反 (2) 的正 $\lambda$ 部分。结论由[探针换算](../choice/drift/probe.md)接回 C。

## 单方向的更弱条件

当 $M$ 一维且 $c_Q\ne0$ 时，(1) 可放宽为在同一邻域中
$$
      |\log\rho_s(t-s)|\le\omega(t-s),\qquad
          \omega(u)=o(\log(2+u))\quad(u\to\infty) .                 \tag{4}
$$
或者只对所有 **反向趋于 $Q$** 的实际轨道要求此上盖，起始尾段和 $\omega$ 可依赖该轨道。后一放宽的 $C_Q=0$ 情形需要另有从反复进出取得趋近轨道的输入，下面分清范围。

若 $C_Q\ne0$，一维时已经有[原停留估计](../choice/beta/residence.md)。反向轨道满足 (2) 型首项根，且只有一枚非零根 $y$，所以 $T z(-T)\to y$。由 (3) 从 $-T$ 走到固定的充分负时刻，取整步得到
$$
           \log\rho_{-T}(T-T_0)=4\pi c_Q(y)\log T+o(\log T).
$$
最后不足一步的误差有统一界。这违反 (4)，只在该轨道上要求即可。

若 $C_Q=0$，先对整个邻域假设 (4)。上面 $p=2$ 的完整解论证可改用 $p=3$ 的时间长度，但只需[三次上盖](../choice/beta/third.md)，不必用三次系数。若 $b$ 在某处至少为 $c\delta$，在两侧各 $L\delta^{-2}$ 长段又都至多 $\delta$，则 $|z|$ 在中心至少是 $c'\delta$。内部逐步有 $|\Delta_\ell A|\le C\delta^3$，$A-z=O(\delta^2)$。取固定充分小 $\kappa>0$，在接下来 $\kappa\delta^{-2}$ 步中 $c_Q(z)$ 同号且绝对值至少 $c''\delta$。按 (3) 其倍率对数和的绝对值至少 $c'''\delta^{-1}$，违反 (4)。故在连续切线集内有 $p=3$ 的停留与反向半轴 $b(-T)=O(T^{-1/2})$。若后者不是 $o(T^{-1/2})$，在一列 $T_i$ 取 $\delta=C T_i^{-1/2}$，在中心 $\pm T_i/2$ 内有相同上盖及中心正比例下盖。再用上段的短步求和矛盾。最后用[反向小量改进](bootstrap.md)与[传递 (2)](transport.md)即可。这一支实际上允许 $\omega(u)=o(\sqrt u)$。
