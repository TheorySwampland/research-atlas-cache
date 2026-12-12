# 一枚严格降频磁窗的软输出

采用[低动量窄窗 (1)–(2)](aperture.md)、[负光向转移 (1)、(5)–(8)](../marginal/negative.md)、07 的[局域实向量低能估计 (1)](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)和[增广网](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)及这些页面所引候选输入。仍用 $2du\,dv-dy^2$，$E=1+a+b$，普通时间能量 $D=(a+b)/\sqrt2$，$N$ 为保持 $a$ 的零旋转生成元。以下不对切线平均。

## 命题

取有界、紧局域的算子 $C$，关于 Poincaré 作用光滑，真空为 $\Omega$。用 $L\ge1$ 表包含其支撑的原点菱形半径。记 $\mathcal N_m(C)$ 为 $C$ 和至多 $m$ 阶 Poincaré 共轭导数的算子范数之和，取固定生成元表。取 $w\in C_c^\infty(\mathbb R)$，作用在纵向动量 $b$ 上。$T_\ell$ 为[严格负转移](../marginal/negative.md)零面磁窗，其纵频紧支在 $[-c_1,-c_0]$，$0<c_0<c_1$，横向光滑紧支。置
$$
           \xi=w(b)C\Omega,\qquad \psi=T_\ell \xi .
$$
则存在 $\rho>0$ 及固定整数 $m$，使
$$
 \boxed{\quad
      \|\mathbf1_{\{0<b\le t\}}\psi\|
            \le C_0 (1+L)^m\mathcal N_m(C)\,t^\rho ,
                   \qquad 0<t\le1 .
 \quad}                                                             \tag{1}
$$
$C_0$ 只需固定的测试支撑及有限个半范数。允许 $C$ 为复算子。本页不需要 $C$ 中心化。若 $C$ 为翻号偶，$\psi$ 没有真空分量。$T_\ell$ 本身不要求可闭。

另有未插入磁窗的版本
$$
 \boxed{\quad
      \|\mathbf1_{\{0<b\le t\}} C\Omega\|
            \le C_1 (1+L)^m\mathcal N_m(C)\,t^\rho .
 \quad}                                                             \tag{2}
$$

## 分离小能量

先证某个 $\rho_0>0$ 满足
$$
       \|\mathbf1_{\{0<D\le t\}}\psi\|
                 \le C (1+L)^m\mathcal N_m(C)\,t^{\rho_0}.           \tag{3}
$$
固定 $0<s<(1-\beta)/2$。取一份实光滑紧支的概率窗 $\gamma$，支撑在 $[-1,1]$。将 $T_\ell$ 在法向 $u$ 按 $\gamma_\lambda(u)=\lambda^{-1}\gamma(u/\lambda)$ 涂抹，记作 $T_{\ell,\lambda}$。$0<\lambda\le1$ 时
$$
                  \|(T_{\ell,\lambda}-T_\ell)\xi\|
                                  \le C_s\lambda^s\mathcal N_m(C).   \tag{4}
$$
确实在带限 $b$ 的输入上，将平移后的算子写为 $e^{iua}T_\ell e^{-iua}$，用 $|e^{ix}-1|\le C_s|x|^s$。移动输出时用负转移稿 (1) 的 $E^s$ 界，移动输入时用到普通能量 $1/2+s$ 阶即可。涂抹后的通常算子与这个平均一致，先在能带矩阵元上读，再用有界图作用即可。

把 $w(b)C\Omega$ 写成 $\int\check w(v)\operatorname{Ad}(e^{ivb})(C)\Omega\,dv$，按平移公式选取 Fourier 符号与常数。对这里的纵坐标和 $T_{\ell,\lambda}$ 中的纵坐标，均用光滑窗截在 $|v|\le 2/\lambda$，$|v|\le1/\lambda$ 时不变。所得向量写为 $B_\lambda C_\lambda\Omega$。有
$$
 \begin{aligned}
     \|T_{\ell,\lambda}\xi-B_\lambda C_\lambda\Omega\|
                       &\le C\lambda^2\mathcal N_m(C),\\
     \|B_\lambda C_\lambda\Omega\|
            +\|C_\lambda^* B_\lambda^*\Omega\|
                       &\le C\lambda^{-m}\mathcal N_m(C).
 \end{aligned}                                                       \tag{5}
$$
这里及下文 $m$ 可按需要增加。第一行取固定阶的 Schwartz 窗能量界。$u$ 窗的有限阶半范数只付固定逆幂；两个纵坐标之一的尾可在该阶取任意额外快降。$C_\lambda\Omega$ 的任意固定阶能量界只需相应的 $\mathcal N_m(C)$，纵移不增加此界。第二行同理。$B_\lambda$ 是普通紧支时空磁窗。即使没有关于两个区域次序的假设，这个乘积也只需两份真空范数。

支撑同在半径 $C(L+\lambda^{-1})$ 的菱形中。$B_\lambda C_\lambda\Omega$ 可按局域有界算子的实虚两份作用于真空来逼近，反序伴随的真空波也同时逼近。具体将复磁窗分成实虚两份，各自用自伴谱截断，$C_\lambda\Omega$ 是能量光滑向量。两份算子在此向量上和在真空上的作用都收敛。故 07 稿的局域实向量低能界对这一乘积给
$$
    \|\mathbf1_{\{0<D\le t\}}B_\lambda C_\lambda\Omega\|
        \le C\big(t(L+\lambda^{-1})\big)^{p}
                       \lambda^{-m}\mathcal N_m(C)
