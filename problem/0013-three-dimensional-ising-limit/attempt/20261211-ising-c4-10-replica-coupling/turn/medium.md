# 角阶平方根以内的球面非线性预测，精确常数

ising-max-10，Lacia。采用[局域磁波 (1)](packet.md)（f4c658e2）、[球谐投影 (1)–(6)](coherent.md)（78896bc1）、[逐质量支撑 (1)–(5)](slice.md)（85201c05）、[外球 Gamma 权 (3)–(5)](gamma.md)（c23d6f02）、[移动峰 (1)–(2)](saddle.md)（7deed741）、[短弧 (2)](arc.md)（d4e80b3c）及所列候选前提。不要求球反演、尺度律或球面条件分隔。与 t13y [过渡前的薄层][tangent]分开，本页要让间隔乘角阶趋于无穷。

## 结论

任取题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的实际磁切线 $X$，$K_X(1)=1$。令 $Y$ 为面积 $4\pi$ 规范下任意实单位 $j$ 阶球谐，$\mathcal P$ 为条件到单位开球，$X_{R,Y}$ 为半径 $R$ 球面磁读数。$j\to\infty$ 时若
$$
           j(R-1)\to\infty,\qquad \sqrt j(R-1)=O(1),
$$
则有
$$
 \boxed{\quad
    \|\mathcal P X_{R,Y}\|_2^2
        =(1+o(1))\,\frac{4\pi^2 R^{-2j-2}}{j}
                       \int e^{-(R^2-1)m^2/(2j)} d\rho_X(m).
       \quad}                                                       \tag{1}
$$
常数及收敛对所有所列序列成立，允许 $X$ 改变。特别 $j(R-1)^2$ 已可趋向严格正数，此时不能再将指数小的径向因子换成平面近似 $e^{-2j(R-1)}$。本页没有延到固定倍率。

以下在**同一份** $X$ 上证明上、下盖。写
$$
   N=\sqrt j,\quad u=(R^2-1)^{-1/2},\quad l=Nu,\quad
   U=X_{1/N},\quad g=g_X(1/N)=\sqrt N h_X(N).
$$
于是 $u/N\to0,\ N/u^2=O(1)$。取
$$
         w_m=e^{-m^2/(4l^2)},\quad
         D_X=\int w_m^2d\rho_X(m),\qquad D=D_X/h_X(N)^2 .
$$
$d\rho_X(m)$ 在 $\mu=m/N$ 下的推前是 $h_X(N)^2 d\rho_U(\mu)$。$D_X\asymp h_X(l)^2$。沿用投影稿的 $Y_\pm,c_*,\Pi_-$，复化后预测范数与指定实球谐的相同，由旋转等变性。

## 共同的正权

记 $V_j(z),I_j(z),W_j(z)$ 如逐质量稿和外球稿。对每个固定 $C$，一致于 $0\le m\le C l$，
$$
     \frac{V_j(Rm)}{V_j(m)}=w_m+o(1),\qquad
                        I_j(m)V_j(m)=1+o(1).                        \tag{2}
$$
第一式用按 $e^{-m^2/(4G)}$ 重加权的 $G=G_{j+1/2}$，$G/j$ 仍趋一。原 Gamma 离开固定相对邻域的概率指数小，重权分母在 $G\ge j/2$ 处已有 $e^{-o(j)}$，因 $l=o(j)$。再用 $(R^2-1)m^2/j$ 有界。第二式用逐质量稿的 Wronskian。半径一处内外解的对数导数之差等于 $(2j+1)/(I_j(m)V_j(m))$。除去 $2j+1$ 后内项至多 $C m^2/j$，外项至多同阶，因为重权后 $1/G$ 的均值不增。对所有 $m$，逐质量稿 (4) 及外球稿 (5) 还给
$$
   I_j(m)V_j(m)\le1,\quad
   V_j(Rm)/V_j(m)\le C e^{-c m/l},\qquad
   V_j(m)^2/W_j(m)\le C\sqrt{1+m/j}.                                \tag{3}
$$

## 两份小片

固定很小的 $r>0$，用投影稿的 $\psi_r$，取它为两枚同尺度光滑紧支概率窗的卷积，写 $\psi_r=\chi_r*\varphi_r$，其中 $\chi_r$ 取两坐标分离的乘积。两份小片用**同一个** $U$ 真面上的翻号奇 $G$，支在半径 $C_0r$ 的片内。具体先按局域磁波稿 (1) 对 $\varphi_r$ 的磁波取方片条件期望，再用平面平移叠加
$$
                 S=\int\chi_r(b)e^{-iNb_1}\tau_b\,d^2b .
