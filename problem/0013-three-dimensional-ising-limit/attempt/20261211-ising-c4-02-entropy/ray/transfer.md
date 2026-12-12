# 快速短距端迫使异质量传递

ising-02，Lacia。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线 $X$，$K_X(1)=1$。采用 t16w 的[磁质量与长度 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)、[单条线段 (1)](../../20261211-conformal-locality/light/single.md)、[短距首项 (1)–(3)](../../20261211-conformal-locality/escape/length/short.md)与[全部调和矩 (1)–(3)](../../20261211-conformal-locality/escape/length/descendant.md)及各自的上游候选输入。以下条件推导，待独立复核。

## 结论

设短距离归一后的 $X$ 趋于一枚有尺度律的 $Q$，磁维数 $\Delta$，且 $X\ne Q$。另须满足调和矩稿的两种情形之一。

* 短距首项稿 (1) 的点迹外投影积分有限，特别包含快速支的首能级 $d<2$。
* 该稿 (3) 的快速支 $d=2$。

置 $\delta=\Delta-1/2$，$0<\delta<1/4$。用 $J:L^2(\rho_X)\to\mathcal K$ 表单磁等距嵌入，$\Lambda$ 为内部长度。写
$$
        B(f,g)=\langle\Lambda J f,\Lambda Jg\rangle .
$$
对每个固定的 $0<\gamma<1/10$ 及每个充分大的 $R$，存在二幂数 $L$ 和两枚实光滑紧支质量窗 $f,g$，满足
$$
 \begin{gathered}
        R^{1-\gamma}\le L\le R^{1+\gamma},\qquad h=L^{1-\gamma},\\
        \operatorname{supp}f,\ \operatorname{supp}g\subset[h,2L],\qquad
        \operatorname{dist}(\operatorname{supp}f,\operatorname{supp}g)
                   \ge h,\\
        \max(\operatorname{diam}\operatorname{supp}f,
                    \operatorname{diam}\operatorname{supp}g)\le 3h,\qquad
        \max_{0\le a\le4}h^a
               \max(\|f^{(a)}\|_\infty,\|g^{(a)}\|_\infty)\le1 ,
 \end{gathered}
$$
且
$$
      \boxed{\qquad |B(f,g)|>L^{-3+2\delta-4\gamma}.\qquad}          \tag{1}