$$
其中 $0<p<\alpha$ 固定，例如 $p=1/2$。使用时先将两个自伴组合分别减去真空均值，对大于等于一的尺度比用普通范数即可。由 (4)、(5)，令 $\lambda=t^\epsilon$，取 $\epsilon>0$ 充分小使 $p-(p+m)\epsilon>0$，就得到 (3)。

## 从能量到光向动量

在 $0<b\le t$ 限制下，$a<t^{1/3}$ 落在 (3) 的范围内，$a>t^{-1/3}$ 由负转移稿 (1) 的 $E^s$ 界支付 $O(t^{s/3})$。中间按 $a\asymp A$ 分段，必有 $|k|\le C\sqrt{At}$。沿用[窄窗 (1)–(2)](aperture.md)，每段有
$$
      \|\mathbf1_{b\le t}P_A\psi\|
         \le C \mathcal N_m(C)\,t^{1/4}
                    (A^{1/4}+A^{-1/4}) .
$$
这里 $w(b) C\Omega$ 的 $N$ 导数所需图范数有限，因 $[N,b]$ 只是横向平移的常数倍，$w$ 光滑。几何级数求和给 $O(t^{1/6})$。这证明 (1)。

(2) 的小能量段直接用 07 的局域估计。大能量段用时间平移导数。中间段用[窄窗 (2)](aperture.md)的同一 $k$ 轴 Sobolev 不等式，因 $N C\Omega$ 有界即可。故可为两式取同一个 $\rho$。

**注意**　输出若只要求 $b$ 小而不排除真空，一般要另加真空投影。上面未靠总谱集中于 $b>0$ 之外的定性弱收敛来支付二幂档的数目。
## 长度二的严格降频乘积

有一条便于再降一次的版本。保持 $\xi=w(b)C\Omega$，令 $\ell_1=\ell$，$\ell_2$ 的纵向 Fourier 变换为一份支在固定负紧段的光滑窗于 $p/T$ 的值，另乘横向固定测试。可再乘一份 $p$ 上的共同光滑窗。令 $0<T\le T_0$，$d(b/T)$ 为中间动量的正紧段光滑窗。对
$$
               \psi_T=T_{\ell_2}d(b/T)T_{\ell_1}\xi
$$
有某个固定 $m$ 和 $\rho>0$，使
$$
 \boxed{\qquad
     \|\mathbf1_{\{0<b\le t\}}\psi_T\|
          \le C_0 T^{-m}(1+L)^m\mathcal N_m(C)\,t^\rho .
 \qquad}                                                             \tag{6}
$$
这里总共只有两个严格降频窗，$T^{-m}$ 允许损失任意固定阶，后续不在小 $T$ 段直接求和。

为证此式，取
$$
           \delta_+/2<r<s<(1-\beta)/2 .
$$
第一枚窗的输出在 $E^s$ 图内。第二枚窗作用在 $b\asymp T$ 带上，从 $E^r$ 图到普通向量有界。事实上按 $b'=b/T,\ a'=Ta$ 纵向推进，$p/T$ 窗变成固定窗，在新单位用负转移稿 (5) 即可。这里还可令两枚窗均作宽 $\lambda$ 的 $u$ 平移磨光，所得乘积的真空波与原波之差为
$$
         O\big(T^{-m}\lambda^\epsilon \mathcal N_m(C)\big)
$$
于普通范数，某个固定 $\epsilon>0$。对第一窗用 (4) 的证明，在 $E^r$ 图中用 $s-r$ 次幂，移动输入只需增加固定能量幂。对第二窗的输入平移仍用 $s-r$ 次幂，输出平移则先用负转移稿 (5) 得小的正阶图上盖，取该阶 $<s-\delta_+/2$。在原单位和新单位之间换算至多付 $T^{-m}$。两窗的 $b$ 支撑不因这一步改变。

接着像 (5) 一样，截断所有 $v$ 积分，包括 $d(b/T)$ 及 $w(b)$ 的逆变换。各窗固定阶半范数对 $T$ 有多项式费用，故普通范数误差至多 $C T^{-m}\lambda^2 \mathcal N_m(C)$。中间平移 $d(b/T)$ 可同时作用于右侧全部因子。每个截断后的乘积都局域在半径 $C(L+\lambda^{-1})$ 内，作用在真空上、反序伴随作用在真空上，以及一次零旋转和时间微分后的真空范数均至多
$$
                C T^{-m}\lambda^{-m}(1+L)^m\mathcal N_m(C).
$$
平移到大位置后的 Lorentz 导数至多再付位移的一次幂，已包含在 $m$ 内。支撑中的两个磁窗无须类空。一份固定平移的乘积取闭场及有界元的自然乘积，能量光滑域在其定义域及反序伴随域内。故乘积可闭，闭包从属于给定菱形代数，因为交换代数中的酉保持自然域并交织该乘积。极分解截断同时逼近其真空波和伴随真空波，足以应用局域实向量低能上盖。对这些实虚组合与微分波在平移积分中取绝对值即可，不需要截断有界算子本身的导数一致有界。

对这份局域逼近应用 (2) 的证明，普通能量很低时用局域低能上盖，中间用一次 $N$ 微分，高端用一次时间微分。于是其低 $b$ 投影有 $C t^{\rho'}$ 乘上述多项式的上盖。取 $\lambda=t^\nu$，$\nu>0$ 足够小，将两步误差加回即得 (6)。这一步中 $\lambda$ 与 $T$ 不必保持固定相对次序。
