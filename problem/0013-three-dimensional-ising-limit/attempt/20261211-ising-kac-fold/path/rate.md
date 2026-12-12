# 预定终端纵宽后同时支付各个齐次质量幂

Lacia。条件与记号同[缩窗稿 (1)–(8)](shorten.md)，包括题定模型、无穷多阶系数恒一和所引候选输入。仍固定 $\delta<s<1/2,\ 0<\theta<1,\ A>0$。本文的 $N$ 只表示终端纵宽。在[加权交换稿](window.md)和每一步缩窗中以 $T\ge N$ 代该稿的 $N$。

## 结论

在缩窗稿 (1) 中可对同一个 $w=w_N$ 再要求
$$
    \boxed{\qquad
      \|M^q w\|\le C_q N^{-\kappa(q-\delta)}
                             e^{-A(\log N)^\theta}
                         \qquad(\delta<q\le s) .
          \qquad}                                                   \tag{1}
$$
$\kappa>0$ 与 $N,q$ 无关。还可以要求
$$
     \boxed{\qquad
           \mathbf1_{\Lambda\le 2N^\kappa} w=w,\qquad
                  \|w\|\le C N^{\kappa\delta}\log(3+N).
            \qquad}                                                 \tag{2}
$$
在 (2) 加入后，(1) 中的 $\kappa$ 须换为任一固定较小正数。两式均不用原近零列的普通范数上盖。

## 交换式的第二质量坐标

记 $\chi_D=\chi(\Lambda/D)$。沿用[前稿 (1)–(2)](window.md)的 $K_T=\chi_{T^d}T_T\chi_{T^d}$ 和 $W$。由[同稿 (4)](window.md)，有某个 $\nu_2>0$ 使
$$
      \|[M^s,K_T]v\|\le C T^{-\nu_2}\|Wv\|
                              \qquad(v\in\operatorname{Dom}M^s).
                                                                    \tag{3}
$$
确实 $M^s$ 的余弦积分换去 (6) 中的 $\rho$，仍有一个正幂。将 $d$ 取充分小使此幂超过 $d\delta$。在 $D=T^d$ 处，端点交换子给 $C D^{\delta-s}\log(3+D)$。具体当它作用于 $T_T\chi_D v$ 时，$\Lambda\le4D$ 的输入按前稿末节控制 $W$ 权；余段只用余弦参数 $\ge2D$，所以费用为 $C D^{-s}\|T_T\chi_D v\|$。这给 (3)。$\nu_2$ 可独立于 $\rho$ 中的指数常数 $C_0$。

选 $0<\ell<\nu_2$，把图改成
$$
    \|v\|_{\mathcal G_N}^2
          =\|Wv\|^2+\|\rho(M)v\|^2+N^{2\ell}\|M^s v\|^2 .
$$
$N$ 在整段迭代中固定。$D_\epsilon$ 改用后两份图坐标的平方和加 $\epsilon(1-J^*J)$，$J$ 的定义不变，伴随取在新图中。由于 $T\ge N$，第三坐标与 $K_T$ 的交换费用至多 $C T^{\ell-\nu_2}$，可吸收到前稿的 $e_T$ 中。因此该稿 (2) 的全部结论保持，常数与 $N$ 无关。

在每个固定 $N$ 下，初始 Rayleigh 商的构造只需再用远参考波
$$
      \limsup_i\|M^s\chi_L b_i\|\le C L^{\alpha-s},
                                    \qquad \alpha\le\delta<s .
$$
由[远参考 (5)](../../20261211-conformal-locality/marginal/far.md)的两式插值即可。先取 $L$ 充分大支付 $N^\ell$。在一次减半的反例序列中，缩窗稿 (3) 仍给同一组普通质量和长度上盖，因为第三坐标只加在缺额上。整个提取与谱段交换证明的常数不变，适用于反例中终端参数也随序列改变、但不超过当前宽度的情形。于是按该稿 (8) 下推，取得普通向量 $v$，满足缩窗稿 (1) 及
$$
              \|\rho(M)v\|+N^\ell\|M^s v\|
                                      \le C e^{-2A(\log N)^\theta}.
$$
这里一开始已将精度参数换成 $2A$。对任意 $\delta<q<s$，在 $q_0=(\delta+q)/2$ 与 $s$ 之间插值，前稿有 $m^{q_0}\le C_q\rho(m)$。$s$ 坐标的插值权为
$$
                         \frac{q-\delta}{2s-q-\delta}
                         \ge\frac{q-\delta}{2(s-\delta)} .
$$
故 $\kappa\le \ell/(2(s-\delta))$ 时得 (1)。此处对 $q$ 只换上盖，不再选取向量。

## 最后的真长度截断

若要求 (2)，取 $w=\chi_{N^\kappa}v$，可先放大 $C_0$ 并相应提高迭代精度。$Jw=Jv$ 对充分大的 $N$ 成立，故全部慢纵检验不变。[长度交换 (3)](window.md) 使 $\rho$ 图仍有缩窗稿 (1) 所需精度，因 $C_0\kappa^\theta$ 可预定得比 $2A$ 大。对固定 $q$ 用同稿 (4) 另付
$$
             C_q N^{-\kappa(q-\delta)}\log(3+N).
$$
将 (1) 的幂改为任意固定 $\kappa'<\kappa$ 后，$\theta<1$ 使这项仍受所列上盖，$C_q$ 可改变。普通范数由 $W$ 和支撑直接给出。这里的长度截断未把 $M$ 改成硬上截断。
