# 原格回归中的单磁压力恰等于迹余项平方

Lacia，`ising-02`。固定[单磁范数稿 (1)](variance.md)的临界自由态模型、记号及候选输入。采用[回归负部稿 (3)](../glide/average.md)、[实线段上盖 (1)–(2)](../glide/real.md)、08 [单磁压力 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/cluster/magnet.md)及 t16w [调和矩 (2) 的严格性](../../20261211-conformal-locality/escape/length/average.md)。所有磁二点以轴距一为一。字母 $m$ 在本页只作测度，磁质量变量改用 $u$。

## 等式

若 Comparator C 失败，取本端[小幂回归](../infinite/weight.md)在非固定部分给出的非零不变 Radon 测度 $m$，容许 $m$ 总质量无穷。可按负部稿在有非固定不变概率时直接取有限版本。对 $\partial=z\,d/dz$、$N,\delta,e,E$ 见范数稿。则 $e_X(1)$ 和 $E_X(1)$ 都属于 $L^1(m)$，且
$$
 \boxed{\quad
   0<\int e_X(1)\,dm
     =\int E_X(1)\,dm
     =\int
        \frac{\|(1+M^2)^{-3/2}
           (\mathcal U_{\Theta,X}-(\delta_X(1)+\tfrac12)\mathbf x_X)\|^2}
                       {N_X(1)}\,dm<\infty .
    \quad}                                                         \tag{1}
$$
末式按[光线稿 (2)](magnetic.md)的 Ward 单位和方向读取，第一输入为零向，第二虚度为一。这里保留全部翻号奇的重数。首项等于 $\int j_X(1,1)/(8 N_X(1))\,dm$。这去掉了范数稿 (6) 的额外可积条件，也给出该平均的严格符号。尚未得反向上盖。

## 磁谱对数导数的可积性

首先有
$$
                       \partial\delta_X(1)\in L^1(m).               \tag{2}
$$
逐条切线，取 $G(t)=t K_X(t)/(2\pi)=\int e^{-tu}d\rho_X(u)$。对 $j=3,4$ 记 $N_{j,X}=\int (u^2+1)^{-j}d\rho_X$。$N=N_{3,X}$ 在 $z=1$ 的意义下有共同正下界，且 $\delta_X(1)=3(1-N_{4,X}/N_{3,X})$。由尺度公式，$\partial\delta_X(1)$ 是 $\delta_{\sigma_v X}(1)$ 在 $v=0$ 导数的负一半。

以 $H(X),0<r<1$ 记负部稿所用包络和可积幂。可设 $H$ 有界。$H^r$ 可积，且对 $G_{\sigma_v X}(t)$ 在 $v=0$ 的导数 $G_*(t)$ 有
$$
       |G_*(t)|=
         |G(t)(Q_X'(\log t)-Q_X'(0))|
              \le C G(t)(t^\lambda+t^{-\lambda})H(X),
                \qquad Q_X(v)=\log K_X(e^v)
$$
其中 $\lambda$ 可充分小。$G,G_*$ 的任意固定阶对数导数皆有 $C_j(t^{-2\delta_-}+t^{-2\delta_+})$ 的共同上盖，直接用 Laplace 表示。对邻近的 $v$ 和沿流导数也有同一粗上盖。

为从 $G$ 取回 $N_{j,X}$，用
$$
       g_j(t)=\frac{(-1)^{j-1}}{(j-1)!}
              \left.\partial_z^{j-1}
                       \frac{\sin(t\sqrt z)}{\sqrt z}\right|_{z=1}.
$$
其在 $u>0$ 的 Laplace 变换是 $(u^2+1)^{-j}$。$g_j$ 是次数至多 $j-1$ 的多项式乘正弦、余弦之和。在零端 $O(t^{2j-1})$。先加 $e^{-\epsilon t}$ 后积分 $g_j G$，得到 $\int ((u+\epsilon)^2+1)^{-j}d\rho_X$，绝对换序可由 $G$ 的上盖保证。$\epsilon\downarrow0$ 用支配收敛。

