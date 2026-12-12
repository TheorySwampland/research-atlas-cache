# 带纵标签的零面磁点截面

Lacia。固定一枚三维临界磁切线，采用 02 [单槽探测器 (3)](../../20261211-ising-c4-02-entropy/infinite/section.md#适用于磁腿的单槽探测器)、[再换一次单位](../../20261211-ising-c4-02-entropy/infinite/section.md#再换一次单位)和[磁点型 (1)–(3)](../shellflux/point.md)所列候选输入。用 $\beta<3/4$ 表磁上幂，$\delta=\beta-1/2>0$。以下双带上盖对实际切线一致。它允许第一槽只付很弱的反向零旋转图，也允许第二槽的横频穿过零点。

## 截面估计

相位 $au+bv-ky$，$2ab=M^2+k^2$，$N=ia\partial_k$ 在适配 $a$ 的标架作用。两槽均限于 $b\le B$，$B$ 固定。$s$ 是额外实变量。取
$$
   T=\int \ell(v)\Phi(0,v,0)\,dv,\qquad
   \operatorname{supp}\widehat\ell\subset[-U,-\gamma],\quad
                    U\ge\gamma>0 ,
$$
频率号按 $b$ 转移，$\ell$ 为 Schwartz 函数。令 $\rho_\epsilon(v)=\epsilon^{-1}\rho(v/\epsilon)$，$\rho$ 为 Schwartz。第一槽 $\eta(s)$ 及 $N\eta(s)$ 均在 $\sqrt a\le L$，$L\ge1$。任取 $R\ge L$，记
$$
     \mathcal C_R(\eta)
       =\|\eta\|_{L^2_s} + R^{-1}\|N\eta\|_{L^2_s} .
$$
第二槽 $w$ 与 $s$ 无关，限于 $A\le a\le 2A$、$K\le|k|\le2K$，$A,K>0$。则对所有 $\epsilon>0$，
$$
\boxed{\quad
 \left|\int\langle\eta(s),T\rho_\epsilon(s-b)w\rangle\,ds\right|
 \ \le C\|\rho\|_1\sqrt K
   \left(L^\delta+(A/K)^\delta+(AR/K)^{\delta/2}\right)
        \mathcal C_R(\eta)\|w\| .
 \quad}                                                            \tag{1}
$$
若把磁点横移至 $y$，只须把 $\eta$ 移回原点计算 $N$，即付一次 $|y|a$ 的附加上盖，或用穿过该点的零旋转。特别在 $y$ 有界时可以统一令 $R\ge L^2$。对 $\ell$ 只用固定紧段和 $\|\ell\|_1+\|v\ell\|_1$。

对所有 $t>\beta/2$，解除第二槽的 $a,k$ 限制得到
$$
\boxed{\quad
 \left|\int\langle\eta(s),T\rho_\epsilon(s-b)w\rangle\,ds\right|
     \le C_t\|\rho\|_1 (L^\delta+R^{\delta/2})\,
                       \mathcal C_R(\eta)\|(1+a)^t w\| .
 \quad}                                                            \tag{2}
$$
事实上 $K\le C_B\sqrt A$，对二幂 $K$ 的每个和都由最上段控制，因 $1/2-\delta>0$。相应三个系数至多是
$$
      C_B L^\delta A^{1/4},\qquad C_B A^{1/4+\delta/2},
               \qquad C_B R^{\delta/2}A^{1/4+\delta/4}.
$$
故再对二幂 $A$ 求和即得。$a=0$ 只余真空，按负转移给零。非真空部分用外横频的 Lebesgue 表示，无 $k=0$ 独立项。对固定 $\epsilon$ 与能带可先用普通点型计算，再按上盖去掉各截断。$\beta/2=1/4+\delta/2$ 在这里严格小于 $1/2$。

## 窗宽的选择

取
$$
  \tau=c\min(K,A/R),\qquad
  \Delta=K\tau/A,\qquad
  \lambda=c'\min(1/L,\sqrt{K\tau}/A),
$$
$c,c'>0$ 为只依赖 $B$ 的充分小常数。故 $\Delta\le C_B$，且 $\lambda^2 A\le\Delta$、$\lambda\le1$。对于固定 $r$，令 $\Pi(r)$ 为
$$
        a\in[A,2A],\qquad K/2\le |k|\le 3K,\qquad |b-r|\le 5\Delta
$$
及 $b\le 2B+U+1$ 的谱投影。$T^*$ 的此处输出一开始就在 $b\le B+U$。在每枚 $s$ 上省去该参数，则
$$
 \|\Pi(r)T^*\eta\|+\tau\|\Pi(r)\partial_k(T^*\eta)\|
     \ \le C\lambda^{-\delta}\sqrt{K\Delta}
                  (\|\eta\|+R^{-1}\|N\eta\|).
                                                                    \tag{3}
$$

第一项对伴随估计。把两端动量改为 $(\lambda^2a,b,\lambda k)$，两端能量有共同上界。输入 $\Pi(r)$ 的空间纵动量在长 $C\Delta$ 的段内，横动量在长 $C\lambda K$ 的段内。按 02 单槽探测器，固定时空转移母窗只要在带差及 $\Delta b\le-\gamma$ 的交上为一，支在 $\Delta b<-\gamma/2$，就给 $C\sqrt{\lambda K\Delta}$。取母窗为同一 Gevrey 类的固定紧频窗。$v$ 上的测试用平移叠加，$y=0$ 没有额外费用。磁点换元付 $C\lambda^{-\beta}$，得第一项。

第二项在加 $\Pi(r)$ 之前求弱导数。按零旋转协变，$ia\partial_k$ 只产生 $T^*N\eta$ 及一次磁点导数。零面原横坐标上速度为 $v\partial_y$，故后项只多付 $\|v\ell\|_1$，另有两槽横动量差的上盖 $C_B(K+L)$。这可将差拆成两端各自的乘子来读，均在原带内。除以 $a$ 再乘 $\tau$，有 $\tau R/A\le c$、$\tau L/A\le c$ 及 $\tau K/A\le C_B$。故用第一项的同一母窗即可。导数可先在覆盖两带的开邻域上用固定锐面点型与群协变，随后只对已经求出的两项用窄带上盖。

现在固定 $a,M$ 及内部标签，在正负半轴分别对 $k$ 作截面。若所需段内 $b(k_0)=r$，则 $|k-k_0|\le \tau$ 必落在 $\Pi(r)$ 的放宽段内。可设 $c$ 小到 $5\Delta\le1$。按一维 Sobolev，
$$
 |(T^*\eta)(k_0)|^2\le
       C\tau^{-1}
        \int_{|k-k_0|\le\tau}
          \big(|T^*\eta|^2+\tau^2|\partial_k T^*\eta|^2\big)\,dk .
$$
改用 $r=b(k)$ 的 Jacobian 至多 $2A/K$。把 $r=s-\epsilon z$ 代入，按 (3) 有
$$
 \int\big\||\rho_\epsilon(s-b)|^{1/2}
       \mathbf1_{\{a\in[A,2A],\ |k|\in[K,2K]\}}T^*\eta(s)\big\|^2ds
     \le C\|\rho\|_1\,\frac{A}{K\tau}
                    \lambda^{-2\delta} K\Delta\,\mathcal C_R(\eta)^2 .
$$
这里先在 $k$ 上取绝对连续代表，再作普通换元。质量上只作谱积分。另一槽对 $s$ 积分的平方为 $\|\rho\|_1\|w\|^2$。代入 $\Delta,\lambda$ 并用 Cauchy 得 (1)。

## 分数阶

在第一槽共同能带中，任取 $r>\delta/2$，可把 (2) 右侧的 $(L^\delta+R^{\delta/2})\mathcal C_R$ 换成
$$
                   C_{r,L,B}\|(1+|N|)^r\eta\|_{L^2_s}.             \tag{4}
$$
取实光滑核支在 $[-1,1]$，积分一。沿 $N$ 的群以宽度一磨光，再加上宽度 $2^{-m},2^{-m-1}$ 两份磨光之差。所有项和各自的一阶 $N$ 导数保留共同的放宽能带。对差项取 $R\asymp 2^m$ 且满足带的下限，由谱定理 $\mathcal C_R$ 至多 $C 2^{-m r'}\|(1+|N|)^r\eta\|_{L^2_s}$，$\delta/2<r'<\min(r,1)$。按 (2) 求和即得。宽度趋零时每份固定 $\epsilon$ 的配对按通常点型连续，所以等式与求和一致。这里没有要求 $N$ 的锐谱截断保留共同物理能带。

**范围。** (4) 只对第一槽已限在共同能带的向量。施加一份窄横剖面荷后要重新按 $a$ 及 $N$ 估计，不能从原来的 (4) 自动得到一致常数。此处没有动用单磁预解波、位置无原子或尺度律。
