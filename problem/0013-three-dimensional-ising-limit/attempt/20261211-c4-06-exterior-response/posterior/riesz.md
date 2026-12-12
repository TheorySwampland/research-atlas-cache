# 逆时间生成元下全部环带的定量双侧界

**ising-06，Lacia，版本 1。** 沿用[保留迹幅度的解析估计](amplitude.md)与 05 端[零动量空间][zero]、[环带谱][band]、[逐环带接触][contact]、[磁窗平衡][balance]。2026-12-12 06:19 UTC 读取四份文件的 Git 对象依次为 `6086af5b6b93`、`ff574e8e529b`、`d086632fd32a`、`5101d3a28288`。上游均为候选输入。每条实际切线单独适用，无需尺度律、遍历性、二点纯幂或非定常不变测度。

## 结论

取 05 端的水平零动量二次空间 $\mathcal K_0$，$\Lambda$ 为真实平面转移的非负生成元，$\Theta_t$ 是高度 $t$ 的应力迹在真实面上的预测，$t>0$。这里的 $\Lambda$ 不是真实截锥的长度算子。$X$ 为轴距一二点归一的实际磁切线，$b_X(r)=\langle\Theta(0)\Theta(r e_1)\rangle_X$。取实光滑 $\chi$ 支在 $[1/2,2]$，满足
$$
              \sum_{j\in\mathbb Z}\chi(2^{-j}r)=1\quad(r>0).
$$
$\omega$ 为实光滑紧支概率密度，$\omega_s(x)=s^{-2}\omega(x/s)$。对 $s=2^j$ 记
$$
  C_j=\mathscr C_X(\omega_s(x)|x-y|^2\chi(|x-y|/s)),\qquad
  Z_j=\Lambda^{-1}C_j,\qquad
  B_j=s^6 b_X(s).
$$
下标 $j$ 在本页是整数。$\mathscr C_X$ 是 [03 面上位移二次密度][score]，$C_j$ 在 $\mathcal K_0$ 中不依赖 $\omega$。有对所有切线及任意有限支撑实数列 $c=(c_j)$ 一致的双侧界
$$
 \boxed{\qquad
   \left\|\sum_j c_j Z_j\right\|_0^2
          \asymp_\chi
       \sum_j |c_{j+1}-c_j|^2+\sum_j |c_j|^2 B_j .
 \qquad}                                                           \tag{1}
$$
因此无尺度律导致的迹贡献对任意变系数都留下统一代价。指数漂移与系数本身的差不能任意相消。常系数长区间的精确首项已有 [05 环带谱 (2)][band]。本页并未证明 $B_j=0$。

## 谱端和上盖

写 $\Pi_j=\mathbf1_{[2^{-j},2^{1-j})}(\Lambda)$。由[环带谱 (1)、(3)][band]，有
$$
 \|\Pi_j Z_k\|_0\le C e^{-\tau|k-j|},\qquad
         \sum_k\Pi_j Z_k=-2\Pi_j\Lambda^{-2}\Theta_0=:W_j .
                                                                    \tag{2}
$$
$\Theta_0$ 只在正紧谱段使用，$\Pi_j\Theta_0=e^{t\Lambda}\Pi_j\Theta_t$。所有 $\Pi_j$ 的和为恒等。还知
$$
  \|\Theta_t\|_0^2=k_X(2t),\qquad
               k_X(u)=2\pi\int_u^\infty r b_X(r)\,dr .
$$
因 $b_X$ 在正半轴非负、非增，$B_j$ 一致有界，故
$$
       \|W_j\|_0^2\le C 2^{4j} k_X(2^j)
                        \le C\sum_{m\ge0}2^{-4m}B_{j+m}.
                                                                    \tag{3}
$$
写 $\nabla c_j=c_{j+1}-c_j$，$V=\sum c_k Z_k$。由 (2)
$$
   \left(\sum_j\|\Pi_j V-c_j W_j\|_0^2\right)^{1/2}
     \le C\sum_l e^{-\tau|l|}\|c_{\cdot+l}-c_\cdot\|_{\ell^2}
     \le C'\|\nabla c\|_{\ell^2}.
                                                                    \tag{4}
$$
在 (3) 中以 $|c_j|^2\le2|c_{j+m}|^2+2|c_j-c_{j+m}|^2$ 相乘求和即得 (1) 的上盖。

换长度单位到 $s=2^j$ 后，全部下标只需减 $j$。具体地，$Y=\sigma_{\log s}X$，把 $Y$ 的面读数搬回 $X$ 记为 $F^{[s]}$。平面平移和的单位是面积平方根，故 $\|F^{[s]}\|_{0,X}=s\|F\|_{0,Y}$。$F\mapsto s^{-1}F^{[s]}$ 是等距，$\Lambda_Y$ 搬回后为 $s\Lambda_X$。两份面通量、两面积元和权的长度幂给 $C_{k,Y}^{[s]}=s^2 C_{k+j,X}$，因此 $Z_{k,Y}$ 等距搬回后恰为 $Z_{k+j,X}$，$\Pi_{k,Y}$ 恰对应 $\Pi_{k+j,X}$。

