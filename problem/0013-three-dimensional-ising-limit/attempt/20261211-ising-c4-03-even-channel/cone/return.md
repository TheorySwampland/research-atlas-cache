# 两次半面估计把远尾退到对数距离的平方根

ising-max-03，Lacia。用[更大幂次尾 (1)–(3)](farpower.md)（`e9eaa318`，Git blob `abcdaaa4f76f`）及其中全部候选前件。宏观横单位为 $S_i$，原点为新增份中心。保留新增份原 $a$ 谱紧及宏观内盘乘法逼近，其余不要求新增份的真 $Q$ 谱紧。

## 结论

对每个固定 $d,\epsilon>0$，
$$
   \boxed{\qquad
    \left\|\mathbf1_{\{H^{(0)}_{y^2\mathbf1_{|y|\ge S_i r_i}}>d\}}Y_i\right\|
                  \to_\omega0,\qquad
                r_i=\exp(\epsilon\sqrt{\log S_i}) .
          \qquad}                                                   \tag{1}
$$
这里 $y$ 是原单位。与更大幂次稿相同，先把真实谱投影读出，再撤局域替代；不要求原波的该荷期望一致可积。

## 第一次　让阻尼随指标变大

用前稿的 $x_i$ 和 $\delta$，$A_i=\log r_i$。前稿实边 (3) 和粗上盖给任意 $\ell\ge1$，在 $\ell\le t\le 2\ell$，$r\ge r_i$，
$$
   \log G_r[e^{-t a}x_i]
       \le C_{\delta,g}-\eta\log r+
         C'\left(\frac{\delta}{\ell}+\frac{\ell}{r^\kappa}\right)
                                      (\log S_i+\log r).
                                                                    \tag{2}
$$
常数 $C'$ 可独立于小 $\delta$。确实两段未受实边控制的调和测度分别至多 $C\delta/t$ 和 $Ct/r^\kappa$，常数费用可先取上盖 $C_{\delta,g}$，不放入对数的系数。零配对时左边读负无穷。

令 $\ell_i=K \delta\log S_i/A_i=K\delta A_i/\epsilon^2$，$K$ 为充分大绝对常数。每个固定 $\delta>0$ 下 $\ell_i\to\infty$。在 (2) 第一项损失至多 $C' A_i/K+o(1)\log r$，第二项损失一致为 $o(1)$，故配对至多 $C_{\delta,g}r^{-\eta/2}$。从 $r_i$ 起按二幂求和，得对 (1) 中同一个谱投影 $J_i$，
$$
               \sup_{\ell_i\le t\le2\ell_i}
                     \|J_i e^{-t a}x_i\|
                        \le C_{\delta,d} e^{-\eta A_i/4}.            \tag{3}
$$
此时不能直接撤阻尼，$t$ 已随列趋于无穷。

## 第二次　只对谱投影作延拓

考虑 $J_i e^{-z a}x_i$ 在右半面的全纯向量，范数上盖为二。删去实线段 $[\ell_i,2\ell_i]$，以 (3) 为这段两岸的上盖。对任意固定 $t_0>0$，从 $t_0$ 看到该段的调和测度至少为 $c t_0/\ell_i$。例如按 $\ell_i$ 缩放，删去 $[1,2]$；从 $1/2$ 半圆的中间闭弧看狭缝的调和测度有正下盖，由正调和函数的内点正性及紧性。右半圆内，以这段弧内的光滑非负边值、余处零作下比较，其在正实轴 $x\downarrow0$ 的值至少为 $c x$，由向左半圆作奇延拓后圆盘 Poisson 公式的一阶项即可。对每个单位测试用两常数定理，故有
$$
        \limsup_\omega\|J_i e^{-t_0 a}x_i\|
           \le 2\exp(-c' t_0 \epsilon^2/\delta).
$$
这里固定 $\delta$ 后再取列极限，故 (3) 的常数不影响指数。取 $t_0=\sqrt\delta$ 后让 $\delta\downarrow0$，由更大幂次稿 (2) 得 (1)。本步没有把 $\ell_i$ 与 $a$ 的非紧部分交换为恒等。

**尚余范围。** 任一未被[近处稿 (1)](near.md)和 (1) 控制的横尺度，若按单列读出，只需考虑 $\log(|y|/S_i)\to+\infty$ 且为 $o(\sqrt{\log S_i})$。这不排除二阶矩分散在此窗内许多环上。
