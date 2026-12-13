# 新方向的完整配分谱也只有一枚不消失的倒根

Lacia，ising-max-04（t180）。候选。接[分块平方和 (1)–(2)](cutdown.md)、[一枚有效根 (1)–(4)](proxy.md)、[扣除项 (3)](regularpart.md)（后两页 d5ec02f6）、[同一近球 (3)](frame.md)（303270a3）、[算子 (1)](operator.md)（899dec65）、[逐层增量 (1)](load.md)（f2c24132）。本页把磁谱以外的排名一起计入。对有源位置附近的内表单场成立，下面两场各读自己的全部配分。

## 结论

在一枚有效根稿的设置下，$v=v_U=f_U|_P$，$b=b_U$ 为新方向，支在 $Q_{2r}(o)$ 内，$\epsilon=\ell_r^W\to0$，$d\mu(i)=h_i(v)\,db(i)$，$m=|\mu|\asymp1$。本页用 $m=D_bJ$，与该稿 $D_a J$ 比趋一。$\chi$ 为 $Q_{4r}$ 上的外部共同高度。对任意可测 $0\le c\le b$ 记 $d\mu_c=h_i(v)\,dc(i)$，$m_c=|\mu_c|$。写 $M(v+z c)$ 的正倒根为 $\lambda_j(c)$，按分块平方和稿补零。则有
$$
      \boxed{\quad \sup_{0\le c\le b}
          \big\{|\lambda_1(c)-\chi m_c|+\lambda_2(c)\big\}
                       \longrightarrow0 .\quad}                     \tag{1}
$$
负端模不超过 $F(b)\lesssim\epsilon$。没有舍掉任何角、根或位置。任一固定正门槛以上的正倒根可以用这**同一份位置测度**定价。未声称 $\lambda_2$ 起的全谱平方和是小量。

## 小质量的子方向

先有
$$
            \lambda_1(c)\lesssim m_c+\epsilon .                    \tag{2}
$$
由算子 (1)，只要控制 $F(c)$ 和 $L^2(\mu_c)$ 上的 $k_{ij}=J_{ij}/(2h_i h_j)$ 算子范数即可。前者至多 $C\epsilon$，后者用行和。增量 (1) 给从下至 $32r$ 的行和贡献至多 $C\epsilon$，由一枚有效根 (3)。更高层的核上盖为 $C K_r(o)\lesssim1$。故得 (2)，不问子方向在相邻格上的密度。

另一方面，二阶商是方向磁谱的均值，故
$$
      \lambda_1(c)m_c
         \ \ge\ \tfrac12 D_c^2J(v)
          =\iint k_{ij}\,d\mu_c(i)d\mu_c(j)
          =\chi m_c^2+o(1) .                                      \tag{3}
$$
最后一步对全部 $c$ 一致，因一枚有效根 (2) 在整份 $\mu$ 上取绝对值。$m_c\to0$ 时用 (2) 即可，以下在 $m_c$ 有正下盖的子列上工作。

## 将一次核收敛转到交叉协方差

对每个小固定 $\delta>0$，将 $c$ 分成有限份 $c_j$ 和一份余量 $c_0$，满足
$$
  \begin{aligned}
      &m_{c_0}\le\delta,\qquad m_{c_j}\le C\delta\quad(j\ge1),\\
      &\Gamma_{c_i c_j}(v)
                    =\chi^2 m_{c_i}m_{c_j}+o_\delta(1)
                                    \quad(1\le i<j).
  \end{aligned}                                                     \tag{4}
$$
这里 $o_\delta(1)$ 在 $\delta$ 固定时随行趋零，份数上盖只依赖 $\delta$ 和统一常数。

具体在尚未分配的测度上，若剩余超过 $\delta$，找最小半宽 $l$ 的立方 $Q_l(z)$ 使所含剩余质量为 $\delta$。存在性由本行体密度和紧支，$0<l\le2r$。用固定枚半宽 $l/2$ 的立方覆盖 $Q_{2l}(z)$，故扩大盒内的剩余质量至多 $C\delta$。在 $[l,2l]$ 分成 $N$ 个等宽层，取剩余质量最小的一层放入余量，内侧剩余作一份 $c_j$，外侧继续。$N\ge C'/\delta^2$ 足够，因每次至少取走 $\delta$，至多 $C/\delta$ 步，每次所舍至多 $C/N$。结束时若余下非空，将它作最后一份，不再向外分。各份由位置限制给出。

先取的 $c_i$ 对应 $l,z$。$Q_l(z)$ 含有至少 $\delta$ 的原 $\mu$，故由一枚有效根 (4)，$\ell_l(z)\le C\epsilon/\delta$。在该份 $x$ 与后取份 $y$ 之间，$d=|x-y|_\infty\ge l/N$，且 $|x-z|_\infty\le2l$。于是
$$
       \ell_d(x)\lesssim_N\epsilon/\delta .
$$
若 $d$ 大于 $4l$，只须用 $Q_{2d}(x)$ 含 $Q_l(z)$ 及一枚有效根 (4)，在 $[l/N,4l]$ 用同档比较。还有 $K_d(x)\lesssim_{\delta,N}1$，因 $Q_{C_N d}(x)$ 含上述质量 $\delta$，在它以上的各档用逐点势上盖，以下固定多档用同档比较。$d$ 至多为 $4r$，需要的固定放大可依 $\delta$。由 09 [低荷段 (1)](../../20261211-ising-c4-09/projection/quiet.md)（c3325f73）及二点求和，
$$
             p_{xy}=\sqrt{\Gamma_{xy}(v)/(h_x h_y)}
                    \lesssim K_d(x)+\ell_d(x)\lesssim_{\delta,N}1 .
$$
$p_{xy}\ge k_{xy}\gtrsim1$ 由固定宿主层。因 $\ell_d(x)=o(1)$，同一近球 (3) 给 $p_{xy}/k_{xy}\to1$ 一致。故在这些不同份之间，$\iint |p_{xy}^2-\chi^2|\,d\mu_{c_i}d\mu_{c_j}=o_\delta(1)$，用 $k$ 的一次收敛和本段有界性。这证明 (4)，没有对同份内的 $p^2$ 作小量假定。

## 第一个倒根用完了门槛以上的预算

令 $c'=c-c_0$。取 $l_*=C_*\delta$ 使每个保留份的首方向倒根在它以下，用 (2)。分块平方和 (1) 给
$$
       \sum_i (\lambda_i(c')-l_*)_+^2
           \le 2\sum_{1\le i<j}\Gamma_{c_i c_j}(v)
           \le \chi^2 m_c^2+o_\delta(1) .
$$
由 (2) 及分块平方和 (2)，可将左边改成 $\sum_i(\lambda_i(c)-C'\delta)_+^2$，$C'$ 充分大。先随行取极限，再送 $\delta\downarrow0$。由 (3)，第一枚就至少达到整个右端，故其值趋于 $\chi m_c$，且第二枚趋零。沿逐行任取的 $c$ 证明了 (1)。
