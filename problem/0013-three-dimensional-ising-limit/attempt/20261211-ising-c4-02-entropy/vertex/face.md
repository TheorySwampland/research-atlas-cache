# 固定倍数调制的单磁真空波

Lacia，ising-max-02。沿用[两侧截取](gate.md)的实际切线与候选前提，另用本端[全部自旋短长度 (1)](../glancing/uniform.md)（2442d899，Git blob 2778401f96a3）。单磁质量变量记 $n$，$J_X$ 为内部嵌入，$\Phi_X=J_X1$。令 $X_q=\sigma_{-\log q}X$，在其单位上 $h_{X_q}(s)=h_X(qs)/h_X(q)$。$c_U$ 表实际切线 $U$ 的短长度系数，$\mu_U(-1)=G_U(e^{-ix})$。位置 $Y$ 仍为外部横质心。

## 一枚函数

$w$ 为光滑实轴函数，允许复值，满足
$$
               |w^{(j)}(x)|\le C_j (1+|x|)^{-1-j}.
$$
用 $n\ge0,\ b>0$ 定义
$$
  \begin{aligned}
    w_b(n)&=w((1+n^2)/(2b)),\\
    A_U(w;b)&=c_U\big(\mu_U(-1)J_U[w_b]\big).
  \end{aligned}                                                     \tag{1}
$$
则 $A_U$ 定义良好，对所有实际切线有
$$
 \begin{aligned}
   |(b\partial_b)^j A_U(w;b)|&\le C_j'\min(1,b),\\
   H_-T_q(w)\Omega
       &= b\,g(Y)f(Y)\, A_{X_q}(w;b)\Phi_X
                       +O(q^{-\eta})\qquad\text{于 }\mathcal E_{-4}.
 \end{aligned}                                                      \tag{2}
$$
其中 $\eta>0$ 取短长度稿允许值。此处 $T_q(w)$ 只需真空腿，在有界动量矩形先按磁谱定义。横 Fourier 和外波测度采用[点型真空腿](../../20261211-conformal-locality/shellflux/point.md#真空腿)的同一约定。特别 (2) 用于 $m_+,m_-$ 及二者之和。

## 短长度系数与图误差

在原单位对 $\Lambda\le r$ 的内部奇波 $u$，短长度稿给
$$
 \begin{aligned}
       |c_X(u)|&\lesssim\|u\|/h_X(1/r),\\
 \|\mathbf1_{M\le s}\big(u-c_X(u)\Phi_X\big)\|
          &\lesssim (rs)^\eta \frac{h_X(s)}{h_X(1/r)}\|u\| .
 \end{aligned}                                                      \tag{3}
$$
第二行对 $rs>1$ 也成立，直接用第一行与滑动幂。式中 $s$ 是质量，不是能量。设 $d=\max(1,\sqrt b)$，$a_b=\min(1,b)$。偶函数 $w_b(dt)/a_b$ 满足共同的 $(1+|t|)^{-2-j}$ 导数上盖，对任意固定次 $b\partial_b$ 先作用于 $w_b$ 亦然。故 $w_b$ 可分为一列偶函数 $w_{b,l}$，$l\ge0$，在逆 Fourier 变量支于 $[-C2^l/d,C2^l/d]$，满足
$$
       |w_{b,l}(n)|\le C_N a_b\,2^{-Nl}(1+|n|/d)^{-2}.
$$
取归一逆 Fourier 变量的光滑二幂分割即可，远离原点的任意次导数由分部积分给快降，中心件用卷积。中心的逆变换无需在零光滑，可在稍大带内作近似单位卷积，再以质量二次范数收敛。

在原单位 $u_l=\mu_X(-q)J_X[w_{b,l}(n/q)]$，其中 $\mu_X(-q)=G_X(e^{-iqx})$。由单磁长度支撑及 $\mu$ 和 $\Lambda$ 对易，
$$
       \Lambda\le C2^l/(qd),\qquad
             \|u_l\|\lesssim_N a_b\,2^{-Nl}h_X(qd).
$$
(3) 与滑动幂给系数可和且换单位后正是 (1)，因为换单位把 $J_X[w(n/q)]$ 送成 $h_X(q)J_{X_q}[w(n)]$，系数反向除以 $h_X(q)$。逐项导数得 (2) 首行。把 (3) 余项求和，在 $M\le s$ 得 $C a_b(s/(qd))^\eta h_X(s)$。在 $s=1,2,4,\dots$ 各带应用 $E^{-4}$，用 $E\gtrsim 1+b+M$，$h_X(s)\lesssim s^{\delta_+}$，$\delta_+<1/4$，可在 $db/b$ 下再付外权 $b$。

还须核对提出调制后所用的内部波。先在 $T_q(w)\Omega$ 提出 $e^{iqY}$。余横频 $k$ 上是
$$
      \widehat f(k)\,
        J_X\!\left[w\!\left(\frac{n^2/q^2+(1+k/q)^2}{2b}\right)\right].
$$
在 $|k|\le q/2$ 把 $1+k/q$ 换成一，费用至多 $C|\widehat f(k)|\,|k| a_b h_X(qd)/q$。在余段可用不含 $a_b$ 的两份 $C|\widehat f(k)|h_X(qd)$。于是乘 $H_-$ 并用 $(1+b)^{-4}$ 后总误差为 $O(q^{-1+\delta_+})$。在余下项把 $g(Y+x)$ 换成 $g(Y)$，乘子差有 $C_g\Lambda$ 上盖（用 $p(|x|)\le\Lambda$），上述 $l$ 段求和给同阶误差。这样调制精确相消，$u_l$ 的 (3) 即给 (2)。

## 靠正侧的一枚平台

给 $0<b_1\le b\le b_2<b_0$。可取一个固定实 $m\in C_c^\infty((1/(2b_0),\infty))$，令
$$
          \sup_{U,\ b_1\le b\le b_2}
           |(b\partial_b)^j(A_U(m;b)-1)|\le\epsilon
                                  \qquad(0\le j\le j_0)             \tag{4}
$$
对指定的任意有限 $j_0$ 和 $\epsilon>0$。取低端从 $1/(2b_0)$ 与 $1/(2b_2)$ 之间升起，平台覆盖 $[1/(2b_2),D^2]$ 的邻域，高端以 $x/D^2$ 的固定光滑窗截断。$D$ 大时，$m_b(n)$ 是 $n/D$ 上共同光滑紧支的偶窗，$m_b(0)=1$。去掉 $\mu_U(-1)$ 时系数正是 $m_b(0)$，可直接按 (3) 的低质量极限取值。对差用
$$
                |1-\mu_U(-1)|\le\Lambda^2/2 ,
$$
这是内部一阶矩为零的结果。按上述分片把 $d$ 换成 $D$，每片多付 $C 2^{2l}/D^2$，仍可和。导数同理，故 (4) 可取 $O_{j_0}(D^{-2})$。此处允许加大上端一次，之后不随 $q$ 变化。
