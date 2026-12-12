# 实际单位的振子和短长度算子范数

固定题定三维临界磁切线 $X$。用本端[单磁支撑 (1)–(3)][scalar]、02 [内部二次型 (1)–(3)][internal]、07 [正紧质量的换元][ratio]及其候选前提。下面的振子直接用原质量平方，不要求 02 [辅助振子 (1)][oscillator]的齐次能量可比性，也没有先取伸缩平均。使用翻号奇空间，或同时保留偶空间的 $b>0$ 部分。

## 两种权

记 $M$ 为内部质量，$\kappa=\Lambda^2$ 为真实长度平方，$J$ 是单磁嵌入，$m$ 是其输入质量变量。记
$$
 \begin{gathered}
    n_X(s)=\frac{K_X(1/s)}s,\quad m_X(s)=\sqrt{n_X(s)},\quad
    P_t=\mathbf1_{\{M\le t\}},\quad
    X^{[s]}=X(\,\cdot\,/s)/\sqrt{K_X(1/s)},\\
    h_s(v)=\frac{\|Mv\|^2}{2s^2}
                 +\frac{s^2}2\|\Lambda v\|^2,\qquad
    g_X(s)=\inf_{\|v\|=1} h_s(v).
 \end{gathered}
$$
两项都有限的向量为共同型域。令 $D_t=(1+M^2/t^2)^{1/2}$。当 $0<t\le r$ 时，$m_X(t)/m_X(r)$ 介于 $c(t/r)^{\delta_+}$ 与 $C(t/r)^{\delta_-}$ 之间，$0<\delta_-=\alpha-1/2\le\delta_+=\beta-1/2<1/4$。换到 $X^{[r]}$ 后 $M,\Lambda$ 变成 $M/r,r\Lambda$，$m_{X^{[r]}}(t/r)=m_X(t)/m_X(r)$。

正权磁波及其非负差为
$$
 \begin{gathered}
      U_s=J[e^{-m^2/(4s^2)}],\qquad
      W_s=e^{s^2\kappa/2}U_s,\qquad
      e_X(s)=h_s(W_s)/\|W_s\|^2-g_X(s).
 \end{gathered}
$$
对所有 $X$ 和 $s>0$ 一致有
$$
 \boxed{\quad
     \|W_s\|\asymp m_X(s),\qquad
     \frac{d\log\|W_s\|}{d\log s}
           =\frac{h_s(W_s)}{\|W_s\|^2}=g_X(s)+e_X(s)\le C .
       \quad}                                                       \tag{1}
$$
负权作用于任意低质量波。对每个 $\sigma>\delta_+$，在 $0<t\le r$ 一致有
$$
 \boxed{\begin{aligned}
    c\frac{m_X(t)}{m_X(r)}
     &\le \|\mathbf1_{\Lambda\le 1/r} P_t\|
      \le 2^{\sigma/2}\|\mathbf1_{\Lambda\le 1/r}D_t^{-\sigma}\|\\
     &\le C_\sigma\exp\left(-\int_t^r g_X(s)\,\frac{ds}s\right)
      \le C'_\sigma\frac{m_X(t)}{m_X(r)}
                  \exp\left(\int_t^r e_X(s)\,\frac{ds}s\right).
 \end{aligned}}                                                    \tag{2}
$$
因此沿需要的区间，只要该非负差对数积分有共同上盖，就是磁量级的双边界。若只知积分在长区间上一致为 $o(\log(r/t))$，上盖可多付任一固定小幂 $(r/t)^\epsilon$。另有[单方向扣除](hidden.md)的判据，不要求 (1) 中的非负差小。

## 长度截断

对足够光滑的实长度窗 $F(\Lambda)$，这里先取光滑紧支、零附近为偶函数，二次型给
$$
 \begin{aligned}
   \|M F(\Lambda)v\|^2
     &=\Re\langle M^2v,F(\Lambda)^2 v\rangle+
                      \|F'(\Lambda)v\|^2,\qquad v\in\operatorname{Dom} M^2,\\
   \|M(\sin\vartheta)(\Lambda)v\|^2+
   \|M(\cos\vartheta)(\Lambda)v\|^2
     &=\|Mv\|^2+\|\vartheta'(\Lambda)v\|^2,
                  \qquad v\in\operatorname{Dom}M .
 \end{aligned}                                                      \tag{3}
