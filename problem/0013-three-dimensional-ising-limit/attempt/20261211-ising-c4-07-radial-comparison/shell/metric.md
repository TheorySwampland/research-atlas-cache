# 同一边权给出协方差的精确平方余项

沿用[精确磁荷](charge.md)及[披露核 (1)–(6)](reveal.md)的全部工作稿输入。这里进一步固定一份边权，去掉磁荷表示中的抽列。本页的 $D_i$ 仍为格上半差。$\rho_{a,j}^m=\pi(h_j^m)^a/E_\pi(h_j^m)^a$，$h_j^m=D_j T^m v_j$，$\rho_{a,j}$ 为其局部弱极限。$Q_{jk}(\xi,\eta)$ 用 t15j [逐行响应比 (2)](../../20261211-ising-c4-05/evolution/doob.md)，即 $h_k^N(\eta)/h_j^N(\xi)$ 的极限。

## 两份后验

给定前层 $\xi$，至 $s$ 的历史 $\mathcal F_s$ 仍按一次真实披露取。在此历史下独立抽 $\eta,\zeta\sim\mu_s$。对第一份记录用披露核 $W^s_{ij}(\eta)$，第二份用 $W^s_{ik}(\zeta)$，两者的当前历史相同。对非负函数 $U(\xi,\mathcal F_s,\eta,\zeta)$ 记
$$
 \mathcal B_{jk}(U)=
   \int\pi(d\xi)\int_0^\infty
    E\left[\left.
        \sum_{i\ {\rm 未披露}}
        \frac{W^s_{ij}(\eta) W^s_{ik}(\zeta)}{2p_i(s)}
                          U\ \right|\xi\right]ds .
$$
每份都是有限测度，$\mathcal B_{jk}$ 和交换 $\eta,\zeta$ 的 $\mathcal B_{kj}$ 相同。它们在 $\eta$ 和 $\zeta$ 上的边际分别对 $\pi$ 绝对连续。给 $\xi$ 后先抽历史再抽任一份，未加权的边际仍然是 $\nu_\xi$。特别两份比值可在同一共同版本上使用。令
$$
        R_{jk}=\frac{Q_{jk}(\xi,\zeta)}{Q_{jj}(\xi,\eta)}>0 .
$$
交换记录和下标后为倒数，由响应比的乘法法则，或用有限 $N$ 比值直接取极限。

对任意有限组和确定性有界柱函数 $v_j(\eta)$，后验平方积分非负，即
$$
    \sum_{j,k}\mathcal B_{jk}(v_j(\eta)v_k(\zeta))\ge0 .
$$
取 $v_j=D_j f$，由[磁荷 (2)](charge.md)的两侧披露式，准确地有
$$
   \sum_{j,k}\mathcal B_{jk}(D_jf(\eta)D_k g(\zeta))
                         =\langle f,(I-T^2)g\rangle_\pi .          \tag{1}
$$

## 同一个行函数

定义
$$
 U_j(\eta)=
  E_{\xi\sim T(\eta,\cdot)}
     \int_0^\infty E\left[
       \left.\sum_{i,k} \frac{W^s_{ij}(\eta) W^s_{ik}(\zeta)}{2p_i(s)}
                                      R_{jk}\ \right|\xi,\eta\right]ds .
                                                                    \tag{2}
$$
内部只计未披露的 $i$。这里先按给定 $\eta$ 的独立时钟得到历史，再在该历史抽 $\zeta$。以 $\pi$ 为外层时，(2) 即 $\sum_k\mathcal B_{jk}(R_{jk}\mid\eta)$ 的密度约定，也就是对任意非负 $a$，
$$
        E_\pi [U_j a]=\sum_k\mathcal B_{jk}(R_{jk}a(\eta)).
$$
下面说明 (2) 也在其它读入律下有相容版本。令 $f_{j,N}=T^N v_j$，
$$
        R^{N}_{jk}=\frac{D_k f_{j,N}(\zeta)}{h_j^N(\eta)} .
$$
用该比值代 (2) 中的 $R_{jk}$，所得 $U_j^N$ 为有界连续函数。固定 $N$ 时，分母有确定正下界。分子是连续函数，披露核对给定时钟的真实图样连续，后验有限表在远处改变时有一致小影响。两份核用[披露 (1)](reveal.md)的粗上盖，$H$ 行和有限，时间可积，可先取有限位置和时段再过一致尾。

对任意 $a\in\mathbb R$、$1\le q<\infty$，有
$$
 \boxed{\quad
   \sup_{\nu\in\{\pi,\rho_{a,j},\rho_{a,j}^m:\,m\ge1\}}
     \|U_j^N-U_j\|_{L^q(\nu)}\longrightarrow0,
  \qquad
   \sup_\nu \big(\|U_j\|_q+\|U_j^{-1}\|_q\big)<\infty .
       \quad}                                                      \tag{3}
$$
对固定 $N$ 可把分子 $D_k f_{j,N}$ 换为 $D_k f_{0,N}$。任一固定 $j$ 不随 $N$ 改变时，极限仍为同一 $U_j$。