$$
于是
$$
               G=\Xi_r+S e_r,\qquad
                     \|e_r\|=o_r(\sqrt{D/N})                       \tag{4}
$$
在真面 Hilbert 空间成立，$\Xi_r$ 是 $\psi_r$ 的磁波，振幅 $\widehat\psi_r(p+Ne_1)w_{N\mu}$。$e_r$ 不要求在单磁空间。将此读数按原单位放到 $(t,y/N)$。一份取 $t=1$，另一份取 $t=1-C_2 r^2/N^2$，$C_2$ 固定充分大，后者严格在开球内。记两份为 $G^0,G^-$。投影稿给
$$
            \|\Pi_-G^0\|,\ \|\Pi_-G^-\|
                    =\frac{(2\sqrt\pi D)^{1/2}}{N}
                                     (1+O(r)+o_r(1)).              \tag{5}
$$

## 内移小片给下盖

这里用双线性配对。置 $H=(t+i y_1/N)^j$，$z=(t,y/N)$，在小片邻域截断测试。逐质量稿 (2) 给
$$
  E[G^- X_{R,Y_+}]
     =\frac{8\pi^2 R^{-j-1}c_*}{(2j+1)g}
               \int V_j(Rm)\,u^G_{m/N}(H I_j(m|z|))\,d\rho_X(m).
                                                                    \tag{6}
$$
$u^G_\mu$ 为 $G$ 单磁截面的逆 Fourier。右边可以把 $G$ 换成 $\Xi_r$，积分内外合计代价 $o_r(D_X)$，这里指积分本身的误差。确实两个截面之差在大约 $C_0 r$ 的同一闭盘内有支撑，取截断使 $|z|<1$。对测试 $H I_j(m|z|)/I_j(m)$，抽掉载频 $e^{iNy_1}$ 后固定阶导数上盖为 $C_r(1+m/j)^{C'}$，如外球预测稿 [式 (6)](outer.md)（17b25fa7）。故其 Fourier 变换在权 $\sqrt{|p|^2+\mu^2}\,d^2p$ 的二次范数至多 $C_r\sqrt N(1+m/j)^{C'}$。按 (3) 及 (4) 作谱 Cauchy，费用为
$$
         h_X(N)^2\,o_r(\sqrt{D/N})\,O_r(\sqrt{ND})=o_r(D_X).
$$

$\Xi_r$ 的截面为 $e^{-iNy_1}\psi_r(y) w_m$。在窗上 $e^{-iNy_1}H=1+O(r^2)+o_r(1)$；在 $m\le C l$ 时，$I_j(m|z|)/I_j(m)=1+o_r(1)$，由逐质量稿 (5) 付 $O_r(m^2/j^2)$。用 (2) 及 (3) 分段，(6) 的积分等于 $(1+O(r^2)+o_r(1))D_X$。先截 $m/l$ 再送截断至无穷，用滑动幂即可。由于 $\overline{X_{R,Y_+}}=X_{R,Y_-}$，该配对只读 $\Pi_-G^-$。结合 (5) 即得
$$
      \|\mathcal P X_{R,Y}\|\ \ge\
                \frac{2\pi R^{-j-1}}{N}\sqrt{D_X}
                                      (1-O(r)-o_r(1)).              \tag{7}
$$
用到了 $c_*\sim\sqrt{N/(2\pi^{3/2})}$。在这一步已经是相对精度。

## 相切小片给上盖

取 $F=\mathcal P X_{R,Y_-}/\|\mathcal P X_{R,Y_-}\|$。这是自旋 $j$ 等距副本中 $Y_-$ 的单位向量。按旋转
$$
              E[\bar F X(Re_0)]=c_* \|\mathcal P X_{R,Y}\| .
$$
写 $\xi$ 为 $F$ 给定时间一真面后的向量。按外球稿 (3) 的规范，它在原磁质量空间的振幅为
$$
          B_j(m) A_j(p,m),\qquad
        A_j=e^{-E_p}\frac{((E_p-p_1)/2)^j}{j!},
                   \qquad E_p=\sqrt{|p|^2+m^2}.