$$
第二式可用光滑实 $\vartheta$，在零附近及在无穷端各取常数。推导时以 $\kappa$ 作变量，对 $e^{ix\kappa}$ 的二次共轭式做两次差，按 Fourier 积分即得平方梯度 $4\kappa |dF/d\kappa|^2=|F'(\Lambda)|^2$，零点按偶性取零。先在共同型域中读第一项为 $\Re\langle Mv,M F(\Lambda)^2v\rangle$。该域在质量图中稠密，见 08 [径向型的核][connection]。用互补的 $\sin,\cos$ 得第二式，亦能把任意一枚 $F$ 先除以大于上确界的常数写成正弦，故按图连续性延至所述质量域。常数加紧支的窗同理。对 $F=e^{-s^2\Lambda^2/2}$，用大端截断在一致范数和一阶导数上一同逼近，(3) 仍成立。

令 $W_s$ 暂加紧支长度截断。要去截断，在新单位 $X^{[s]}$ 只需处理 $s=1$。参考余弦原像是常数乘 $e^{-l^2}$，对 $M^2 U_1$ 只多一个二次多项式。按[单磁稿的余弦分片][scalar]，在 $l\in[j-1,j+1]$ 的光滑分片上用两次分部，每一波范数都由 $C(1+j)^C e^{-(j-1)^2}$ 上盖，长度支于 $[0,j+1]$。首段按偶延拓。故任意固定 $c_0<1$ 有
$$
       \|e^{c_0\kappa}U_1\|+\|e^{c_0\kappa}M^2U_1\|\le C_{c_0}.
$$
对任意多项式磁因子亦成立。由 (3) 作用于大端两截断之差，$W_s$ 在质量图收敛，长度图亦然。第一槽中的 $M^2U_s$ 与第二槽中的 $e^{s^2\kappa}U_s$ 的配对按各自分半权理解。因而
$$
      \|M W_s\|^2
       =\Re\langle e^{s^2\kappa/2}M^2 U_s,W_s\rangle+
                       s^4\|\Lambda W_s\|^2 .
$$
在 $s$ 的足够小邻域，余弦上盖允许在正权下作一次普通范数微分，$\partial_{\log s}U_s=M^2 U_s/(2s^2)$。于是微分 $\log\|W_s\|$ 就得到 (1) 的等号。质量测度满足
$$
                      \rho_X([0,T])\asymp m_X(T)^2 .                \tag{4}
$$
上界由 Laplace 式在 $1/T$ 读取，下界改在 $A/T$ 读取，$M>T$ 的尾至多 $C e^{-A/2}m_X(T)^2$，而全部积分至少 $c A^{-2\delta_+}m_X(T)^2$，固定 $A$ 充分大即可。这也给 $\|W_s\|\ge\|U_s\|\gtrsim m_X(s)$。其余一致上盖由单位尺度的正权界及换元给出。$g_X(s)$ 是连续函数，因 $h_s$ 与 $h_{s'}$ 之比在型域上一致夹于 $e^{\pm 2|\log(s/s')|}$ 之间。

## 负权和反向积分

固定 $\xi=P_t\xi$，$\|\xi\|=1$。置 $F_s=e^{-s^2\kappa/2}\xi$，$p(s)=\|F_s\|$。由 (3)，
$$
 \begin{aligned}
   \frac{d}{d\log s}p(s)^2
      &=-2 h_s(F_s)+s^{-2}\Re\langle M^2\xi,e^{-s^2\kappa}\xi\rangle,\\
   \frac{d}{d\log s}p(s)
      &\le-g_X(s)p(s)+\tfrac12(t/s)^2 .
 \end{aligned}                                                      \tag{5}
