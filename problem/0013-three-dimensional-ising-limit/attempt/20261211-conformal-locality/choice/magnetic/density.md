# 高频比较在单个非零动量和每阶导数上的余量

记号同[频带稿](band.md)。其正测度在穿孔环面有非负光滑密度 $d\nu=N(k)\,dk_*$。对 $k\ne0$ 写 $r=\max(1,|k|^{-1})$，$\beta$ 是任意多重指标，$j=|\beta|$。存在不依赖于 $j$ 的 $\eta_0>0$，使所有 $1\le r\le s$ 都有

$$
 \boxed{\quad
  \begin{aligned}
       |\partial^\beta N(k)| &\le C_\beta r^{3+j} A_*(r),\\
       \big|\partial^\beta\big(k_H^{-1}\Pi_H(k)-N(k)\big)\big|
              &\le C_\beta r^{3+j} A_*(r) (r/s)^{\eta_0},\\
       \left|\partial^\beta\left(
          \frac{\widehat G(k)-\widehat\Gamma_H(k)}{e(H)}-N(k)\right)\right|
              &\le C_\beta r^{3+j} A_*(r) (r/s)^{\eta_0}.
  \end{aligned}
       \quad}                                                       \tag{1}
$$

这里 $\widehat G$ 及其它可能不绝对可和的 Fourier 变换先按分布理解。$A_*(r)=q_r/p_r$，$k_H=e'(H)/(2m\chi)$。例如

$$
       0\le \widehat G(k)-\widehat\Gamma_H(k)
                       \le C\chi_r P(r,s)
$$

在这些动量上成立。下面的消去得到的是绝对误差，没有假定 $N(k)$ 的单点正下界。

## 每一个空间环上的估计

取整数格上一份平滑二幂分割，除零点外按 $|x|\asymp l$ 分块，$l\ge1$。每个环再分成固定有限个锥。每个锥有一条带符号的轴向 $e_i$，并对其它两个坐标指定符号，使 $w=e_i$ 以及 $w=e_i\pm e_j$ 中各自指定的两条面对角线都满足 $x\cdot w\ge c l$。这可在相应的略大锥上同时要求。以 $\theta_l$ 代表相应光滑截断。对任意函数 $D$ 写

$$
       [D]_{l,\beta}(k)
             =\sum_x e^{-i k\cdot x}(-i x)^\beta\theta_l(x)D(x).
$$

固定 $k$，从三条备选方向中取一条使 $w\cdot k$ 到 $2\pi\mathbb Z$ 的距离至少为 $c'|k|$。若 $|k_i|$ 不小于最大坐标的三分之一就选轴向，否则用最大坐标及其指定符号加到 $e_i$，即使模掉 $2\pi$ 也保留固定比例。可取整数步长 $h\asymp r$ 使 $|1-e^{ih w\cdot k}|\ge c''$。对 $l/r$ 大于差分阶数所需的固定常数时，可在该锥放入全部差分，较短距离直接用零阶估计。这是[正场谱稿 (6)–(9)](../../../20261211-tangent-uniqueness/scale/spectrum.md)中同一选向。该稿 (6)、(7) 给出任意固定阶 $n\ge1$ 的空间差分上盖

$$
 \begin{aligned}
     |\Delta_{hw}^n G(x)|+|\Delta_{hw}^n Q_H(x)|
                                      &\le C_n q_l(h/l)^n,\\
     |\Delta_{hw}^n B_H(x)|           &\le C_n(q_l/q_s)(h/l)^{n/2}.
 \end{aligned}                                                       \tag{2}
$$

第一式的 $Q_H$ 中常数 $m^2$ 不受正阶差分。第二式在零阶另有 $|B_H|\le C q_l/q_s$，见同稿 (5)、(7)。$|Q_H-G|$ 的零阶在 $l\gg s$ 时可改用 $|Q_H-G-m^2|\le G$，此后保留单独的常数 $m^2$。

## 用一列辅助正场消掉热核的差分损失

先证每个固定 $n$ 都有

$$
         |[A]_{l,\beta}(k)|
             \le C_{\beta,n}\, l^{3+j} A_*(l)(1+l/r)^{-n}.           \tag{3}