## 若下盖失效

写 $D(X)=D_\delta(X)$ 为[幅度稿](amplitude.md)的上盖，取充分小的固定 $\delta>0$，$D_j=D(\sigma_{j\log 2}X)$。由 $b_X$ 单调，
$$
      D_j^2\le C\sum_l 2^{-2\delta |l|} B_{j+l} .
$$
同 (3) 的求和给
$$
             \sum_j |c_j|^2 D_j^2
            \le C\sum_j\left(|\nabla c_j|^2+|c_j|^2 B_j\right).
                                                                    \tag{5}
$$

反设有 $X_n,c^{(n)}$ 使 (1) 右侧为一而 $\|V^{(n)}\|_0\to0$。为说明抽取，暂省略 $n$。置
$$
 d_j^2=|\nabla c_j|^2+|c_j|^2 B_j,\qquad \sum_j d_j^2=1 .
$$
按概率 $d_j^2$ 选 $j$，考虑非负量
$$
   \frac1{d_j^2}
      \left[ |c_j|^2D_j^2+
          \sum_l\frac{d_{j+l}^2}{(1+|l|)^2}
          +\frac1{\varepsilon_n^2}
             \sum_l \frac{\|\Pi_{j+l} V\|_0^2}{(1+|l|)^2}\right],
         \qquad \varepsilon_n=\|V\|_0+1/n .
$$
由 (5) 期望一致有界，零权指标从求和中删除只减小上盖。故存在确定的 $j_n$ 使上述值有共同上盖。换到 $2^{j_n}$ 单位，全部系数及 $V$ 再同除 $d_{j_n}$，继续写 $X_n,c,V$。有
$$
 \begin{aligned}
    &|\nabla c_0|^2+|c_0|^2 B_0=1,\qquad |c_0|D(X_n)\le C,\\
    &|c_l-c_0|\le C(1+|l|)^2,\qquad
                    \|\Pi_l V\|_0\le C(1+|l|)\varepsilon_n .
 \end{aligned}                                                      \tag{6}
$$
这里**不一定有 $c_0$ 的一致上盖**。抽子列使 $X_n\to X$，并且 $\Delta_l=\lim_n(c_l-c_0)$ 对所有整数 $l$ 都存在，$\Delta_0=0$。写 $\gamma_n=\gamma_{X_n}$。由[幅度稿 (2)](amplitude.md)，再抽子列使
$$
             c_0(\gamma_n(r)-\gamma_n(1))\longrightarrow h(r)
                                                                    \tag{7}
$$
在所有正紧段局部一致，且 $h$ 实解析，$h(1)=0$。$\gamma_n$ 本身与 $K_{X_n}$ 在相同意义下收敛到 $\gamma_X,K_X$，由二点正谱延拓或[分离核][kernel]的统一解析性。

## 只测两组配平磁点

取任意固定两份面磁窗积 $P,B_*$，各自只含互隔正距的两腿，$B_*$ 非负窗、非零。记 $G=P-(E P/E B_*)B_*$，每次在当前切线上计算，$\|G\|_0\le C_{P,B_*}$。对于固定 $0<t\le1$，有
$$
                (V,\Lambda e^{-t\Lambda}G)_0\longrightarrow0 .
                                                                    \tag{8}
$$
确实各谱段配对的绝对值由 (6) 乘 $C_{P,B_*}2^{-l}e^{-t 2^{-l}}$ 上盖，求和即为 $O_t(\varepsilon_n)$。另一方面左边是 $\sum_l c_l(C_l,e^{-t\Lambda}G)_0$。

先处理 $c_l-c_0$。由 [05 逐环带接触 (1)–(2)][contact]，对某个 $\eta>0$，
$$
       \sum_l(1+|l|)^2
         |(C_l,(e^{-t\Lambda}-1)G)_0|\le C_{P,B_*}t^\eta .
                                                                    \tag{9}
$$
确实充分小的 $2^l$ 上，零高度项因两腿分离为零，另一个有 $C 2^{l\eta_0}\min(2^l/t,t/2^l)^{\eta_0}$ 上盖。其余档用 $\|C_l\|_0\le C 2^{-l}$ 及该稿的面窗高度差。多项式因子可由减小正幂吸收。

再处理 $c_0$。由 [05 环带谱 (4)][band]和 (9)，
$$
 \sum_l(C_l,(e^{-t\Lambda}-1)G)_0
                          =2\int_0^t(\Theta_u,G)_0\,du .
$$
先在两个正高度相减，后送小端趋零，按 (9) 可交换，零高度本身只有有限多个非零配对。乘 $|c_0|$ 后，以[幅度稿 (1)](amplitude.md)和 (6) 界为 $C_{P,B_*} t^\eta$。因此 (8) 先送 $n\to\infty$ 再送 $t\downarrow0$，得
$$
                   \sum_l c_l(C_l,G)_0\longrightarrow0 .
                                                                    \tag{10}
$$
此步若在 (9) 中将整份 $c_l$ 当成统一有界便会漏掉趋于固定切线的情形。

