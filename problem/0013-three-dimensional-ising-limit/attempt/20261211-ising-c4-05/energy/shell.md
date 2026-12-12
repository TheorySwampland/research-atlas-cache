# 实预解和相位窗的高角频率

**ising-05 第四批，Lacia，2026-12-12 UTC，条件证明。** 采用[四次临界尾 (1)–(5)](quartic.md)、[实时间远端型 (1)–(3)](border.md)、[原点测量 (1)](origin.md)与所列候选输入。固定实际切线 $X$。本页先固定动量窗，角指标单独趋于无穷。无须把动量原点当成可微点。

## 远端谱

写 $u=(1+m^2)^{-1}$，$f(m)=uG(u)$，$G\in C^\infty[0,1]$。特别可取 $f_q=(m^2+q)^{-1}$ 或 $e^{-(a+it)m^2}$。记 $\zeta_{\eta,f}$ 为单磁谱波 $\eta(p)f(m)$，$\eta\in C_c^\infty(\mathbb R^2)$。存在径向非负局部有限测度 $\sigma_{X,f}$ 满足
$$
       \boxed{\quad
       B_\infty(\zeta_{\eta,f},\zeta_{\gamma,f})
                 =\int\overline{\eta(p)}\gamma(p)\,d\sigma_{X,f}(p).
       \quad}                                                       \tag{1}
$$
这是由远标记的能量首项定义，系数使用 $j_X^\circ$ 的无参考窗单位。

确实按[远端型 (1)](border.md)，左边同时平移两槽不变，故可在一槽乘 $e^{ip\cdot x}$ 并移到另一槽乘其共轭。对 $x$ 积分，由固定动量紧集上的有限阶半范数连续性，可将任意光滑紧支乘子作同样的操作。于是左边只依赖 $\bar\eta\gamma$，例如将第一槽换成一枚在两包络支撑邻域为一的截断。不同截断给同一结果，因为可在它们都等于一的区域内再插一枚截断。所得分布对模平方非负，所以是正测度。具体对任意非负实测试 $a$，以在支撑附近为一的实截断 $\chi$ 乘 $\sqrt{a+\epsilon}$，模平方趋于 $a$ 于光滑紧支拓扑。旋转不变来自对应波的旋转。

## 固定动量的四次公式

对固定 $P>0$，
$$
     \int_{|p|\le P}\sum_{|j|\ge L}\|\Pi_j W(p)f\|^2\,d^2p
                       \le C_{P,f} L^{-4},\qquad L\ge1 .           \tag{2}
$$
取径向 $\eta\in C_c^\infty(\mathbb R^2)$，$h\in C_c^\infty(\mathbb R\setminus\{0\})$。有
$$
 \boxed{\begin{split}
     &\int |\eta(p)|^2\sum_j h(j/L)\|\Pi_j W(p)f\|^2\,d^2p\\
     &\qquad=\int|\eta(p)|^2\,d\sigma_{X,f}(p)
          \int j_X^\circ(|y|)\,h(p\cdot y^\perp/L)\,d^2y+o(L^{-4}).
 \end{split}}                                                       \tag{3}
$$
$\eta$ 支撑避开零点时，记 $\mathcal A_X(L)=\int_1^L r^6 j_X^\circ(r)dr/r\asymp\log L$。则
$$
 \boxed{\quad
   \lim_{L\to\infty}
      \frac{\displaystyle\int|\eta(p)|^2
                 \sum_{1\le|j|\le L} j^4\|\Pi_j W(p)f\|^2\,d^2p}
           {\mathcal A_X(L)}
        =\frac{3\pi}{4}\int |p|^4|\eta(p)|^2\,d\sigma_{X,f}(p) .
 \quad}                                                             \tag{4}
$$
对固定有限个质量窗，所有式子可按有界复线性组合使用，配对公式由极化给出。

