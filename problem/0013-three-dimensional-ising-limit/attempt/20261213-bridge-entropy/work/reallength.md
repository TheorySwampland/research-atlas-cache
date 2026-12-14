# 单条实际轨道的真长度谱总变差收敛与逐阶亏损

## 1　结论

沿用[实热稿第 1 节](coneflow.md)、12 [临界边 (1)、(3)][edge]及 03 [相对窗 (2)–(4)][window]的全部候选前提。题定三维格、最近邻、单位耦合、精确临界、零外场、无限自由态。每次只在一枚实际磁切线 $X$ 的同一增广网内运算，$K_X(1)=1$。以下为纸面候选。无需正磁权、纯幂二点、整锥标准性或有限整锥模期望。

写 $H=M^2$、$Q=\Lambda^2$、$w_t=J_X[e^{-tm^2/2}]$，$\Lambda$ 为真长度。把 12 的临界边测度 $\nu_{1/(2t)}$ 记为 $P_t$，其极限 $\nu_0$ 记为 $P_\infty$。具体地
$$
 R_t=e^{Q/(2t)}w_t,\qquad P_t(f)=\langle R_t,f(\Lambda/t)R_t\rangle,\qquad
 P_\infty(dm)=p(m)\,dm,\quad
 p(m)=m^{-1}\|a(\log m+i\pi/2)\|^2 .
$$
$R_t$ 只在有限长度窗内使用。$a$ 为整锥标准部分的磁质量振幅，可恒零。$p$ 在正半轴连续。12 的输入是 $P_t$ 模糊收敛于 $P_\infty$，包括零端，且各固定正 Gaussian 权下有界并收敛。

**候选定理。** 对每一 $B<\infty$，
$$
       \boxed{\ \|P_t-P_\infty\|_{\mathrm{TV}([0,B])}\longrightarrow0 .\ } \tag{1}
$$
更细地，固定 $J\Subset (0,\infty)$ 为紧区间，任取 $b<\infty$。对所有 $I\subset J$ 长度至多 $b/\sqrt t$ 的区间，任取可测 $|g|\le1$，有
$$
 \boxed{\ \sup_{I,g}\sqrt t\left|
     \int_I g\,d(P_t-P_\infty)\right|\longrightarrow0 .\ }             \tag{2}
$$
所以可分辨单个高阶矩，不必先对相对阶数窗求和。令 $Y_R=\sigma_{\log R}X$、$q_R=R K_X(R)$，用 03 的规范
$$
 b_n(Y)=\frac{\|\Lambda_Y^n w_{2,Y}\|^2}{2^n n!},\qquad
 h_n(Y)=\frac{\|(2M_Y)^n w_{2,Y}\|^2}{2^n n!}.
$$
在 $R\to\infty$，$m_n=\sqrt{n/(2R^2)}\in J$ 时一致有
$$
      \boxed{\ 4R^2 m_n q_R\, b_n(Y_R)=p(m_n)+o(1).\ }              \tag{3}
$$

**若 C 失败**，则每个预先指定的 $m_*>0$ 都存在一枚实际切线 $X$ 和 $\epsilon>0$，对每个固定 $D<\infty$，凡 $R$ 充分大，均有
$$
    \boxed{\qquad b_n(Y_R)\le(1-\epsilon)h_n(Y_R)
                \qquad (|n-2R^2m_*^2|\le D R).\qquad}                \tag{4}
$$
同一 $X,\epsilon$ 适用于所有 $D$，门槛可依赖 $D$。特别可取 $m_*=1/\sqrt2$，在每个大整数 $n$ 取 $R=\sqrt n$。相形之下 03 [相对窗 (3)][window] 测的是 $[n,Ln)$ 内两列的和。这里没有假设全磁质量 $\rho_X$ 有连续密度，甚至允许它有奇异部分。

## 2　同步移动的长度窗