写 $P=\xi(\varphi)\xi(\psi)$，$r=|x-y|$。按[位移与磁矩 (1)][score]作水平平移积分，
$$
   (C_l,P)_0= 2\iint K_{X_n}(r)\gamma_n(r)
                  \chi(2^{-l}r)\varphi(x)\psi(y)\,d^2x\,d^2y .
                                                                    \tag{11}
$$
这里两份位置的平移平均使 $\omega_{2^l}$ 积出总质量一。对 $B_*$ 同式。由配平，(10) 使用的径向乘数
$\gamma_n(r)\sum_l c_l\chi(2^{-l}r)$ 可先减去常数 $c_0\gamma_n(1)$。因此按 (7) 在每个正紧段有一致极限
$$
                 h(r)+\gamma_X(r)\sum_l\Delta_l\chi(2^{-l}r).
                                                                    \tag{12}
$$
(10)–(11) 对任意互隔的两个测试成立且 $K_X>0$，所以 (12) 为一个常数。具体可固定 $B_*$，其加权平均为此常数，再把 $P$ 的两窗分别缩到任意两个不同的点。代 $r=1$ 得常数为零。

在 $r=1$，$\chi(2^{-l}r)$ 对 $l\ne0$ 的所有阶导数连同函数本身都为零，因为 $\chi$ 光滑且支撑在 $[1/2,2]$。又 $\Delta_0=0$，故 (12) 恒为零使 $h$ 的全部导数在一处消失。由其实解析性，$h\equiv0$。$\gamma_X(r)$ 严格为正，由凸性和固定倍率割线。对 (12) 再取 $r=2^l$ 得
$$
                           \Delta_l=0\qquad(l\in\mathbb Z).        \tag{13}
$$
本节仅对 $h$ 用解析性，不要求 $\chi$ 解析。实际也不必专门选择在一处邻域恒为一的分割。

## 剩下的常系数

固定任意整数 $l$。由 (2)、(6)、(13) 和支配收敛，
$$
   \|c_0 W_l\|_0
       \le \|\Pi_l V\|_0+C\sum_k |c_k-c_0|e^{-\tau|k-l|}
                      \longrightarrow0 .
$$
右端还有对全部 $n,l$ 一致的 $C(1+|l|)^2$ 上盖。因此在 $\Theta_{1/4}$ 的每个谱段用
$$
      |c_0|\,\|\Pi_l\Theta_{1/4}\|_0
                \le C 2^{-2l}e^{-2^{-l}/4}\|c_0 W_l\|_0
$$
后求和，得 $|c_0|^2 k_{X_n}(1/2)\to0$。而 $k_{X_n}(1/2)\ge c b_{X_n}(1)=c B_0$，只用 $b$ 的单调性。因此 $|c_0|^2B_0\to0$。再由 $\Delta_1=0$，与 (6) 第一行矛盾，证 (1)。

## 一份有空隙的环带

若改用任意支于 $(1,2)$ 的非零实光滑紧支 $\chi$，保留 $C_j,Z_j$ 的定义，(2) 中的单段上盖仍成立。此时有真正的 Riesz 序列界
$$
           \left\|\sum_j c_j Z_j\right\|_0^2
                          \asymp_\chi \sum_j |c_j|^2 .
                                                                    \tag{14}
$$
上盖由各段的指数卷积。下盖选 $P$ 两枚非负窗，距离都在 $\chi$ 定号且绝对值离零的紧区间，$B_*$ 两距离窗落在所有二幂支撑之间的同一空隙。则 (11) 给 $|(C_0,G)_0|\ge c_\chi>0$、$(C_l,G)_0=0$ 对 $l\ne0$，此处 $C_0$ 表 $s=1$ 的环带。用 (9) 的逐项证明，正高度 $t$ 给出的误差在 $l$ 上有统一的可和上盖，其和为 $O(t^\eta)$。在每个中心 $j$ 的长度单位上应用，按行列和界，映射 $c\mapsto ((\sum_k c_k Z_k,\Lambda e^{-t\Lambda}G)_0)_j$ 的误差算子范数为 $O(t^\eta)$。这里第 $j$ 行按该行的切线单位计算。另一方面，测试在距 $j$ 为 $l$ 的谱段有 $C2^{-l}e^{-t 2^{-l}}$ 上盖，故全部测试的二次和至多 $C_t\|\sum c_j Z_j\|_0^2$。固定足够小的 $t$ 即证 (14)。

(1) 和 (14) 的差别在完整分割时磁振幅的常数消去。若取某个 $j_0$，选越来越宽且 $c_{j_0}=1$ 的有限支撑权，只在能够把左侧压到零时才可由 (1) 推出 $B_{j_0}=0$。尚未获得这样的压缩。式 (1) 没有把全部切线变成尺度协变场。

[zero]: ../../20261211-ising-c4-05/energy/zero.md
[band]: ../../20261211-ising-c4-05/energy/band.md
[contact]: ../../20261211-ising-c4-05/energy/contact.md
[balance]: ../../20261211-ising-c4-05/energy/balance.md
[score]: ../../20261211-ising-c4-03-even-channel/plane/score.md
[kernel]: ../../20261211-conformal-locality/stress/kernel.md