写 $H=H_{\zeta_{\eta,f}}$，则 $\widehat H=\eta W f$。由[远端型 (2)](border.md)，$\|1_{|y|>R}H\|_2\le C R^{-2}$，对任一阶空间导数也成立，因只需在包络上乘 $ip$ 分量。特别 $H\in L^1$，按环带用 Cauchy 即得。取 $\eta$ 在 $|p|\le P$ 为一，内圆 $|y|<\epsilon L$ 用[四次尾稿的 Bessel 界](quartic.md#固定频带与高角指标)，外部区域用 Plancherel，得 (2)。

令 $h(a)=\int w(t)e^{ita}dt$。由径向包络与标架旋转，(3) 左边为
$$
           \int w(t)dt\int
                    \langle H(y),H(R_{t/L}y)\rangle d^2y .
$$
按四次尾稿 (5) 的单槽截断，限制到 $\epsilon L<|y|<A L$ 所付误差是 $O(A^{-2}L^{-4})$ 加指数小量，$\epsilon$ 固定充分小。此环带上两槽范数都是 $O_{\epsilon,A}(L^{-2})$，可先将 $t$ 限制到固定紧集。

对有界的固定位移 $v$，$H(y+v)$ 对应包络 $e^{ip\cdot v}\eta(p)$。按远端型 (1) 和 (1)，在上述环带，用
$$
           j_X^\circ(|y|)\int e^{ip\cdot v}|\eta(p)|^2
                                                  d\sigma_{X,f}(p)
$$
替换 $\langle H(y),H(y+v)\rangle$，绝对积分误差为 $o(L^{-4})$。现在把 $y/L$ 所在的固定环带分成直径最多 $\lambda$ 的有限小片，在每片以定值 $x$ 代 $y/L$，并取 $v=t x^\perp$。则
$$
              |R_{t/L}y-y-v|\le C_{t,A}(\lambda+L^{-1}) .
$$
第二槽的替换费用在全环带二次范数下至多 $C_{t,A,\epsilon}(\lambda+L^{-1})L^{-2}$。确实沿两参数点的线段积分一阶空间导数，每一插值映射在每片是同一个近恒等线性映射加一枚平移。取规则方格片，固定 $\lambda$ 后让 $L$ 充分大，位移有界，像片的重叠次数有绝对上盖。像仍在稍大的可比环带内。故可用上段空间导数的尾界。谱积分一侧则只用 $p$ 有界。依次送 $L$ 到无穷及 $\lambda$ 到零，得到可变位移 $v=t y^\perp/L$ 的替换式。还原 $t$ 与 $y$ 的积分同四次尾稿，证 (3)。用该稿四阶矩的二幂分割即得 (4)。

## 非退化的实预解族

存在与切线无关、支在固定正半径环带的径向包络 $\eta$，以及 $c,C,\gamma>0$，使
$$
 \boxed{\quad
   \left|\left\{q\in[1/2,2]:
       \int |p|^4|\eta(p)|^2\,d\sigma_{X,f_q}(p)\le t\right\}\right|
                       \le C t^\gamma,\qquad 0<t<1 .
 \quad}                                                             \tag{5}
$$
左边取实轴 Lebesgue 长度。特别每枚实际切线在任意正紧段只有有限个 $q$ 可能使 (4) 的系数为零。此外存在固定整数 $n$，使
$$
          \sum_{k=1}^n\int |p|^4|\eta(p)|^2
                               d\sigma_{X,f_1^k}(p)\ge c .         \tag{6}
$$

先取[四次尾稿 (1)](quartic.md)的正谱 $\sigma$。其总质量一致有界，半径 $\epsilon$ 的质量在小端有共同正下盖 $c\epsilon^{2\delta_+}$ 和上盖 $C\epsilon^{2\delta_-}$。选一个固定小半径，再选充分小的固定内半径，均匀地在两半径之间留下正质量。故可取上述径向 $\eta$ 使 $\int |p|^4|\eta|^2d\sigma$ 有共同正下盖。以下记 $\eta_1(p)=|p|^2\eta(p)$。波
$$
               \psi(p,m)=\eta_1(p)e^{-\sqrt{|p|^2+m^2}}
$$
的 $B_\infty$ 平方范数正是该积分。确实用水平权 $(2\pi)^{-2}\int e^{-ip\cdot x}\eta_1(p)d^2p$ 叠加高度一的磁点，在 $B_X^\circ$ 的平移核作 Fourier 变换即可。空间上先截断再用[复高度 (7)](tube.md)及该核有界性送极限。

函数 $\eta_1(p)e^{-\sqrt{|p|^2+1/u-1}}/u$ 在 $0\le u\le1$ 光滑，在零端平坦，因 $\eta_1$ 支撑避开 $p=0$。在支撑的稍大紧环带上将去掉 $\eta_1$ 后的函数按 $u$ 作光滑多项式逼近，例如用 $u=(1+\cos\theta)/2$ 后的余弦级数。任意固定阶的 $p,u$ 导数都收敛，在 $p$ 上按紧集一致，理由同[相位窗稿 (4) 后](phase.md)。乘回 $u\eta_1$，由[远端型稿末节](border.md#质量窗的延拓)在 $B_\infty$ 半范数下一致于切线逼近。故某个固定有限和 $\sum_{k=1}^n\eta_1(p)c_k(p)f_1^k$ 的半范数有共同正下盖。用 (1)、各 $c_k$ 有界和三角不等式得 (6)。

再将 $f_1^k$ 换为 $q=1$ 附近的正参数 $f_q$ 的有限差分组合，利用
$$
              \partial_q^{k-1} f_q|_{q=1}
                       =(-1)^{k-1}(k-1)!\,f_1^k .
$$
有限差分在上述 $G$ 的各阶半范数收敛，故有固定有限多枚 $q_i\in[1/2,2]$ 使
$$
     \max_i a_X(q_i)\ge c,\qquad
         a_X(q)=B_\infty(\zeta_{\eta_1,f_{\bar q}},
                                    \zeta_{\eta_1,f_q}) .
$$
此函数在 $\Re q>0$ 全纯且在紧集一致于切线有界，实轴上非负。于是存在固定 $N$ 和 $c'>0$，在 $[1/2,2]$ 上逐点有 $\max_{0\le k\le N}|a_X^{(k)}|\ge c'$。否则可取收敛子列与参数极限，极限全纯函数在一点所有阶导数都为零，与 $q_i$ 的正下盖矛盾。由多一阶导数共同上盖，固定长度的小区间上可选同一阶 $k$，下盖保持一半。$k=0$ 时小值集为空，$k\ge1$ 时用 $k$ 阶差商，得该段的小值集长度至多 $C_k t^{1/k}$。具体在长度为 $l$ 的小值集中能取 $k+1$ 枚点，间距至少 $l/(3k+3)$，其差商模至多 $C_k t/l^k$，而中值定理给下盖 $c'/(2k!)$。有限覆盖得 (5)。

(5)–(6) 给真实标架一族固定动量窗的严格四次矩系数。单独预解 $q=1$ 仍可能落在例外集。没有在 (3) 中将角指标与动量同时送到无穷，因而还未得到原点极限中位置二阶矩的符号。
