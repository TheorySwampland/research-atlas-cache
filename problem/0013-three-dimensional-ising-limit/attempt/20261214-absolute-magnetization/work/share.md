# 方差份额、磁窗律和实际电流

取[分档公式 (1)–(9)](partition.md)的原格量。$f$ 是有限非零非负格点权，$U=U_f$，$V=EU^2$。置 $K(t)=\log E e^{tU}$，$d(t)=K(t)-t K'(t)/2$，$S_c=1/d^{-1}(c)$，$\omega_f(dc)=2 S_c^2 dc/V$。

## 一个精确距离

以 $W=U/\sqrt V$，置 $k_f(t)=\log E e^{tW}$。有
$$
 \begin{aligned}
    w_f(c)&=\omega_f([c,\infty))=\mathcal N_c(W)^2,\\
    k_f(t)&=\inf_{c>0}\left(c+\tfrac12t^2 w_f(c)\right),\\
    \boxed{\quad\sup_{c>0}|w_f(c)-w_g(c)|
        =\sup_{t>0}\frac{2}{t^2}|k_f(t)-k_g(t)| .\quad}             \tag{1}
 \end{aligned}
$$
第一式据分档恒等式，第二式直接用 $c=k_f(t)-tk_f'(t)/2$ 取等。比较上确界的两个被优化函数给第三式的一个方向，比较下确界给另一方向。两窗口可以来自不同格距甚至不同图。压力一侧取到任意大实强度；只证明固定强度弱收敛时一般不能直接交换上确界。

对任意方差一、翻号对称、具有 Wick 上盖和射线 GHS 的窗极限，同样可先以 $\mathcal N_c^2$ 定义 $w$。它非增且连续，$w(0+)=1$，无穷端的剩余值对应 $[0,\infty]$ 上在无穷的质量。第二式对零曲率的情形用 $c\downarrow0$。对每个固定 $c$，$w$ 沿场律收敛的列收敛，由[上确界的一致截断](feedback-limit.md#上确界的传递)即可。于是所有正窗的 $\omega_f$ 在该紧化空间各自弱收敛等价于 C。正向直接，反向由 (1) 固定剂量的反演（只需 $0\le c\le k_f(t)+1$，在零点用统一的四阶展开）或取切线，并用[单频稿](shape.md)的非高斯定标恢复相对方差。更具体地，对任一方差一窗，$k_f(t)\ge\log(1+t^2/2)$，故 $w_f(c)\ge1-C\sqrt c$ 于零旁。

## 实际双流中的四标及以上质量

把 $tf$ 作为通向鬼点的场，抽两份独立空源电流，只按物理边对总电流分连通分量。记 $N_{2j}$ 是带恰好 $2j$ 个鬼边单位的物理分量数。由[同题正场稿 (3)](../../20261211-tangent-uniqueness/field/positive-field.md#有限图的场响应不等式)的首两式，
$$
       tK'(t)-t^2 K''(t)=E_t^\star\sum_{j\ge2}jN_{2j}.
$$
这里不使用该稿的反泡图下盖。换元 $c=d(t)$ 得
$$
 \boxed{\quad
   \omega_f(dc)=\frac{E_t^\star\sum_{j\ge2}jN_{2j}}{t^2 V}\,d\log t,
   \qquad
   w_f(d(t))=\frac{K'(t)}{t V}.
 \quad}                                                            \tag{2}
$$
右边第一式是换元后的测度等式。特别地，
$$
          V=\int_0^\infty E_t^\star\sum_{j\ge2} j N_{2j}
                             \,\frac{dt}{t^3}.
$$
此恒等式把高阶分量在不同剂量下的质量精确积分成零场二点。因为 $U$ 有界，$K'(t)/t\to0$，没有端点遗漏。若实场强度本身被用作横轴，改变窗口的标量单位会平移对数剂量；改用 $c$ 则 $\omega_f$ 对任何正标量倍严格不变。

## 原格的方向分解

在一个给定的有限非负窗内，定义联合概率
$$
    \Pi(i,dc)=\frac{2 S_c(f) f_i\,\partial_i S_c(f)}{Q(f)}\,dc .
$$
非负由 GHS，按站求和给 $\omega_f$。按 $c$ 积分给
$$
             \pi_0(i)=\frac{f_i(G f)_i}{Q(f)},                    \tag{3}
$$
即一对用 $f$ 加权的零场两点中随机一端的位置。为方便处理积分与导数，先在紧正区间积分，应用[分档稿 (3)](partition.md#方差的等距分解)前的梯度公式。$m_i(tf)/t$ 在零点趋于 $(Gf)_i$，在无穷端趋零，且 $\partial_i S_c(f)\ge0$，故单调取极限即可。

给窗作乘法扰动 $f_i(s)=f_i e^{s v_i}$。点表示在零处求导。由 Euler 齐次性和 (3)，
$$
      \dot{\log S_c}=E_\Pi[v\mid c],\qquad
      \dot{\log Q}=2 E_{\pi_0}v,\qquad
      \dot{\log(d\omega_f/dc)}=2(E_\Pi[v\mid c]-E_{\pi_0}v).
$$
故有精确分解
$$
  \boxed{\quad
     \frac14\int\big(\dot{\log(d\omega_f/dc)}\big)^2d\omega_f
       +E_{\omega_f}\operatorname{Var}_\Pi(v\mid c)
       =\operatorname{Var}_{\pi_0}(v).
  \quad}                                                          \tag{4}
$$
实际有限原格上 $v$ 任意带号，且无需沿整个路径统一有界。由[分档距离 (4)](partition.md#方差的等距分解)对两个各自方差一的窗作差商与 Fatou，(4) 的第一项还至多是
$$
                 \frac{Q(fv)}{Q(f)}
                 -\left(\frac{Q(fv,f)}{Q(f)}\right)^2.             \tag{5}
$$
这里 $fv$ 是点乘。$c$ 对应的条件位置概率与[反馈阈值](feedback.md)的场站概率不同，按隐式微分前者正比于 $f_i(m_i-(\Gamma tf)_i)$。这是对所有位置的一个共同概率分解，不需要为各个 $v$ 重选。

## 跨格距保留的约束

在同一原格上由 $f$ 作任意空间平移平均得到 $g$，则[分档稿 (6)–(9)](partition.md#一次空间平均的费用恰好是二阶损失)给
$$
   \sup_{t>0}\frac2{t^2}|k_f(t)-k_g(t)|
       \le\|\omega_f-\omega_g\|_{\rm TV}\le1-\frac{Q(g)}{Q(f)}.     \tag{6}
$$
例如同心高斯的热时间可以差任意多倍，完全在格上取格热核即无误差。$\omega$ 的概率差由同一模型二阶损失控制，但上盖可以接近一。由 (4) 还知，沿物理尺度的归一场律不动时，给定 $c$ 后某个位置读数的均值必须和无条件时相同。要由此求出 C，仍需控制非平凡的条件均值偏差在长区间上的积分。