$$

取 $s_m=C_0 2^m l$，$m=0,1,\ldots$，选相应的均匀场 $H_m$，$C_0$ 为大固定常数。取 $V_m=(Q_{H_m}-G)/e(H_m)$。由[热首项 (3)](thermal.md)有

$$
                |V_m(x)-A(x)|\le C A_*(l) 2^{-\xi m}
$$

在该环的略大锥成立，$\xi>0$ 固定。用 $V_0+\sum_{m\ge0}(V_{m+1}-V_m)$ 代入。每一差的 Fourier 和由 $C l^{3+j} A_*(l) 2^{-\xi m}$ 上盖。另由 (2) 第一式、$e(H_m)\asymp p_{s_m}$ 及 $p_l/p_{s_m}\le C 2^{D m}$，对差分阶 $N$ 有上界

$$
       C_{\beta,N} l^{3+j} A_*(l)\, 2^{D m}(1+l/r)^{-N}.
$$

具体地，将 $N$ 阶差分从指数移到乘积上。$(-i x)^\beta\theta_l$ 的 $a$ 阶差分至多 $C_{\beta,a} l^j(h/l)^a$，剩余正阶用 (2)，零阶用前面的近似。$V_0$ 也有去掉 $2^{D m}$ 的后一界。两界取固定权重几何平均，后一权重充分小使 $m$ 的指数仍至多为 $-\xi/2$，再取 $N$ 大使频率指数至少 $n$。相加即得 (3)。这一步没有要求邻近格点的热系数先有导数界。

由 (3) 与[热核滑动界 (1)](band.md)，$\widehat A$ 在穿孔环面上连同所有导数按环绝对一致收敛于紧集，且 $|\partial^\beta\widehat A|\le C_\beta r^{3+j} A_*(r)$。对支离零点的光滑测试，按[表示 (2)](band.md)及快速衰减的 Fourier 系数可知 $\widehat A=-\nu$，其中常数项只在零动量出现。故得 (1) 第一式。

## 真实场余量

令 $U_H$ 分别取 $(1-B_H)/k_H$ 和 $(Q_H-G)/e(H)$。它们都在原点为零。写以下式子时均可用两者中较差的幂。对 $l\le s$，用[导数比较 (2)](derivative.md)与[热比较 (3)](thermal.md)有

$$
        |[U_H-A]_{l,\beta}|
                  \le C_\beta l^{3+j} A_*(l)(l/s)^\eta .
$$

另一方面由 (2)、(3) 在任意固定阶 $N$ 有

$$
        |[U_H-A]_{l,\beta}|
            \le C_{\beta,N} l^{3+j} A_*(l)
                               (s/l)^D(1+l/r)^{-N}.
$$

事实上对 $U_H$ 的正阶差分，两式中所需的粗系数均为 $q_l/p_s\asymp A_*(l)p_l/p_s$，第二项需作 $2N$ 阶差分。零阶用 $|U_H|\lesssim A_*(l)$。再用固定小权重几何平均，使 $l/s$ 的净幂至少为 $\eta_0=\eta/2$，频率指数可按需取大。

对 $l\ge s$，(2) 给相同的频率快降，这次不必保留 $(s/l)^D$，因为 $p_l/p_s\le C$，且 $1/k_H$ 和 $m^2/e(H)$ 至多 $C A_*(s)\le C' A_*(l)$。故对所有环统一得到

$$
       |[U_H-A]_{l,\beta}(k)|
            \le C_{\beta,n} l^{3+j} A_*(l)
                            (l/s)^{\eta_0}(1+l/r)^{-n}.
$$

取 $n>5+j+\eta_0$，乘开 $(l/s)^{\eta_0}=(r/s)^{\eta_0}(l/r)^{\eta_0}$，按 (1) 型滑动界对二幂环求和。穿孔环面上 $\widehat U_H$ 的两种取值分别为 $-\Pi_H/k_H$ 和 $(\widehat\Gamma_H-\widehat G)/e(H)$，即得其余两式。最后用 $\chi_r\asymp r^3 q_r$、$e(H)\asymp p_s$ 及准乘即得文首的谱损失上盖。
