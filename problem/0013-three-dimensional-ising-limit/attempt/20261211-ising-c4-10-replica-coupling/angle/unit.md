# 无界格距比时的两份局部单位

取[增益稿](gain.md)的全部候选前件，取消 $k$ 固定的假设。规定
$$
 L_{X,d}=u_R g_{1\vee\lfloor Rd\rfloor},\qquad
 L_{Y,d}=u_{kR} g_{1\vee\lfloor kRd\rfloor},\qquad
 L_{*,d}=\max_e L_{e,d},\quad L_{-,d}=\min_e L_{e,d}.
$$
以下 $e,d'$ 用作层标时取 $X,Y$。$h\ge1/R$ 时 $h^3 L_{e,h}^2$ 是各自的小盒易感率单位。$a_T,b_T$ 仍是用原方差单位的物理密度响应，不改变配平协议。

## 一次传递

有绝对的 $0<\theta<1$ 与 $c,\epsilon,T_0>0$。取
$$
      T_0\le T\le c R^3/L_{*,1/R}^2,
$$
在 $h=m/R\le1/64$，$m=1,2,4,\ldots$ 中取满足 $T h^3 L_{*,h}^2\le\epsilon$ 的最后一档。记 $\rho_e=L_{e,h}/L_{*,h}$，$\rho=\min_e\rho_e$。则
$$
 \boxed{\qquad
   \frac{T}{A}\,E\int_D
                \min\left(\frac{a_T}{\rho_X^2},\frac{b_T}{\rho_Y^2}\right)dz
      \ \ge\ c\int_0^{T^\theta} J(s)\,ds .
 \qquad}                                                          \tag{1}
$$
从而
$$
               T J(T)\ge c\rho^2\int_0^{T^\theta}J(s)\,ds .         \tag{2}
$$
这些常数不依赖 $R,k$。只在末次所选 $h$ 检查 $\rho$。推论是若沿某些网格在全部用到的宽度上 $\rho$ 有统一正下盖，则[增益稿 (1)](gain.md)在这些网格上一致。若两份振幅在小盒上很悬殊，(2) 未必改进 $J(T)\ge c/T$，而 (1) 只给不等权的比较。

## 两种局部投影

对[投影 (1)](projection.md)的局部 $G$，有 $|c_e|\le C\|G\|_1/L_{e,h}$，误差上盖为
$$
     C\|G\|_4\left[L_{-,h}^{-1}h^\gamma (1+\sqrt s)+\sqrt{s/T}\right].
                                                                    \tag{3}
$$
若 $G$ 只读一层 $e$ 的信号和完整末值，另一层系数为零，(3) 中可用 $L_{e,h}$ 代 $L_{-,h}$。两种情形中的 $F$ 都仍是两层总量。

为核对，局部中心化并扣两项磁荷后，$\|U\|_4\le C\|G\|_4$ 对所有 $k$ 成立。若 $G$ 只读一层，投影稿 (3) 中的尺度比只取本层 $L_{e,d}/L_{e,h}$。若两层都读，则以 $L_{*,d}/L_{-,h}$ 上盖两个比例。两层交叉项照旧由任一比例乘 $C(h/d)^a$ 支付。随后壳磁量、算子范数都以 $L_{*,d}$ 计，内芯费用由 $h^{3/2} L_{*,h}^2\lesssim h^{3/2-2b}$ 支付。由于 $L_{*,d}\lesssim d^{-b}$ 一致，投影稿 (4)–(5) 的求和原样成立。这解释了 (3) 的单层加强。

## 每层各自的例外集

对第 $e$ 层单独作[包络稿 (4)–(9)](envelope.md)，其中 $L_h$ 一律换为本层 $L_{e,h}$，外盒取统一固定倍率 $L$。两端间距与 $h$ 可比，各层都在原站上计算，故移去固定倍率常数。该层实际精度 $T h^3 L_{e,h}^2$ 至多为 $\epsilon\rho_e^2$。正规条件 (8) 的上界仍取 $M\sqrt\epsilon\,2^{-\alpha j}$，$b<\alpha<3/2$，同一 $M$ 用于两层。此时非正规概率至多 $C\exp(-c M^2/\rho_e^2)$，因为各个高斯及信号项的方差参数多了 $\rho_e^2$。