取实光滑 $\chi$，支撑在正紧段上，乘子参数为 $m=\Lambda/t$。点表示固定长度算子时的 $\partial_{\log t}$。实热稿 (2) 取 $c=0$，另加动窗的导数，得到
$$
   -\dot P_t(\chi^2)=t\|M\chi R_t\|^2-t^{-1}P_t((\chi')^2).
                                                                    \tag{5}
$$
这里 $c=0$ 未去截断，故该式只用局部乘子平方公式。动窗给 $-P_t(m(\chi^2)')$，正好抵消原来的交叉项。右边负部按 $dt/t$ 可积，因此每个这种窗的正能量按 $dt/t$ 可积。

还需要两阶一致界。取任一有限 $B$，在当前实数 $t$ 暂时固定 $s=t^{-2}$，让 $u$ 在零的小复圆盘变动。12 [全核][edge]给出恒等式
$$
 e^{-Q/t^2}R_{te^u}=O_s(z)U_s(z),\qquad z=i(e^{-u}/2-1/t).
$$
事实上 $s-i\sqrt s\,z=(2te^u)^{-1}$。右边范数在 $t$ 充分大时一致有界，因 $z$ 落在上半面固定内紧集，外函数 $O_s$ 局部一致收敛，$U_s$ 收缩。恒等式也可只在 $\Lambda\le Bt$ 上读，乘回 $e^{Q/t^2}$ 代价至多 $e^{B^2}$。Cauchy 因而给出
$$
 \sup_{t\gg1}\|\mathbf1_{\Lambda\le Bt}\partial_{\log t}^j R_t\|
           \le C_{B,j},\qquad j=0,1,2.
$$
这里左边先求固定 $\Lambda$ 下的导数，再乘指示函数。于是 $\ddot P_t(\chi^2)$ 有界。$P_t(\chi^2)$ 有有限极限，故 $\dot P_t(\chi^2)\to0$，否则一阶导数在固定宽度的对数段上保持同号且离零有距。由 (5)
$$
                    e_t:=t\|M\chi R_t\|^2\longrightarrow0.             \tag{6}
$$

固定较小开区间 $U\Subset(0,\infty)$，取 $\chi=1$ 于 $\overline U$ 的邻域，$0\le\chi\le1$。对任意实 $f\in C_c^\infty(U)$，极化 (5) 在 $\chi,f$ 上给
$$
 \begin{split}
   -\dot P_t(f)&=t\,\Re H(\chi R_t,f R_t),\\
   P_t(m f')&=2\Re\langle f R_t,\dot R_t\rangle+
                         t\,\Re H(\chi R_t,fR_t).
 \end{split}                                                        \tag{7}
$$
第二行直接对谱测试求导。利用 $A=2\|f\|_\infty$，对 $\chi R_t$ 作二窗分割，窗为 $f/A$、$\sqrt{1-f^2/A^2}$。乘子平方公式和第二窗能量非负给
$$
        \|M f R_t\|^2\le A^2\|M\chi R_t\|^2
                              +\tfrac43 t^{-2}P_t(|f'|^2).
$$
$f=0$ 直接略去。于是
$$
 |P_t(m f')|
   \le C_U P_t(f^2)^{1/2}+2e_t\|f\|_\infty
                         +C_U\sqrt{e_t/t}\,\|f'\|_\infty .           \tag{8}
$$
关键是最后一项为 $o(t^{-1/2})\|f'\|_\infty$。只从 Gaussian 测试的弱极限取差商得不到该阶。

## 3　临界宽度下的总变差

固定 $J\Subset U$。先取 $x\in J$ 和足够小的固定 $h>0$，令 $\eta_{x,h}$ 是非负光滑概率密度，支撑于 $(x-h,x+h)\subset U$，由同一模板平移伸缩而成。设实光滑 $v$ 支于 $(x-h,x+h)$，满足 $\int |v|\,dm\le C_0$、$\|v\|_\infty\le C_0\sqrt t$。取
$$
   f(m)=\frac1m\int_{-\infty}^m[v(r)-\eta_{x,h}(r)\int v]\,dr
$$
并在支撑外作零延拓。则 $\|f\|_\infty\le C_J C_0$，$\|f'\|_\infty\le C_J C_0(1+\sqrt t+h^{-1})$，且 $m f'=v-\eta_{x,h}\int v-f$。代入 (8)，有
$$
 \limsup_{t\to\infty}\sup_{x,v}
       \left|P_t(v)-P_t(\eta_{x,h})\int v\right|
                      \le C_{J,C_0}(\sqrt h+h).                     \tag{9}
$$
确实 $P_t((x-h,x+h))$ 的一致上极限为 $O_J(h)$，由在稍大紧段上有限覆盖及极限的有界密度即得。$P_t(\eta_{x,h})$ 对 $x$ 一致趋于 $P_\infty(\eta_{x,h})$，只用固定 $h$ 下模板族的紧性。

对长度至多 $b/\sqrt t$ 的任一开区间，中心取 $x$，在其内测 $v=\sqrt t\,g$、$g$ 光滑紧支且 $|g|\le1$。由 (9) 和 $p$ 的一致连续性让 $h$ 趋零，就得到 (2) 的光滑测试版。有限 Radon 测度在开区间内的总变差可由这些光滑测试取上确界。闭端点用略宽的开区间包住，稍放大 $J,b$ 即可。用 $O_J(\sqrt t)$ 个这样的小窗覆盖 $J$ 得 (1) 的正紧段版。零端再用 $P_t$ 在 $[0,\infty)$ 上模糊收敛、$P_\infty$ 无零原子，先截去小段后送其宽度趋零即可。对固定正 Gaussian 权的全半轴总变差收敛也成立，由减半指数控制无穷尾。

## 4　单阶矩与同相位的逐阶亏损

置 $t=2R^2$、$k_n(u)=e^{-u}u^n/n!$。由 03 [相对窗 (4)][window]的单位换元，精确有
$$
    q_R b_n(Y_R)=P_t(k_n(tm^2)),\qquad
    q_R h_n(Y_R)=\int k_n(tm^2)\,d\rho_X(m).                         \tag{10}
$$
例如 $Q_{Y_R}=Q_X/R^2$，$w_{2,Y_R}$ 搬回 $X$ 为 $q_R^{-1/2}w_{t,X}$，长度的指数权由 $k_n$ 中 $e^{-tm^2}$ 消掉。

记 $x=m_n$，$L_{t,n}(m)=2tx\,k_n(tm^2)$。$L_{t,n}$ 对 $dm$ 的积分为 $\sqrt n\,\Gamma(n+1/2)/\Gamma(n+1)\to1$。在 $x\in J$ 一致有
$$
             L_{t,n}(m)\le C_J\sqrt t\, e^{-t(m-x)^2}.
$$
由 Stirling 和 $r^2-1-2\log r\ge(r-1)^2$ 即知。取稍大的正紧段，段外的贡献由 Gaussian 权界指数趋零。段内按离中心距离每 $1/\sqrt t$ 分段，由 (2) 得对 $P_t-P_\infty$ 的积分为 $o(1)\sum_{j\ge0}C e^{-j^2}$。再对 $p$ 用连续性，得到 (3)。

由 03 [相对窗 (2)][window]的逆否结论，若 C 失败，某一枚 $X$ 的某个开正紧窗内 $\rho_X$ 的质量严格大于 $P_\infty$。故可取一点 $m_0$ 满足下列情形之一。

1. 全磁质量的绝对连续密度在 $m_0$ 有 Lebesgue 值 $d>p(m_0)$。
2. $\rho_X((m_0-r,m_0+r))/r\to\infty$。若窗内奇异部分非零，按测度微分定理，在其几乎每点对 $dm$ 关于 $d\rho_X$ 求导即得。

把 $X$ 预先伸缩 $m_*/m_0$ 倍，由 03 (4) 两测度同作推前再除同一常数，故可令 $m_0=m_*$。在 (4) 所取阶带上 $|x-m_*|\le C_{D,m_*}/\sqrt t$。第一种情形中 $\liminf\int L_{t,n}\,d\rho_X\ge d$，一致于该阶带。确实只保留绝对连续部分，用以 $m_*$ 为中心的放大 Gaussian 上界对局部 $|d\rho_{\rm ac}/dm-d|$ 作近似恒等核，远端只需从下估。第二种情形 $L_{t,n}\ge c_D\sqrt t$ 在 $|m-m_*|\le1/\sqrt t$ 成立，因上式中的 Stirling 近似在此窗还给下界。故下极限为无穷。结合 (3) 选取 $0<\epsilon<1$，使第一种情形 $p(m_*)<(1-\epsilon)d$，第二种取 $1/2$ 即可。证得 (4)。

(1)–(4) 给出真长度在单条实际轨道上的分辨率。这里的总变差指同一切线的同步移动谱对端点的测度距离，并未推得切线自身沿伸缩的有限路长。所得 (4) 要排除的是一整条轨道上每个大阶数的持久亏损，尚未得到任何反向的真长度下界。

[edge]: ../../20261212-ising-12-scale-flow/cone/edge.md
[window]: ../../20261211-ising-c4-03-even-channel/balance/window.md
