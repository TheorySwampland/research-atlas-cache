# 不用一阶全量有限的穿根条件与去核谱尾

Lacia，ising-max-09。候选。用[中央方向 (1)](lever.md)、[局部穿根 (2)](gate.md)、[长段 (1)–(5)](range.md)（48d20904）、[孔心损失同步 (3)](sync.md)（177f976e）和[线性读数 (3)](price.md)（e070240c）。以下取该同步稿中两场都无孔心损失的一支，$Q_U^*=Q_U$。

## 退步后的孔心亏量

$\mu(t)=M(1+t)-1$，$k$ 为固定去核表。记
$$
        \Phi_U(v)=v+Q_U-q_o^U(k/(1+v)),\qquad \Phi_U(0)=0 .
$$
由截断递增和正系数，$\Phi_U(v)\downarrow0$ 于 $v\downarrow0$。中央方向稿中 $w_U(D,v)\le\Phi_U(v)$，因为去掉范围以外的所有正系数也只会减小这份亏量。局部穿根 (2) 给固定常数 $a,A>0$，
$$
        \boxed{\quad
         \theta_{Z,D}-\theta_{W,D}
               \ge a\min\{t,B_D\}-A\Phi_Z(\mu(t)).
         \quad}                                                     \tag{1}
$$
因此长段稿的 $c(m)<\infty$ 可换成
$$
       \liminf_{t\downarrow0}\frac{\Phi_Z(\mu(t))}{t}=0.          \tag{2}
$$
其证明中只须在选择半径段和比较 $B_D$ 的误差时把 $\mu(t)$ 换成 $\Phi_Z(\mu(t))$，该稿其余步骤不读 $c(m)$。若 $\mu(t)$ 在零有固定平台，则还可在 (1) 直接固定充分小正数 $t$，不用取子列。因为 $B_D\to0$，长段 (1) 对**所有充分大半径**成立。这时由[完整磁荷 (6)](high.md)（2794524d）及孔心损失 (3)，有
$$
    \theta_{Z,D}-\theta_{W,D}\gtrsim B_D,\quad
    \theta_{W,D}\gtrsim B_D\gtrsim g_D N_W(D),\quad
                      J_W(m_D)\lesssim J_W(k_D)\lesssim1/g_D .
                                                                    \tag{3}
$$
第一项是实际补偿位置差的下盖，不能在不了解误差速率时把两侧同时替换成各自孔心尾量的渐近主项再相减。

## 零附近另一种必要行为

在固定去核表上，$q_o^Z(s k)$ 的单腿正分式给一份有限正测度 $\pi$，支在 $[0,1)$，满足
$$
         q_o^Z(s k)=\int\frac{s}{1-s^2\lambda^2}\,d\pi(\lambda)
                      \qquad(0\le s\le1).
$$
确实受正距保护的每个固定截断有 04 [正测度探针 (1)](../../20261211-scale-information/contact/probe.md)（2047145a）的点极限，按原窗单腿正分式传递。测度总量由 $Q_Z$ 控制，取截断极限后每一固定 $s<1$ 保持表示，最后取单调极限。因为 $Q_Z<\infty$，在 $\lambda=1$ 无原子，且 $d\pi/(1-\lambda^2)$ 可积。推到 $\delta=1-\lambda$ 的有限测度记为 $\omega$。直接相减得
$$
            \Phi_Z(v)\asymp
               v+\omega((0,v])
                 +v\int_{(v,1]}\frac{d\omega(\delta)}{\delta}
                  \qquad(0<v\le1).                               \tag{4}
$$
如果 (2) 失败，则在每一列 $t\downarrow0$、$\mu(t)/t\to0$ 上，(4) 右边的后两项以 $v=\mu(t)$ 代入后之和至少为 $c t$。尤其共同的一阶读数无穷。这里只把剩余问题定位在加权的零极点距离分布，未给其统一幂尾，也不能只数极点总数。