[包络稿 (5)](envelope.md)的概率也可上盖为 $C\exp[-c/(\epsilon\rho_e^2)]$。细节是将六维网从固定的充分细层 $j_0$ 开始。第 $j$ 层到下一层的确定性 (7) 误差上盖为 $C 2^{-\beta j/2}$。增删小盒报告的漂移及鞅括号上盖均为 $C\epsilon\rho_e^2 2^{-\sigma j}$，$\sigma=(3-2b)/2$。选 $0<\sigma'<\min(\beta/2,\sigma/2)$，对每次鞅增量取门槛 $2^{-\sigma' j}$。取 $j_0$ 充分大使这几种误差在任一路径上总和小于 $c_0/8$。第 $j$ 层边数至多 $C 2^{6j}$，以
$$
     \sum_{j\ge j_0} C 2^{6j}
          \exp\{-c2^{(\sigma-2\sigma')j}/(\epsilon\rho_e^2)\}
        \le C'\exp[-c'/(\epsilon\rho_e^2)]
$$
支付，固定层用同一量级的单对估计。若分辨全部站点时还不到 $j_0$，只用单对估计。

于是对任给 $\delta>0$，对每层可用递增事件 $C_e^+$ 和递减事件 $C_e^-$ 覆盖坏集，且
$$
             \Pr(C_e^+\cup C_e^-)^{1/4}\le\delta\rho_e .           \tag{4}
$$
这是分别在每一层对正规坏集取向上闭包，余额用正向和负向超限事件。先增大 $M$，后减小 $\epsilon$。两端在两层都好时 (3) 的协方差增量下界分别乘 $L_{e,h}^2$。故[增益稿 (5)](gain.md)的左端可换成 $E\int\min(a_T/\rho_X^2,b_T/\rho_Y^2)$，右端的 $\lambda_h$ 换成 $h^3L_{*,h}^2$。

## 交叉费用

两层的线性量**分别**用 $U_e=M_B^e/L_{e,h}$。要控制的是
$$
       \sum_e L_{e,h}\,\Delta U_e\,\mathbf1_{\text{任一层有坏端点}} .
$$
对每层 $e$，如包络稿末节，先用
$$
       G_e^0=4[(U_e-M_0/2)_+-(-U_e-M_0/2)_+]
$$
支付 $U_e$ 自己的尾部。可统一取 $M_0$ 使 $\|G_e^0\|_4\le\eta$。再写 $u_e$ 为截断到 $[-M_0,M_0]$ 的 $U_e$。对每个可能发生坏事件的层 $d'$，用
$$
       G_{e,d'}=(u_e+M_0)\mathbf1_{C_{d'}^+}
                         +(u_e-M_0)\mathbf1_{C_{d'}^-}.
$$
这些函数都递增，按 (4) 可使 $\|G_{e,d'}\|_4\le\eta\rho_{d'}$，且
$$
 \Delta U_e\,\mathbf1_{\text{任一层有坏端点}}
                       \le\Delta G_e^0+\sum_{d'}\Delta G_{e,d'} .
$$
[增益稿 (7)](gain.md)对 $G_e^0,G_{e,e}$ 用单层版 (3)，乘 $L_{e,h}$ 后首项常数至多 $C\eta$。对 $G_{e,d'}$，$e\ne d'$，应用双层版 (3)，注意
$$
                  L_{e,h}\rho_{d'}/L_{-,h}=1
$$
因为只有两层。末值噪声误差都可以 $L_{*,h}\sqrt{s/T}\lesssim_\epsilon h^{3/2-2b}\sqrt s$ 支付。因此 (8) 的常数重新与 $k$ 无关。先选 $\eta$ 小，再取 (4) 的 $\delta$ 小，继而选 $M,\epsilon$。$h\lesssim T^{-1/(3-2a)}$ 一致。下尾在所用时段成立，因为 $R^3/L_{*,1/R}^2\lesssim R^3/u_R^2\lesssim S^3/u_S^2$。遂得 (1)–(2)。
