# 一次响应重权下的精确磁荷

在原格采用[披露核 (1)–(6)](reveal.md)、t15j [任意高差 (1)–(4)](../../20261211-ising-c4-05/evolution/height.md)、[单站标定](../../20261211-ising-c4-05/evolution/calibration.md)、[同层及邻层比值 (1)–(4)](../../20261211-ising-c4-05/evolution/doob.md)、[幂重权 (1)–(4)](../../20261211-ising-c4-05/evolution/balance.md)及所列候选输入。参考 t13v [磁荷的梯度表示 (1)](../../20261211-ising-kac-fold/modular/path.md)和 t13s [有号远点](../../20261211-tangent-uniqueness/higher/signed.md)。本页把原格全部有限面柱函数的精确梯度表示和一次响应的环境概率接合。

## 结论与界限

令 $T$ 为自伴的正式一步真层传递，$\pi$ 为平稳面律，$v_i(\eta)=\eta_i$，$D_i$ 为单站正减负的半差。令 $q_N=E[\sigma_0\sigma_{Ne_3}]$，$g_N=\sqrt{q_N}$，
$$
 f_N=T^N v_0,\quad h_j^N(\eta)=D_jT^N v_j(\eta),\quad
 \rho_{1,j}^N(d\eta)=\frac{h_j^N(\eta)}{E_\pi h_j^N}\,\pi(d\eta).
$$
$\rho_{1,j}^N$ 的局部极限 $\rho_{1,j}$ 为 t15j 的一次重权，含单站标定系数。

存在水平平移协变的概率族 $\lambda_j$，对于全部面柱函数 $\varphi$，
$$
\boxed{\begin{aligned}
     \ell(\varphi)
       &=\lim_{N\to\infty}\frac{\langle f_N,\varphi\rangle_\pi}{q_N}
         =\sum_j\int D_j\varphi\,d\lambda_j ,\\
     d\lambda_j&=L_j\,d\rho_{1,j},\qquad
        \int (L_j^a+L_j^{-a})\,d\rho_{1,j}\le C_a
                             \qquad(0<a<\infty).
\end{aligned}}                                                       \tag{1}
$$
这里的 $\lambda_j$ 同时给所有局部读数精确表示。没有证明 $L_j$ 是常数。有了 (1) 可以用任意大固定阶的 Hölder 比较 $\lambda_j$ 和 $\rho_{1,j}$ 的事件。两者还可同时略去站 $j$ 的符号，后一结论由条件 Jensen 保留。此页未证 $\lambda$ 对任意指定的传递核左不变，故与 t13v 取时间平均得到的左不变表示需区分。

## 后验的梯度表示

令 $\xi\sim\pi,\eta\mid\xi\sim\nu_\xi=T(\xi,\cdot)$，在 $\eta$ 上作[披露稿](reveal.md)的试验。$\mu_s$ 为在 $\xi$ 和至 $s$ 的历史下 $\eta$ 的后验。记
$$
           a_i(s)=\operatorname{Cov}_{\mu_s}(\eta_i,f_N),\qquad
           p_i(s)=\mu_s(\eta_i=-1).
$$
已披露的行一律不计。定义非负函数
$$
  G_{j,N}^\xi(\eta)=
   E_{\rm clock}\int_0^\infty
       \sum_{i\ {\rm 未披露}}\frac{a_i(s)}{2p_i(s)}
                                    W^s_{ij}(\eta)\,ds .
$$
时钟期望只对给定的 $\xi,\eta$ 取，$W^s$ 还含 $s$ 以前的历史。后验极化再用披露核 (1) 给
$$
       \operatorname{Cov}_{\nu_\xi}(f_N,\varphi)
            =\sum_j E_{\nu_\xi}[G_{j,N}^\xi\,D_j\varphi] .        \tag{2}
$$
确实披露的负号指示为 $(1-\eta_i)/2$，两份协方差与披露率合为 $a_i(s)\operatorname{Cov}_{\mu_s}(\eta_i,\varphi)/(2p_i(s))$。有限盒中到无穷时间已读出整张表。传递 (2) 时，$|a_i(s)|\le C\|f_N\|_\infty p_i(s)$，$W^s_{ij}\le C e^{-2s}H_{ij}$ 对 $i$ 和 $s$ 可和，$\varphi$ 只有有限个非零梯度。固定 $N$ 时 $f_N$ 是连续的，可先一致逼近，披露核在每个固定 $s$ 仍用 t15j [连续核末节](../../20261211-ising-c4-05/evolution/reveal.md)的无限体积极限。这给完整的 (2)。

