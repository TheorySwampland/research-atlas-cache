# 同一方向上接续比值接触

本端 ising-09，Lacia。候选推导。接[接触叶 (1)–(6)](pulse.md)与 01 端[二次精度 (2)][cost]。以下保留该页对两份实际源的假设，特别是同窗三次一致严格差。本页从一枚叶再启动接触时固定整个 $W$ 侧剂量，$Z$ 侧使用同一个有号方向和同一个阈值。无需把叶上的法向重置成新一轮的起点。

## 单一方向

取 $b=1-t,\ e=\delta+t,\ e\le c_0 s$ 及 $\alpha,\beta,\Theta_1,\Theta$ 如[接触叶稿](pulse.md#结论)。下文令 $2s\le s_0$。固定 $|H|\le1$，取该稿使 $F_Z(b e^{s(H-c)}f)>1$ 的任一 $-2<c<c_*$。对 $0\le l\le2s$ 记
$$
            V_l=b e^{l(H-c)},\qquad
            q_l(u)=J_Z(V_l u),\qquad w(u)=J_W(bu).
$$
取任意有限正数表 $d_1,\ldots,d_N$，要求 $\sum_i d_i^2\le c_2$，$c_2>0$ 是足够小的共同常数。存在
$$
          f\ge h_1\ge u_1\ge h_2\ge u_2\ge\cdots\ge h_N\ge u_N>0
$$
及参数 $l_i$ 满足
$$
 \boxed{\begin{gathered}
       0<l_1\le s,\qquad
       l_i\le l_{i+1}\le(1+C d_i^2)l_i,\qquad l_N\le2s,\\
       q_{l_i}(h_i)=\Theta w(h_i),\qquad
       q_{l_i}(u)\le\Theta w(u)\quad(0\le u\le h_i),\\
       u_i=h_i|_{D_i},\qquad
        c_3 d_i\le g(r_i)q_{l_i}(u_i)\le C_3 d_i,\\
       0\le\Theta w(u_i)-q_{l_i}(u_i)
                            \le C_3 d_i^2 q_{l_i}(u_i),\qquad
                      q_{l_i}(u_i)>\Theta_1 w(u_i).
 \end{gathered}}                                                    \tag{1}
$$
这里 $D_i$ 为长宽比至多三、长边 $r_i$ 的矩形，$V_{l_i}h_i$ 在 $Z$ 首根前。各代矩形本身不要求嵌套。所有常数与 $N$ 无关。

先对一枚给定非空 $v\le f$，从 $l=0$ 同时检查全部 $0\le u\le v$。若存在 $l'\le2s$ 使 $F_Z(V_{l'}v)\ge1$，或者在首根前有 $q_{l'}(v)\ge\Theta w(v)$，则在某个最早 $0<l\le l'$，有 $F_Z(V_l v)<1$、全部子窗的比值不超过 $\Theta$，且至少一枚非空 $h\le v$ 取等。理由如下。

* $l=0$ 时 $q_0\le w$。在零附近全窗有首根余量，所有非空小质量窗上 $q_l/w$ 由 $V_l/b\le e^{3s_0}<\Theta_1$ 和方差界一致控到 $\Theta_1$ 以下。其余窗按当前固定试验的弱星紧性取极值。沿 $l$ 变动时，乘子的上确界范数连续，和窗口一起仍有联合连续性。
* 若全窗先到首根，在到达以前 $q_l(v)$ 趋于无穷，$w(v)$ 不变且有限，仍会更早接触。这里用 01 端[终端稿 (5)][stop]所用的固定有界密度首根严格性。每份 $V_l v$ 随 $l$ 连续，根处远端分子严格为正即可。只取首次接触，不要求 $H-c$ 同号。

对 $v=f$ 用 (3) 型早根，取得 $l_1,h_1$。在 $h_i$ 的准确接触用[二次精度 (2)][cost]，固定一半保留量，选一枚 $u_i$。可变乘子只需在该轮固定，见[接触叶稿](pulse.md#方向决定一次接触)。把 $c_2$ 取得充分小保证 (1) 的末式。

若 $i<N$，令 $l'=(1+C d_i^2)l_i$，$C>2C_3/\log\Theta$ 固定，预取 $e^{C c_2}\le2$。沿同一方向，$P(l)=\log q_l(u_i)$ 在 $0\le l\le l'$ 内只要仍在首根前就为凸函数。若中途达到首根则已可启动下一次。否则
$$
 \begin{aligned}
   P(l')-\log w(u_i)
       &\ge (l'/l_i)(P(l_i)-\log w(u_i))\\
       &\ge (1+C d_i^2)\big(\log\Theta-\log(1+C_3d_i^2)\big)
                                                 >\log\Theta .
 \end{aligned}
$$
首步用 $P(0)\le\log w(u_i)$。由此在 $v=u_i$ 上启动下一次接触。因 $u_i\le h_i\le u_{i-1}$，按上次的最早性有 $l_{i+1}\ge l_i$，第一步视 $u_0=f$。这证明 (1)。实际所需的 $l_i$ 增长按各代 $d_i^2$ 累计，没有固定逐层损失。

## 整条链的导数

写 $\xi_i,A_i$ 为[接触叶稿 (2)](pulse.md#结论)对 $y_i=V_{l_i}u_i$ 的读数。则对每一层，
$$
             \xi_i(H)-\frac{\log\Theta_1}{2s A_i}>c,\qquad
                 1-F_Z(y_i)\le A_i^{-1}\le C s .
                                                                    \tag{2}
$$
在整份接触 $h_i$ 上用同一公式也成立，分子可改成 $\log\Theta$。这是[方向割线 (4)–(5)](pulse.md#读出叶上的方向)。另有一个逐点的必要条件。在 $h_i$ 上对所有 $0\le w_0\le1$，
$$
       DJ_Z(V_{l_i}h_i)[w_0 V_{l_i}h_i]
             \ge\Theta DJ_W(bh_i)[w_0 b h_i] .                     \tag{3}
$$
确实把 (1) 的接触窗改为 $(1-\epsilon w_0)h_i$，从零侧求导。没有在只知近似比值的 $u_i$ 上使用 (3)。

给定任意概率权 $\theta_i$，可取有限多条上述链的概率混合，记期望为 $\mathbb E$，使
$$
 \boxed{\quad
   \left\|\beta-\mathbb E\sum_i\theta_i\xi_i\right\|_{\rm TV}
       +\frac{\log\Theta_1}{2s}
                    \mathbb E\sum_i\frac{\theta_i}{A_i}
       \le
        \begin{cases}
               C e/s,&\text{甲类},\\
               C(e/s+s),&\text{乙类}.
        \end{cases}
 \quad}                                                             \tag{4}
$$
因为同一 $H,c$ 给整条链，先对 (2) 按 $\theta$ 求和，送 $c\uparrow c_*$，再照[接触叶稿的分离](pulse.md#同一批权重)即可。也可将某些层的 $\xi_i,A_i$ 换成相应 $h_i$ 上的读数。此处对给定的 $\theta$ 选混合，未证明一份混合同时近似所有层的法向。

## 空间尺度与共同点

给定 $L>2$，取 $K$ 充分大，只依赖 $L$ 与共同数据，令 $d_i=K^{i-N}d_*$，其中固定 $d_*>0$ 足够小。由 $w(u_{i+1})\le w(u_i)$ 和 (1)，
$$
        \frac{g(r_{i+1})}{g(r_i)}
                  \ge c K\frac{w(u_i)}{w(u_{i+1})}\ge c K .
$$
滑动幂给 $r_{i+1}\le r_i/L$。此外 $g(r_1)\ge c d_1/w(f)$，若在某一预设半宽 $R$ 上有 $g(R)w(f)\le c' d_1$，可保证 $r_1<R$。取 (4) 的 $\theta_N=1$。每枚终叶的 $\xi_N$ 支在 $u_N$ 的闭支撑上，故各链终叶支撑的并具有至少 $1-C(e/s+s)$ 的 $\beta$ 质量。对其中每个点 $x$，相应链同时有
$$
 \begin{gathered}
       g(r_i)J_W(b f|_{Q_{r_i}(x)})\ge c d_i,\qquad
       F_Z(f|_{Q_{r_i}(x)})\ge1-C s,\\
         0<l_1\le l_i\le
              \left(1+C'\sum_{j<i}d_j^2\right)l_1 .
 \end{gathered}                                                     \tag{5}
$$
第一行用 $u_i$ 的支撑直径至多 $r_i$，同一点属于所有 $u_i$ 的支撑，再用 (2) 和 $V_{l_i}\le e^{3l_i}$。

几何版本中只有最末层的 $d_i$ 固定，不能用它代替[低剂量链 (4)](ladder.md#量词)中每层都一样的正下盖。若开头的 $d_i$ 很小，同一实际支撑可能完全落在多个不同大小的矩形里，甚至若干连续的 $u_i$ 可以相同。因此 (1)–(5) 尚未给出每步都损失固定比例磁荷的结论。

[cost]: ../../20261211-c4-01-dilation-order/rank/cost.md
[stop]: ../../20261211-c4-01-dilation-order/terminal/stopping.md