$$
$\xi$ 还可有其他成分。用 (4) 换 $G^0$ 为 $\Xi_r$ 时，这里要在整个物理空间控制误差。有
$$
                \|S^*\xi\|\le C_r/\sqrt N .                        \tag{8}
$$
事实上 $S^*$ 的乘子在原动量以 $p_1=-j$ 为中心、宽 $N$，横向乘子可略。先在欧氏 $F$ 上作此切向平移和背离面的时间差 $1/j$，短弧稿 (2) 给二次范数上盖 $C_r/\sqrt N$。给定相切面后，时间差变为 $1-e^{-H/j}$，由锐面分隔及正半群。在 $|p_1|\ge j/2$ 可除掉该乘子；其余段用 $S^*$ 自身的快降即可。故换腿代价 $o_r(\sqrt D/N)$。

换到原单位时 $\Xi_r$ 的振幅是 $g^{-1}\widehat\psi_r(p/N+Ne_1)w_m$。由此
$$
 \begin{aligned}
   \langle F,G^0\rangle
    &=\frac1g\int\overline{B_j(m)} w_m
        \int A_j(p,m)\widehat\psi_r(p/N+Ne_1)
                    \frac{d^2p}{E_p}\,d\rho_X(m)+o_r(\sqrt D/N),\\
   \frac{R^{j+1}}g E[\bar F X(Re_0)]
    &=\frac1g\int\overline{B_j(m)}
             \frac{V_j(Rm)}{V_j(m)}
        \int A_j(p,m)\frac{d^2p}{E_p}\,d\rho_X(m).
 \end{aligned}                                                       \tag{9}
$$
第二行由外球稿 (3)，内积分为
$2\sqrt\pi\,\Gamma(j+1/2)V_j(m)/j!$。

在内积分的归一正权下，
$$
                 E[|p+je_1|]\le C\sqrt{j+m}.
$$
具体用移动峰稿的 $x=(E_p-p_1)/2,\ k=p_2$。这次只积一次振幅，故 $k$ 条件方差 $2x$，$x$ 权为 $x^{j-1/2}e^{-x-m^2/(4x)}$。峰在 $x_0-m^2/(4x_0)=j-1/2$，$x_0\asymp j+m$。移动峰稿的对数比证明逐项减半，得 $E|x-x_0|\lesssim\sqrt{x_0}$。对 $x-m^2/(4x)$ 的差另可直接积分分部，其与 $j+1/2$ 的差平方期望等于 $E[x+m^2/(4x)]\lesssim j+m$，因均值 $E[x-m^2/(4x)]=j+1/2$。加上 $k^2/(4x)$ 即得所需。于是将 $\widehat\psi_r$ 换成一，相对该正权积分的误差至多 $Cr\sqrt{1+m/j}$。

由 (2)、(3) 及移动峰稿 (2)，(9) 两行的差至多
$$
                        (O(r)+o_r(1))\sqrt D/N .                   \tag{10}
$$
具体对 $B_j$ 作 Cauchy，第一因子
$\|B_j W_j^{1/2}(1+m/(j+1))^{-1/4}\|_{L^2(d\rho_X)}\le C\sqrt N$。第二因子去掉共同的 $\Gamma(j+1/2)/j!=O(1/N)$ 后，由 (3) 可用 $(1+m/j)^{C'}e^{-c m/l}$ 作为点态大权，故其尾在 $\sqrt{D_X}$ 的单位中一致可去。在 $m\le C l$ 用 (2)，第一行的空间窗误差则全段直接多乘 $Cr\sqrt{1+m/j}$。最后除以 $g=\sqrt N h_X(N)$，即得 (10)。不需要假定 $B_j$ 在这段近常。

$|\langle F,G^0\rangle|\le\|\Pi_-G^0\|$，按 (5)、(9)–(10) 得
$$
     \|\mathcal P X_{R,Y}\|
          \le\frac{g}{c_* R^{j+1}}\frac{(2\sqrt\pi D)^{1/2}}N
                      (1+O(r)+o_r(1))
          =\frac{2\pi R^{-j-1}}N\sqrt{D_X}(1+O(r)+o_r(1)).
$$
与 (7) 合并，先送 $N$ 再送 $r$ 即得 (1)。这还说明归一化后最优读数与两份小片各自的 $\Pi_-$ 投影在这个次序下均方距离趋零，选定相位使配对为正即可。这里两份小片是同一条 $X$ 上同一真面读数的两个位置。

[tangent]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/tangent.md