## 给定前层的双向矩

以下范数均在 $\xi$ 已给定下取，对 $\xi$ 一致。任意固定 $1\le q<\infty$，$N$ 足够大且 $|j|\le N/4$ 时，
$$
 \boxed{\qquad
    \left\|G_{j,N}^\xi/h_j^N(\xi)\right\|_{L^q(\nu_\xi)}
       +\left\|h_j^N(\xi)/G_{j,N}^\xi\right\|_{L^q(\nu_\xi)}
                 \le C_q .
       \qquad}                                                     \tag{3}
$$
先对所有 $k$ 有
$$
      \|D_k f_N\|_{L^q(\nu_\xi)}
                  \le C_q r_{kj}(\xi) h_j^N(\xi),\qquad
      \|1/D_j f_N\|_{L^q(\nu_\xi)}\le C_q/h_j^N(\xi).             \tag{4}
$$
若 $d=1+|k-j|\le 4N$，则 $D_k f_N$ 与 $h_k^N(\eta)$ 在清洁远端作固定倍 Harnack 比较。使用 t15j [逐行比值 (2)](../../20261211-ising-c4-05/evolution/doob.md)，其二者任意固定正负阶矩根与 $h_k^N(\xi)$ 同阶。在 $\xi$ 上，$h_k^N(\xi)/h_j^N(\xi)\asymp r_{kj}(\xi)$。为留足比较余量可把两处高度一同乘充分大的常数，按各自的竖向固定倍比较和[同层比值 (2)](../../20261211-ising-c4-05/evolution/ratio.md)处理。若 $d>4N$，把远端点在自身高度的小清洁盒上投影，得
$$
        D_k f_N(\eta)\le C g_N \alpha_k^\eta(d).
$$
这里 $\alpha^\eta$ 为贴壁侧顶振幅。它与 $h_k^d(\eta)/g_d$ 同阶，故其条件矩根至多 $C_q\alpha_k^\xi(d)$。后者与 $r_{kj}(\xi)\alpha_j^\xi(d)$ 同阶，$\alpha_j^\xi(d)\lesssim\alpha_j^\xi(N)$。这就得到 (4) 的远部。

按[披露核 (1)](reveal.md)，有
$$
          a_i(s)=\sum_k E_{\mu_s}[W^s_{ik}D_k f_N] .
$$
取条件 $L^q$ 范数，先用条件 Jensen，再将任一项中的两因子按 $2q$ 次 Hölder 分开。给定前层后，先抽历史、再抽终图样与抽出真图样和时钟的联合分布相同。故披露核 (2) 和 (4) 给
$$
 \begin{split}
      \|a_i(s)\|_q
       &\le C_q e^{-2s} h_j^N(\xi)\sum_k K_0^\xi(i,k)\,r_{kj}(\xi)\\
       &\le C'_q e^{-2s} h_j^N(\xi)\,r_{ij}(\xi).
 \end{split}
$$
末式因 $K_0^\xi(i,k)r_{ki}(\xi)\lesssim H_{ik}$，见[截短比值 (4)](reveal.md)或直接用两根振幅。再对 $G_{j,N}^\xi$ 中 $a_i W^s_{ij}$ 使用 $2q$ 阶 Hölder。$p_i(s)\gtrsim e^{-2s}$ 于未披露行，故
$$
      \|G_{j,N}^\xi\|_q\le
       C_q h_j^N(\xi)\int_0^\infty e^{-2s}
                \sum_i K_0^\xi(i,j)r_{ij}(\xi)\,ds
             \le C'_q h_j^N(\xi).
$$
上盖不依赖 $|i|,|k|$ 的任何截断。

对倒数，只保留 $i=j$、$0\le s\le1$。若 $j$ 尚未披露，由对角下界和非负性，
$$
        W^s_{jj}\ge c,\qquad
        a_j(s)\ge c E_{\mu_s}D_j f_N .