$$
第一式的直接导数是 $-2s^2\|\Lambda F_s\|^2$。第二式用 $\|e^{-s^2\kappa}\xi\|\le p(s)$。乘积分因子 $\exp\int_t^s g_X$，由 (1) 它不超过 $\|W_s\|/\|W_t\|\le C(s/t)^{\delta_+}$。故误差可积，得到
$$
              p(r)\le C\exp\left(-\int_t^r g_X(s)\,\frac{ds}s\right).
$$
在 $\Lambda\le1/r$ 上负权至少 $e^{-1/2}$，即得硬质量窗的上盖。对 $D_t^{-\sigma}$ 的大端按 $2^jt<M\le2^{j+1}t$ 分片，各片在上盖中相对于硬窗多付至多 $C2^{(j+1)\delta_+}$，这是同一积分因子估计。若上端已超过 $r$，直接用算子范数一，仍满足该式。再乘 $2^{-j\sigma}$ 求和即可。最后一项由 (1) 相减得到。

取实偶 Schwartz 函数 $f(0)=1$，余弦原像支于 $[-1,1]$，且 $f\ge1/2$ 于 $[0,1]$，用充分窄的偶光滑概率核即可。令 $v=J[f(m/r)]$。它支于 $\Lambda\le1/r$，由 (4) 有 $\|v\|\le C m_X(r)$，$\|P_t v\|\ge c m_X(t)$。在伴随次序检验即得 (2) 下界。

## 两段之间

还可只查一次粗小量。写 $T_X(t)=\|\mathbf1_{\Lambda\le1}D_t^{-1}\|$，对 $s,t\in(0,1]$、$t\le1/2$，有
$$
             T_X(ts)\le C T_X(t)T_{X^{[t]}}(s).                    \tag{6}
$$
令 $\|D_{ts}v\|=1$，取 $\chi=\sin\vartheta(t\Lambda)$ 在 $t\Lambda\le1/2$ 为一，在 $t\Lambda\ge1$ 为零，$\vartheta$ 光滑且在两端取常数。则 (3) 第二行给
$$
       \|D_t\chi v\|^2\le s^2+(1+\|\vartheta'\|_\infty^2)
                    \|\mathbf1_{\Lambda\le1/t}v\|^2
            \le s^2+C T_{X^{[t]}}(s)^2 .
$$
由 (2) 下界第一项也受第二项控制。再用 $\mathbf1_{\Lambda\le1}\chi=\mathbf1_{\Lambda\le1}$ 证 (6)。

在任一换元不变的切线族上取上确界 $T(t)$。以下三项等价。

* $T(t)\le C t^\epsilon$ 对某个 $\epsilon>0$ 成立。
* $\liminf_{t\downarrow0}T(t)<1$。
* $\inf_X g_X(1)>0$。

第三项由 (2) 推第一项。若第三项失败，单位向量可使 $\|Mv\|+\|\Lambda v\|$ 任意小，故 $T(t)=1$ 对每个固定 $t$，这证第二项推第三项。另若只有 $\|\mathbf1_{\Lambda\le1}P_t\|$ 的某个共同上盖严格小于一，同样足够。更精确地，固定 $t_0$，若这份上盖为 $\rho<1$，则
$$
                    g_X(1)\ge\frac{t_0^2(1-\rho)^2}{2(1+t_0^2)} .
$$
确实 $1\le \rho+\|\Lambda v\|+\|Mv\|/t_0$ 对每个单位向量成立。

**边界。** 逐条切线上排除 $\ker\Lambda$，甚至逐个输入的短长度投影强趋零，都没有给上述一次算子范数小量。若第三项失败，则可在一列切线上选单位向量使 $M,\Lambda$ 同时趋零，按 07 [近单点零质量列 (1)–(2)][low]，其 $|MS|$ 须逃出每个固定带。这里没有删去该可能性。

[scalar]: ../light/scalar.md
[internal]: ../../20261211-ising-c4-02-entropy/review/internal.md
[connection]: ../../20261211-ising-c4-08-even-spectrum/ward/connection.md
[ratio]: ../../20261211-ising-c4-07-radial-comparison/pole/ratio.md
[oscillator]: ../../20261211-ising-c4-02-entropy/loss/oscillator.md
[low]: ../../20261211-ising-c4-07-radial-comparison/commutator/low.md
