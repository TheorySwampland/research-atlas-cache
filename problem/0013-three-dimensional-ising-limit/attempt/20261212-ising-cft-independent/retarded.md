# 前向靶分布的因果割域

取[连通靶分布 (1)–(6)](target.md)，仍用 $b,d,\Delta$ 及空间变换 $e^{-ikx}$。定义
$$
     R(t,x)=i\mathbf1_{t>0}\big(W(t,x)-W(-t,-x)\big),
 \qquad
     B(q)=\big(\mu^2-(q-\Delta/2)^2\big)
               \big(\mu^2-(q+\Delta/2)^2\big)\widehat R(q).
 \tag{1}
$$
此处 Minkowski 平方为 $\nu^2-k^2$，Fourier 的时间号为 $e^{i\nu t}$。尖时空间配对连续，故可以先对**原场**乘时间指示，再在分布上用两份波算子。没有把两份场先求导再任意删掉等时项。以下也用 $B(\nu,x)$ 表仅沿时间变换、空间尚未变换的版本。

## 一维能量的延拓

对 $\operatorname{Im}\nu>0$，按因果支撑作 $\widehat R(\nu,x)$；对下半平面用 $-i\mathbf1_{t<0}$ 乘同一交换子。两者在
$$
          \mathcal O_d=\mathbb C\setminus
                    \big((-\infty,-d]\cup[d,\infty)\big)
$$
组成同一全纯的空间分布。对 $|\operatorname{Re}\nu|<d$ 有
$$
       \boxed{\qquad
          \widehat R(\nu,x)=
             \int_0^\infty e^{\nu s}W(-is,x)\,ds+
             \int_0^\infty e^{-\nu s}W(-is,-x)\,ds .
                    \qquad}
 \tag{2}
$$
右边为 Wick 旋转后的两种时间序，外粒子的夹入仍按相对中心计。以下给出旋转处的估计，特别保留 $x$ 窗心的多项式代价。

对 $W(t,x)$ 先配固定空间窗，得连续、至多多项式增长的时间函数 $w(t)$，其频率支于 $[d,\infty)$。故可乘 $e^{-s\lambda}$ 作下半时间平面的延拓，$w(t-is)$ 的大 $s\ge1$ 上盖为
$$
          C (1+|t|+s)^C e^{-d s}
$$
乘一个空间测试半范数。的确在频率端取光滑截断，等于一在 $[d,\infty)$，过渡带取在 $[d-1/s,d]$，温和分布半范数只损失多项式。$0<s<1$ 时可将乘子换成 $e^{-s|\lambda|}$ 在原点固定小邻域做光滑修正。在 $\lambda\ge d$ 保持不变，取 $d$ 的共同正下界。逆变换核在 $|t|\le1$ 是 Poisson 核加一致有界修正，在 $|t|\ge1$ 有任意固定阶一致反幂上盖，由修正后的乘子高阶导数的一次可积性。故以 $w$ 卷积时至边连续，有相同的固定多项式上盖。对空间测试保留[靶分布稿](target.md)的局部半范数及窗心的多项式。

在上半平面且 $|\operatorname{Re}\nu|<d$，$i\int_0^\infty e^{i\nu t}w(t)\,dt$ 的路径转到负虚轴。前面的 $i$ 抵消 $-i\,ds$，大弧按 $e^{-\operatorname{Im}\nu\operatorname{Re}t-(d-\operatorname{Re}\nu)|\operatorname{Im}t|}$ 控制。项 $-i\int_0^\infty e^{i\nu t}W(-t,-x)\,dt$ 用相反转向，得到 (2)。下半平面同理。对靶动量在实小紧片取任意固定阶导数也成立，$\nu$ 的紧集须保持与该片的频谱切口有正距。

当两靶端均先作波包测试时，$W(-is,x)$ 由
$$
      e^{b s}\,
       \langle p'|\phi_L(0,x/2)e^{-sH}
                     \phi_L(0,-x/2)|p\rangle
 \tag{3}
$$
减三份相应配对给出。确实在严格正 $s$ 由[锐时能量 (1)](thin-field.md)与两端的紧能量支撑，内场作用在这样的波包向量上可用谱演算；各外能量的因子分给相应波包。真空及两条单粒子配对分别同样延拓。与 (2) 的延拓相等，由时间分布的 Fourier 支撑唯一性。此处意为整个表达式先在实 $s>0$ 取所给谱乘子再配外波包，未将时间增长因子与固定波包的全谱混同。

## 支撑给出的粗管

固定 $h$ 支在 $[-1,1]$，令 $h_n(x)=h(x-n)$，$n\in\mathbb Z$，$N_n=(|n|-1)_+$。存在固定阶数 $M$，使
$$
 \boxed{\begin{split}
  |\langle B(\nu,\cdot),h_n\rangle|
     &\le C\,\|h\|_{C^M}(1+|n|+|\nu|+\delta(\nu)^{-1})^M
                                    e^{-N_n|\operatorname{Im}\nu|},\\
       \delta(\nu)&=\operatorname{dist}(\nu,\mathbb C\setminus\mathcal O_d).
 \end{split}}                                                       \tag{4}
$$
上盖一致于小靶动量紧片，任意固定阶靶导数允许改变 $M$。因果支撑及尖时多项式上盖直接给将 $\delta$ 换成 $|\operatorname{Im}\nu|$ 的版本，对 $B$ 只需将空间微分送到测试。当 $|\operatorname{Im}\nu|\ge 1/(1+|n|)$ 或 $|\operatorname{Re}\nu|\ge d$，这已足够。余下若 $|\operatorname{Im}\nu|\ge d-|\operatorname{Re}\nu|$，则它与 $\delta$ 可比；否则 (2) 的直接估计用 $d-|\operatorname{Re}\nu|$ 代价即可，因指数因子至多损失常数。故 (4) 在整个割域成立。

真空及交换配对的扣除用于得到频谱间隔 $d$。因果支撑则来自三份被扣配对合计在交换两内腿时不变。两者在此次延拓中分别使用。