$$
给定 $\eta$ 以后，$j$ 至 $s$ 仍未披露的概率至少为 $e^{-2}$。对时间和时钟在此事件上归一并用 Jensen 得
$$
    E_{\nu_\xi}(G_{j,N}^\xi)^{-q}
       \le C_q \int_0^1 E\big[(E_{\mu_s}D_jf_N)^{-q}\mid\xi\big]ds
       \le C_q E_{\nu_\xi}(D_j f_N)^{-q}.
$$
再用 (4) 就是 (3) 的下盖。

## 把高度送远

设 $\Delta_N=q_N-q_{N+2}\asymp q_N/N$。按[任意高差稿中远高度送到无穷](../../20261211-ising-c4-05/evolution/height.md#远高度送到无穷)的高阶插值，同一论证对固定面柱函数给
$$
 \ell(\varphi)=\lim_{N\to\infty}
           \frac{\langle f_N,(I-T^2)\varphi\rangle_\pi}{\Delta_N}.
                                                                    \tag{5}
$$
具体地 $e_N=\langle T^N v_0,\varphi-\ell(\varphi)v_0\rangle_\pi$ 为 $O_\varphi(q_N N^{-\gamma})$，来自有号磁首项。由正压缩谱，固定 $m$ 阶差为 $O_{m,\varphi}(N^{-m}g_N)$。取步长 $H=\lfloor N^{1-\gamma'}\rfloor$，$0<\gamma'<\gamma$，将二步差用 $m$ 个等距样本作次数 $m-1$ 的插值，系数为 $O_m(H^{-1})$，余项为 $O_m(H^{m-1}N^{-m}g_N)$。选 $(m-1)\gamma'$ 大于磁幂上指数，即得 $e_{N+2}-e_N=o(\Delta_N)$。一般柱函数先取翻号奇部，无奇部时相关为零。

(5) 的分子正是 (2) 左侧在 $\pi(d\xi)$ 下的平均。用真实一步核的对称联合律定义
$$
       \lambda_{j,N}(d\eta)
         =\frac{\pi(d\eta)}{\Delta_N}
                     \int T(\eta,d\xi)G_{j,N}^{\xi}(\eta).
$$
于是 $\sum_j\int D_j\varphi\,d\lambda_{j,N}$ 趋于 $\ell(\varphi)$，且取 $\varphi=v_j$ 得每个固定 $j$ 的总质量趋一。

令 $L_j^N=d\lambda_{j,N}/d\rho_{1,j}^N$。有 $E_\pi h_j^N\asymp\Delta_N$，由[单站标定](../../20261211-ising-c4-05/evolution/calibration.md)与镜像差，或[幂重权 (3)–(4)](../../20261211-ising-c4-05/evolution/balance.md)。对任意固定 $q\ge1$，
$$
      \int [(L_j^N)^q+(L_j^N)^{-q}]\,d\rho_{1,j}^N\le C_q
                          \qquad (|j|\le N/4).                    \tag{6}
$$
先在给定 $\eta$ 下用 Jensen，再恢复联合律 $\pi(d\xi)T(\xi,d\eta)$。此时对任一 $a=\pm q$，只需上盖
$$
  \frac1{E_\pi h_j^N}
   \int \pi(d\xi)h_j^N(\xi)\,E_{\nu_\xi}
        \left[\left(\frac{h_j^N(\eta)}{h_j^N(\xi)}\right)^{1-a}
              \left(\frac{G_{j,N}^\xi(\eta)}{h_j^N(\xi)}\right)^a\right] .
$$
括号由 t15j 邻层比值和 (3) 在条件下作 Cauchy 即得。

最后取可数站的共同局部弱极限。$\rho_{1,j}^N\to\rho_{1,j}$。任一固定有限片上的条件密度按 Jensen 有 (6) 的同一上盖，送 $N$ 到无穷再按扩大有限片的密度鞅收敛，得 (1) 的正负矩。若所取族尚未协变，先对水平大方片内的平移求平均再取共同局部极限。因 $\ell$ 平移不变且各固定站的 (6) 常数统一，有限片 Jensen 与同一鞅论证仍适用。$0<a<1$ 用已有一次矩。这样得到的是精确的原格磁荷表示，尚未比较两枚不同磁场切线。