**核算。** 先给定 $\xi$，从 $\nu_\xi$ 抽 $\eta$，并取上述历史及第二份 $\zeta$。在每个固定 $s$，两份还原的边际都是 $\nu_\xi$。对固定 $k-j$，$R^N_{jk}$ 在任意有限 $L^q$ 中依 $\xi,s$ 一致趋于 $R_{jk}$，见[同层比值 (2)](../../20261211-ising-c4-05/evolution/ratio.md)及相邻层比值。具体可先将 $D_k f_{j,N}(\zeta)$ 换为 $h_k^N(\zeta)$，相对误差有正幂。分子、分母再各除以 $h_j^N(\xi)$，两项及分母倒数分别有逐行强极限。只有固定 $j$ 时，$f_{0,N}$ 作为目标也允许。对所有 $k$，
$$
           \|R^N_{jk}\|_q+\|R_{jk}\|_q\le C_q r_{kj}(\xi)
$$
由[磁荷 (4)](charge.md)、倒数的逐行矩及 Fatou，异中心用 $N\ge4|j|$。结合[披露 (2)](reveal.md)对三因子用 Hölder，每一项在给定 $\xi$ 下的 $q$ 次范数至多
$$
   C_q e^{-2s} K_0^\xi(i,j) K_0^\xi(i,k)\,r_{kj}(\xi)
                  \le C'_q e^{-2s} H_{ij} H_{ik}.                  \tag{4}
$$
末式使用 $r_{kj}=r_{ki} r_{ij}$。这给任意大固定矩的统一可和上盖。先对固定 $i,k$ 在给定 $\xi$ 下通过，再按 (4) 求和。下界用[磁荷 (3)](charge.md)的证明，$U_j^N$ 在 $\xi$ 未平均前正是该稿的 $G_{j,N}^\xi(\eta)/h_j^N(\eta)$，因给定历史的 $a_i(s)$ 已按另一份 $W^s$ 展开。其倒数的条件矩有同样的一致界。

最后把 $\eta$ 外边际从 $\pi$ 换为 $\rho_{a,j}^m$。对第一条记录和 $\xi$ 的联合律，
$$
 \rho_{a,j}^m(d\eta)T(\eta,d\xi)
  =\rho_{a,j}^m(d\xi)T(\xi,d\eta)
                   \left(\frac{h_j^m(\eta)}{h_j^m(\xi)}\right)^a .
$$
改为 $\rho_{a,j}$ 时由[幂重权 (2)](../../20261211-ising-c4-05/evolution/balance.md)使用 $Q_{jj}^a$。两种密度在给定 $\xi$ 下都有任意固定阶一致矩。因此上面的条件收敛在换元后仍适用，按 Jensen 进一步消去 $\xi$ 的条件平均。倒数先对正的有限 $N$ 使用 Jensen，再用 Fatou。证明 (3)。特别地，(2) 作为同一公式适用于原来互奇异的不同读入律，不需要先从 $\pi$ 的等价类中任意选取延拓。

## 精确磁荷与平方差

令 $u_1=E_{\rho_{1,j}}U_j$，则 $0<u_1<\infty$，且[磁荷 (1)](charge.md)可取
$$
 \boxed{\qquad
                \lambda_j=U_j\,\rho_{1,j}/u_1 .
          \qquad}                                                  \tag{5}
$$
确实对该稿末节的有限高度 $\lambda_{j,N}$，除以 $\rho_{1,j}^N$ 后，密度就是以 $f_{0,N}$ 作目标的 $U_j^N$ 乘以 $E_\pi h_j^N/\Delta_N$。该比有固定正上下界。按 (3) 对任一柱测试，先将 $U_j^N$ 换成固定大 $m$ 的连续 $U_j^m$，再取 $\rho_{1,j}^N$ 的弱极限，最后送 $m\to\infty$，就有带权极限。取柱测试一，用 $\lambda_{j,N}$ 总质量趋一得 $E_\pi h_j^N/\Delta_N\to u_1^{-1}$。这给 (5) 的全极限和协变性。

对任何有限支撑有界边场 $v_j$，由交换 $j,k$ 及两份图样，
$$
 \begin{split}
   E_\pi\sum_j U_j v_j^2
         -\sum_{j,k}\mathcal B_{jk}(v_j(\eta)v_k(\zeta))
    =\frac12\sum_{j,k}\mathcal B_{jk}
         \left[\left(\sqrt{R_{jk}}v_j(\eta)
                      -\frac{v_k(\zeta)}{\sqrt{R_{jk}}}\right)^2\right].
 \end{split}
$$
特别对柱函数 $f$ 取 $v=D f$，有
$$
 \boxed{\begin{aligned}
   E_\pi\sum_j U_j (D_j f)^2
           -\langle f,(I-T^2)f\rangle_\pi
    &=\frac12\sum_{j,k}\mathcal B_{jk}
         \left[\left(\sqrt{R_{jk}}D_j f(\eta)
                     -\frac{D_k f(\zeta)}{\sqrt{R_{jk}}}\right)^2\right]
       \ge0 .
 \end{aligned}}                                                     \tag{6}
$$
同样对所有连续且 $\sum_j\|D_j f\|_\infty<\infty$ 的 $f$ 成立。按远处填定作柱逼近，梯度的各项有原有的上确界上盖，利用 (3) 与平方配对的对角上盖即可。

(5)、(6) 使用同一份真实行函数。前式在一次环境重权中读取它，后式在原面律中读取。平方余项虽有正号，还不知道对高度 $N$ 的一般预测能否再多支付完整的 $N^{-1}$。本页也没有声称 $U_j$ 只读有限范围。
