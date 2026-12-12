# 有号质量线的位移反测

Lacia，ising-max-02。用[有号标架 (1)、(5)](line.md)（Git blob ecb35b78551b）和[共用磁列的上端 (1)](simple.md)（443cbe7e4d3e）。下文区分同一条线上的约束和实际内部长度的约束。先不要求真实模型。

## 一族精确解

在 $L^2(\mathbb R,dy)$ 的对偶有号质量坐标，取
$$
   f_0(m)=
       \begin{cases}
          m^{\delta-1/2} b_{\delta+1}(m),&m>0,\\
          -i e^{i\pi\delta}|m|^{\delta-1/2} b_{\delta+1}(|m|),&m<0 .
       \end{cases}
$$
其中 $0<\delta<1/4$。$b_{\delta+1}$ 为[零静止自旋稿 (1)](../origin/threshold.md)的归一 Bessel 核。令 $V_0$ 是 $f_0$ 的逆 Fourier 变换。它支在 $y\le1$。确实 $e^{im} f_0(m)$ 是上半面的二次 Hardy 边值，幂的支取 $0\le\arg m\le\pi$。也可先在幂上加正的衰减正则，把它写成支在非负频率上的单侧 Laplace 核，$e^{im}b_{\delta+1}(m)$ 用 $[0,2]$ 的 Beta 测度表示，乘积仍为非负频率，边值由 Bessel 上盖普通二次可积。

比[有号标架 (5)](line.md#一份实函数的积分等式)更强，对 $0<a\le1,\ |b|\le1-a$，
$$
      \int\overline{V_0(y)}\,a^{-1/2} V_0((y-b)/a)\,dy
                               =a^\delta\|V_0\|^2 .
$$
在质量坐标，两岸相位相消，左右和给 $\cos(b m)$。在参考 Hankel 坐标，$r^{2\delta} b_{\delta+1}(r m)$ 是区间 $[0,r]$ 的指标乘固定常数。$\cos(b m)$ 在参考长度上传递至多 $|b|$，并保持磁零点值，故此内积等于 $b=0$ 的值。后者直接由两个区间求出。

任意 $d_0>1$，令 $c=d_0-1$，
$$
          V(y)=d_0^{-1/2} V_0((y+c)/d_0),\quad
          f(m)=\sqrt{d_0}e^{icm} f_0(d_0 m).
$$
仍支在 $y\le1$，而且
$$
  \boxed{\qquad
       \int\overline{V(y)}\,a^{-1/2}V((y-b)/a)\,dy
                              =a^\delta\|V\|^2 .
       \qquad}                                                     \tag{1}
$$
因为新位移为 $(b+c(1-a))/d_0$，绝对值仍至多 $1-a$。因此即使不对位移正负取平均，Gram 和单向支撑都不区分这些解。其有号质量两份去相位后分别含 $e^{icm}$ 与 $e^{-icm}$。它们对正质量的两个函数不同。

## 为何不能直接拿到真实磁列上

若想把上述两份坐标精确放到[共用单磁空间](simple.md)中，第一份的共用质量函数将为
$$
                 C\,e^{icm}b_{\delta+1}(d_0 m),\qquad m>0 .
$$
它不是任何偶整函数在正轴上的限制，因为其整延拓在零点导数 $i c C\ne0$。违反共用质量低谱交 (1)。所以此反测只限制从直线 Gram 推两岸相同的做法。

还有一个不需正权的逐切线排除。若在任意一枚实际切线上，所有小 $r>0$ 的
$$
           J_X[e^{icr m}b_{\delta+1}(d_0 r m)]
$$
均在真实长度 $\le C r$，则由实共轭及相减有 $J_X[\sin(crm)b_{\delta+1}(d_0rm)]$ 在同带。任取偶 Schwartz 窗 $\chi$，余弦原像光滑支在 $[-l,l]$ 且 $\chi(0)=1$。乘 $\chi(M)$ 后除以 $cr$ 送 $r\downarrow0$，由支配收敛及传播，
$$
           v=J_X\chi,\qquad Mv=J_X[m\chi]
                      \quad\text{均在 } L_l^0.
$$
于是 $\cos(tM)v$ 和 $\sin(tM)v=\int_0^t\cos(sM)Mv\,ds$ 均在 $L^0_{l+|t|}$。对 $|t|<1$，$e^{itM}v$ 均在 $L^0_{l+1}$。正能量边界唯一性使全实轴均在该空间，故其中也含 $v$ 的每个有界质量截断。任意小正质量段都有非零截断，与 06 [短长度 (1)](../../20261211-c4-06-exterior-response/disk/short.md)在固定半径上 $O_l(h_X(u))=o(1)$ 的算子上盖矛盾。该论证需要短长度支撑在趋零的整列上，并且两份对应同一单磁函数的相反相位。未排除质量重数中的一般偏转。