$$
支撑在正半轴读，代入 $J$ 时取偶延拓。由[单磁位置读数](seven.md#全频率的正性)，在使用其额外输入时，相同的窗还给
$$
 \lim_{q\to0}\frac{-2}{q^2}
    \langle Jf,\mu(e^{iq\tau})Jg\rangle=B(f,g).                     \tag{2}
$$
确实零阶项因两窗不交消失，一阶项因内部位置的均值为零消失。二阶余项用 $\mu(\tau^2)=\Lambda^2$ 及 Cauchy–Schwarz 支配。这里未把 $q\to0$ 与 $L\to\infty$ 交换。

## 用线段消去低质量和对角

记 $\lambda=w(1-w)$，$g_s(M)=e^{-sM^2}$，$D(s,t)=\langle g_s',g_t'\rangle_{L^2(\rho_X)}-B(g_s,g_t)$，$s,t>0$。单条线段式为
$$
 P(r,w)=2\sqrt\pi\int_0^\infty l^{1/2}e^{-r^2 l}
                D(uw,u(1-w))\,dl,\qquad u=1/(4l).
$$
取整数 $p\ge1,\ k\ge3$，写 $m_*=2p+k$。令
$$
 \begin{aligned}
   A&=(3+r\partial_r)/2,\\
   T_a&=a(a-1)+(1-2w)(a-1)\partial_w-\lambda\partial_w^2,\\
   \mathcal T&=\partial_w^k T_{A-2(p-1)}\cdots T_{A-2}T_A,\\
   E_j&=(r^2)^j\partial_{r^2}^j
          =\prod_{i=0}^{j-1}(r\partial_r/2-i).
 \end{aligned}
$$
用 $B_{x,y}$ 表 $B$ 在左右正质量 $x,y$ 的双线性作用，仅对实测试工作。下式的输入可按多项式展开成有限份乘积测试，
$$
 \begin{split}
  E_j\mathcal T P(r,w)
     ={}&(-1)^{j+k+1}2\sqrt\pi\int_0^\infty
        l^{1/2}e^{-r^2l}(r^2l)^j u^{m_*}\\
       &\qquad\quad\cdot B_{x,y}\!\left[
          x^{2p}y^{2p}(x^2-y^2)^k
                    e^{-uwx^2-u(1-w)y^2}\right]dl .
 \end{split}                                                        \tag{3}
$$

为核对算子，写 $C=l\partial_l$。在 $s=uw,\ t=u(1-w)$ 有
$$
 \begin{aligned}
  u\partial_s&=-C+(1-w)\partial_w,\qquad
  u\partial_t=-C-w\partial_w,\\
  u^2\partial_s\partial_t
     &=C(C+1)+(2w-1)(C+1)\partial_w-\lambda\partial_w^2 .
 \end{aligned}
$$
反复作用时通过 $u^{-2i}$，$C$ 换成 $C+2i$。按 $l$ 分部后，积分中的 $C$ 换成 $-A$，正给上述有序乘积。最后 $u(\partial_s-\partial_t)=\partial_w$。对参考型，$4st\int M^2e^{-(s+t)M^2}d\rho_X$ 在固定 $s+t$ 时为二次式，故被 $(\partial_s-\partial_t)^k$ 消去。余下负号和 $k$ 次差微分及 $j$ 次径向微分给 (3) 的符号。内段上的各次分部由磁质量稿 (3) 及扇区 Cauchy 估计得到。确实 $C$ 或任意固定阶 $\partial_w$ 不改变 $D$ 在 $l\to0$ 的 $O(l^{-1+\delta_-})$ 上盖，$l\to\infty$ 有指数因子。这里 $0<\delta_-\le\delta_+<1/4$ 是磁质量稿的两份严格滑动幂参数。

## 非零的短距读数

设 $b=\Delta\mathcal B_X/(8C_T)>0$，按短距首项稿选 $c=0$ 或 $c=c_Y$。调和矩稿 (3) 给出
$$
    \frac{P(r,w)}{r K_X(r)}\longrightarrow
          H(w)=b B_{5/2}(w)-\pi^3 c\,G_{1/2}(w) ,                  \tag{4}
$$
仅按每个固定多项式测试。$B_a$ 是 $\mathrm{Beta}(a,a)$ 概率密度，$-G_{1/2}''=B_{1/2}$，两端取零。严格正性由 $X\ne Q$ 和分离迹判据给出。

取 $a_0=2-\Delta\in(5/4,3/2)$，$\mathcal T_0$ 为把 $\mathcal T$ 中的 $A$ 换成 $a_0$。则无论 $p,k$ 多大，
$$
                       \mathcal T_0 H\not\equiv0 .                  \tag{5}
$$
事实上 $B_{5/2}$ 是 $\lambda^{3/2}$ 的正常数倍，而
$$
       (\lambda^{3/2})''=\tfrac34\lambda^{-1/2}-6\lambda^{1/2}.
$$
因此 $H''$ 在左端的首项或为 $w^{-1/2}$ 或为 $w^{1/2}$ 的非零倍。$H$ 除去一次多项式后首项 $w^d$ 的 $d$ 为 $3/2$ 或 $5/2$，后续是收敛幂级数。每个 $T_a$ 把 $w^v$ 的最低次项变为 $v(a-v)w^{v-1}$。连乘的首系数因子
$$
                  \prod_{i=0}^{p-1}(d-i)(a_0-d-i)
$$
不为零，最后求 $k$ 次导也不消失。多项式部分不能抵消半整数幂，故得 (5)。

任给充分大的整数 $D_*$，可取多项式 $\eta(w)=\lambda^{D_*}P_0(w)$ 使 $\int_0^1\eta\mathcal T_0 H\,dw\ne0$。只需 $\lambda^{D_*}\mathcal T_0 H$ 可积，再用多项式稠密。取非负非零 $\phi\in C_c^\infty((1,2))$，则有
$$
 \begin{split}
  \frac1{r K_X(r)}
     \int \phi(v)\int_0^1 \eta(w)
                   (E_j\mathcal T P)(rv,w)\,dw\,dv
     \ \longrightarrow\ &
       \left(\int \phi(v)v^{-2\delta}dv\right)
       \prod_{i=0}^{j-1}(-\delta-i)
                    \int_0^1\eta\mathcal T_0 H\,dw\ne0 .
 \end{split}                                                        \tag{6}
$$
证明时把径向微分换成 $v\partial_v$，与角微分一并分部到测试上。角测试仍是多项式，端项因 $\eta$ 的高阶零点消失。对原 $P$，这可用单条线段稿的热核上盖在半径为 $\min(w,1-w)/2$ 的复盘逐次微分，每次至多损失 $\lambda^{-1}$。由短距端的假设，$K_X(rv)/K_X(r)\to v^{-2\Delta}$，于固定紧段上一致，亦可用 $K_X$ 单调和极限连续得到。应用 (4) 后分部回去，径向只作用于 $v^{-2\delta}$，即得 (6)。并有 $r K_X(r)=r^{-2\delta+o(1)}$，由二倍尺度比的极限取对数求和即可。没有要求短距端带有收敛速率。

## 逐个质量窗的上盖

对支于 $[-3,3]$ 的偶光滑 $\psi$ 和 $L>0$，先记
$$
       \|\Lambda J[\psi(M/L)]\|
              \le C(L^{-1+\delta_-}+L^{-1+\delta_+})\|\psi\|_{C^4}.
                                                                        \tag{7}
$$
在 $\psi$ 的 Fourier 端分为固定低片和频率 $2^i$ 的光滑环片。环片的逆变换至多 $C 2^{-3i}(1+|M|/L)^{-2}\|\psi\|_{C^4}$，在 $\widehat\psi$ 及其前两次导数上各用四次分部，再在逆变换上分部两次即可。低片保留相同的空间衰减。由磁质量稿 (1) 控制二次范数，(2) 给额外因子 $C 2^i/L$，求和即得 (7)。

在 (3) 用 $L=2^i,\ i\in\mathbb Z$ 按 $\max(x,y)$ 分割。具体取光滑偶 $\chi$，在 $[-1,1]$ 为一，在 $[-2,2]$ 外为零，用
$$
        \chi(x/L)\chi(y/L)-\chi(2x/L)\chi(2y/L)
$$
拆成两份乘积，每份至少一腿在 $[L/2,2L]$，两腿都不超过 $2L$。高端截断可按偶 Schwartz 收敛去掉。低端因 $x^{2p},y^{2p}$，按 (7) 可去，两腿均在原点的部分趋零。各处取 $p\ge2$。

固定足够大的 $L$，以宽 $h=L^{1-\gamma}$ 的光滑单位分解再分两腿。每份支撑落在 $[ih-h,ih+h]$，$i\ge0$，零片取偶，这可用偶窗的整数平移归一后在正轴上读。导数按宽度缩放一致有界。配对的数目为 $O(L^{2\gamma})$。令 $U_\gamma(L)$ 为满足 (1) 之前所有窗条件的 $|B|$ 的上确界，不包括 $R$ 的约束。坏片是任一指标 $\le1$ 或两指标差的绝对值 $\le2$，其余为好片。于是 (3) 内 $B_{x,y}$ 在该 $L$ 的各份绝对值之和至多
$$
  C e^{-c_1 \lambda L^2 u}
     \left[
       L^{2m_*+2\gamma} U_\gamma(L)
       +L^{2m_*-2+2\delta_++10\gamma-\gamma\min(2p,k)}
     \right].                                                       \tag{8}
$$

说明 (8) 的三个估计。记 $z=x/L,\ z'=y/L$，共同幂提取 $L^{2m_*}$。有一腿远离零，故可统一保留指数因子。对 $0\le a\le4,\ v\ge0$ 和整数 $d\ge4$ 有
$$
    |\partial_z^a(z^d e^{-v z^2})|
               \le C_d z^{d-a} e^{-v z^2/2}\qquad(z\ge0).
$$

* 好片直接将 $(z^2-z'^2)^k$ 二项展开。每份单腿按 $h$ 缩放的 $C^4$ 范数除去指数后一致有界，故由 $U_\gamma(L)$ 控制。
* 若一腿在 $0\le z\le2L^{-\gamma}$，该腿的 $z^{2p}$ 多给 $L^{-2p\gamma}$，在 $z$ 上前四次导数总共可另付 $L^{4\gamma}$。另一腿也可付 $L^{4\gamma}$。对两腿用 (7)。
* 若两指标相差至多二，取常数 $b_0$ 使两窗上的 $|z^2-b_0|,|z'^2-b_0|\le C L^{-\gamma}$。按这两个差展开，得到 $L^{-k\gamma}$，每腿的四次导数仍只多付 $L^{4\gamma}$。再按 (7) 估计。

加上数目即为 (8)。有界 $L$ 不作细分，直接用 (7) 和二项展开，得到
$C e^{-c_1\lambda L^2 u}L^{2m_*-2+2\delta_-}$，对 $L\to0$ 仍有效。

## 与短距极限比较

选整数 $j=N=\lceil 3/\gamma\rceil,\ p=k=\lceil 5/\gamma\rceil$，故 $m_*>j+3/2$。取 $D_*>2m_*+N+5$，再按 (6) 定测试。对 $1<v<2$ 有
$$
 \begin{split}
 &\int_0^\infty l^{1/2}e^{-(rv)^2l}((rv)^2l)^j
                       u^{m_*}e^{-c_1\lambda L^2u}\,dl\\
 &\hspace{16mm}\le C L^{3-2m_*}\lambda^{-m_*-N}
                       \min\{(rL)^{2j},(rL)^{-2N}\}.
 \end{split}                                                        \tag{9}
$$
只须置 $l=L^2 t$，在 $rL\le1$ 时去掉第一个指数，在 $rL\ge1$ 时对其乘幂取 $C((rL)^2t)^{-N}$ 上盖。最后的 $\exp(-c\lambda/t)$ 给所需的零端控制。角积分由 $\eta$ 支付。

取 $r=1/R$，记 $\omega_L=\min\{(L/R)^{2j},(L/R)^{-2N}\}$。以下比较的是 (6) 未除以 $rK_X(r)$ 的积分。由 (8)–(9)，坏片总贡献有常数上盖，因为
$$
          1+2\delta_++10\gamma-\gamma\min(2p,k)<0 .
$$
有界 $L$ 的上盖为 $C L^{1+2\delta_-}\omega_L$，可求和。对 $L<R^{1-\gamma}$ 或 $L>R^{1+\gamma}$ 的大 $L$，全部片也可按未细分的 (7) 付 $C L^{1+2\delta_+}\omega_L$，两端和均有界。以上估计同时给出逐片求和和积分的绝对控制。

余下好片总量至多
$$
       C\sum_{R^{1-\gamma}\le L\le R^{1+\gamma}}
                          L^{3+2\gamma}U_\gamma(L)\omega_L .
$$
若沿任一无穷子列没有 (1)，则 $U_\gamma(L)\le L^{-3+2\delta-4\gamma}$，总量至多 $C R^{2\delta-2\gamma}$。这里可向两边延长二幂和，因 $j,N$ 已足够大。连同有界误差，这与 (6) 要求的 $R^{2\delta+o(1)}$ 冲突。故 (1) 成立。

## 范围和版本

所用 Git blob 短号为磁质量 5064b92927dc、单条线段 a5fdb40859df、短距首项 53c514141f0f、全部调和矩 ff877823bfc1。仅用短距矩时的尺度指数严格大于 $1/2$ 和首系数 $b>0$，不需要 $c_Y$ 的符号。仍未得到对 (1) 左侧的足够小上盖，也未覆盖所有可能的非固定实际切线。