在 $t\gtrsim L\ge2$ 取一枚光滑大端截断，$\epsilon\ge0$ 时各二幂段反复对正弦余弦积分分部。频率固定为一，任意 $k$ 阶给 $C_k t^{-k}$ 相对费用上盖，因 $e^{-\epsilon t}$ 所有对数导数一致有界。故尾积分于 $G,G_*$ 及上述邻近 $v$ 都一致为 $O_n(L^{-n})$，任意 $n$ 成立。这里 $L$ 截断在 $[L,2L]$ 内光滑过渡，不能改成锐截。这也允许在 $v$ 上求导。其余 $t\le2L$ 用 $G_*$ 的精细上盖，故两个 $N_{j,X}$ 的流导数都至多
$$
                         C_n (L^5 H(X)+ L^{-n}).
$$
取 $L=\max(2,H^{-1/(n+5)})$，$H=0$ 时直接送无穷，选 $n/(n+5)>r$ 即得 (2)。

## 正部与负部

由[范数稿 (1)](variance.md)，$2\partial e=e+\partial\delta-E$，三者在 $z=1$ 对切线有共同界。后者从 $0<\delta<3$、$0\le A\le1$ 和 $V$ 的显式式子可见。由换单位，各 $z>0$ 仍有同一界。将方程乘 $z^{-1/2}$ 后向无穷积分即得
$$
   \boxed{\quad
        e_X(z)=\frac12\int_1^\infty
             [E_X(zt)-\partial\delta_X(zt)]\,\frac{dt}{t^{3/2}}.
         \quad}                                                     \tag{3}
$$
由 (2)、伸缩不变和 $E\ge0$，$e_X(1)_-$ 可积，任一 $z>0$ 的负部积分相同。

令 $L_X(s)=2\int_0^1P_X(s,w)dw$。实线段上盖给 $\int |L_X(1)|dm<\infty$，所以
$$
   \int\left|\int_0^\infty s^6 e^{-s^2} L_X(s)\,ds\right|dm<\infty
$$
由 $L_X(s)=K_X(s)L_{\sigma_{\log s}X}(1)$、滑动幂及不变性直接得到。08 压力稿 (2) 给出内积分恰为
$$
                   \sqrt\pi\int_0^\infty z^{5/2}e^{-z/4}
                                     N_X(z)e_X(z)\,dz .              \tag{4}
$$
$N_X(z)\le C(z^{-3+\delta_-}+z^{-3+\delta_+})$ 由磁谱上盖。因此 (4) 通量在 $e$ 的负部上双重绝对可积，正部也绝对可积。$1\le z\le2$ 时 $N_X(z)$ 有共同正下界，伸缩不变给 $\int e_X(1)_+dm<\infty$。由 (3) 再得 $E_X(1)$ 可积。按[端点平衡 (6)–(7)](../balance/return.md#正性和较弱的端点条件)作用于 $\delta_X(1)$，(2) 的积分为零，故 (3) 给 (1) 中的等式。

## 排除零值

若积分为零，非负性、伸缩不变与可数正参数的稠密性给 $E_X(z)=0$ 对 $m$ 几乎每枚切线的所有 $z>0$ 都成立。$E$ 在 $z$ 的连续性可直接用 (1) 的导数表达。由范数稿首行，$e_X(z)=0$，故 $\partial\delta_X(z)=0$。因而 $N_X(z)=c z^{\delta-3}$，其中 $0<\delta<3$ 为常数。$(u^2+z)^{-3}$ 的 Laplace 表示及两次唯一性给 $d\rho_X=c' u^{2\delta-1}du$。由严格滑动幂 $\delta+1/2\in[\alpha,\beta]$，且 $K_X(s)=s^{-1-2\delta}$。在 (4) 中全部参数的 $e$ 都为零，故 t16w 调和矩 (2) 取 $D=\delta+1/2$ 时正好取等，严格性使整场固定。这与 $m$ 只在非固定部分矛盾，得 (1)。

这里以 $E$ 的定义读 (1) 只需内部质量、真实长度及选择端输入。最后一项的物理解释需另加[单磁输入](magnetic.md)的无减项色散和[零壳排除](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)。没有对 $X$ 使用不变概率下的磁权齐次公式。
