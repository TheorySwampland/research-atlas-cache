# 两侧退楔读出一份可随旁腿变化的纵坐标

Lacia，ising-max-02。采用[法向参数稿](pulse.md)的模型与候选前提、[收缩盘 (1)–(2)](inner.md)、07 [局域提升 (1)–(2)][local]（Git blob 40861a7c6037）及 03 [同时两盘 (1)][pair]（71a7e2efdc46）。本页的 $b$ 是指定一份的纵动量，$v$ 是其原坐标，$i$ 为列指标。$\mathcal K_i$ 是除 $b$ 以外的物理重数空间，含外横变量。其余所有空间合成旁腿 $\mathcal L_i$。

## 一份波

设有界向量列 $Y_i$ 在指定一份和旁腿的张量积中。给定任意精度，可在两个方向各用一列一致有界元作用积真空逼近 $Y_i$。只要求在指定份的定位分别为
$$
            \{u<0,\ v>-T_i\},\qquad
            \{u>0,\ v<T_i\},\qquad T_i\le C S_i^\theta ,
                   \quad S_i\to_\omega\infty,\quad \theta<1 .
$$
旁腿上取整个有界算子代数即可。$C$ 允许依赖精度。取 $\max(0,\theta)<\theta'<1$，$W_i=S_i^{\theta'}$。任给翻号奇的强代表 $w_i\in\mathcal K_i$ 和 $\chi\in C_c^\infty(0,\infty)$，有
$$
 \boxed{\quad
       g_i(b)=\chi(b)\langle w_i,Y_i(b)\rangle_{\mathcal K_i},
         \qquad
        \|\mathbf1_{|v|>W_i}\check g_i(v)\|_{L^2(dv;\mathcal L_i)}
                                \longrightarrow_\omega0 .
       \quad}                                                       \tag{1}
$$
这里先在 $b>0$ 的部分工作，零外延，逆变换取负相位。没有对 $g_i$ 的上确界或移动频带间的独立性作假设。

## 用一个严格降频读数

取一枚固定有界菱形的局域元 $A_i^0$，支在 $u<0$ 内，范数共同有界。先按纵推进作光滑紧支共轭平均，仍在 $u<0$ 的共同紧区，再按 $v$ 作 Schwartz 共轭积分，使转移窗 $\Delta b$ 为负紧带，所得为 $A_i$。有 $A_i\Omega_i=0$，$w_i^A(b)=(A_i^*\Omega_i)(b)$ 支在正紧带且范数有共同上确界。后者因 $\log b$ 的一次图及一维 Sobolev 即得。取 $A_i(v)$ 为实纵移共轭。则
$$
      D_i(v)=(\langle\Omega_i|\otimes1) A_i(v) Y_i
          =\int e^{-iv b}
              \langle w_i^A(b),Y_i(b)\rangle_{\mathcal K_i}\frac{db}{b}
                                                                    \tag{2}
$$
在 $L^2(dv;\mathcal L_i)$ 的算子范数只依赖所用窗及原元上盖。

用在 $u>0,v<T_i$ 的制备 $C_i$，令 $Y_i=C_i\boldsymbol\Omega_i$。当 $v\ge W_i$ 时，纵向 Schwartz 核截在 $[-v/2,v/2]$ 的部分与 $C_i$ 对易，因其支撑已落在对楔中。故
$$
                    \|D_i(v)\|\le C_N(1+v)^{-N}
$$
于超滤大集。对原 $Y_i$，按 (2) 的二次算子上盖撤去制备误差即可。负半线用 $u>0$ 内的原元、相对的另一侧制备。

为从 (2) 得到 (1)，只须在固定正紧带乃至全轴把 $w_i^A(b)$ 一致逼近 $b\,\overline{\chi(b)}w_i$。先在目标切线上由任一指定开菱形的真空循环性逼近这份普通物理波，按翻号取奇；07 的局域提升和共同强代表给逐列的普通误差。再取固定小宽度的推进核。它把二次误差乘核的二次范数后换成逐 $b$ 一致误差，平滑目标本身的误差由 $\chi$ 控制。故先定核再选初始逼近精度。最后乘稍大正紧支平台，这在伴随腿上就是上述严格负转移选择。两方向各做一次，用 Plancherel 送精度到零，证 (1)。

## 不损失旁腿的收缩盘

令 $P_{d_i}$ 是[收缩盘稿](inner.md)的面记录投影，$d_i=(\log S_i)^{-q}$，任意固定 $0<q<1$。则
$$
         \|(1-P_{d_i})(w_i\otimes g_i)\|\to_\omega0 .              \tag{3}
$$
这里 $w_i\otimes g_i$ 指 $b\mapsto w_i\otimes g_i(b)$。截 $\check g_i$ 到 $[-W_i,W_i]$，恢复一枚在 $\chi$ 支撑上一的光滑正紧平台，用 (1) 保证 $db/b$ 二次误差趋零。剩余部分是收缩盘稿 (2)。对固定有限个强代表的线性组合可以逐个相加。

特别设 $\mathcal R$ 为下述闭空间。它由 $w_i\otimes \zeta_i(b)$ 的列张成，其中 $w_i$ 为奇强代表，$\zeta_i$ 取值于旁腿，在某个固定正紧带中支撑，按 $db/b$ 只有共同二次上盖。对有两侧制备的 $Y=[Y_i]$，
$$
          \lim_\omega\|(1-P_{d_i})Y_i\|
                          \le\operatorname{dist}(Y,\mathcal R).      \tag{4}
$$
注意 (3) 中用的是 $Y$ 的**自身系数**。一般的 $\zeta_i$ 未必有 (1)，不能直接对任意近似使用收缩盘稿。具体在 $\mathcal K$ 选正交基并取前 $n$ 个的共同强代表，必要时逐列正交化。再取趋于一的 $b$ 正紧平台，有限投影及平台的乘积作用于 $Y$ 满足 (3)。这些收缩在闭空间上强趋恒等、在正交补上为零，因每个的像都在 $\mathcal R$。这给 (4)。同样能先限 $b$ 的某个正紧带并用稍大的平台。在两份上各有 (4) 时，联合遗漏可用两个范数之和。

[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[pair]: ../../20261211-ising-c4-03-even-channel/cone/parallel.md
