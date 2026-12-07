# 两个切面自旋之间的切向动量

取原单位切口、相距 $3R/2$ 格的原磁窗，记 $q=e_1$，$\delta_R=\chi_R/R^2$。在剪切中仅按两个局部自旋之间传递的第一切向动量 $p\in[-\pi,\pi]$ 分解，保留整个第二切向坐标、整张切面及单步物理转移。给定实偶 $\phi\in C_c^\infty(\mathbb R)$，写 $K(v)=c_*/|v|$ 为以 $a_R=\chi_R/R^3$ 归一化的正分支磁核。用 $\phi(Rp)$ 乘原有向一步的 Fourier 乘子 $i\sin p$，所得实际四点响应记为 $N_1[\phi(Rp)]$。$W_1[\cdot]$ 为同一响应的两个交叉配对。既定接触在原外磁态上的相应读数为
$$
 \mathcal C_R[\phi]= R\int e^{-H}\sin P_q\sin(3RP_q/2)\,
                      \phi(RP_q)\,d\mu_f(H,\boldsymbol P).
$$
$p$ 是内根相对位移的 Fourier 变量，$P_q$ 是外磁态动量。采用[原矩形估计](rectangle-shear-response.md)对正经典分支所用的分离 Coulomb 二点与四点输入。沿所有合法尺度，
$$
 \begin{aligned}
 N_1[\phi(Rp)]&=W_1[\phi(Rp)]+o_\phi(1)
                  =2\gamma L_c\mathcal C_R[\phi]+o_\phi(1),\qquad\quad (1)\\
 N_1[\phi(R(p-\pi))]&=o_\phi(1),\qquad
 W_1[\phi(R(p-\pi))]=o_\phi(1).\qquad\qquad\qquad\qquad\qquad (2)
 \end{aligned}
$$
第二行的窗在 Brillouin 区按 $2\pi$ 周期延拓。若 $\delta_R\to0$，两条式中的四点与配对均为 $O_\phi(\delta_R)$，只需原格反射估计。式 (1)–(2) 在无限切面直接成立，允许这些动量窗中任意法向转移能量同时贡献。

## 原整面的 Fourier 乘子

对任意整数 $j$ 定义
$$
 A_R(j)=\gamma R\sum_x\langle (\sigma_{x^-}\sigma_{(x+jq)^+}
             -\sigma_{(x+jq)^-}\sigma_{x^+})F_f F_g\rangle .
$$
这是奇序列，$A_R(1)=N_1$。用 $A_R^W(j)$ 表示相同的配对。绕真正的法向切口折叠以后，每次平移的四点都由来自异号域的腿与同号域的腿配成。对每种放置，先逐磁端、逐面元取绝对值；由折叠 FKG，异号腿与同号腿联合质量不超过两均值之积。对一个腿的任意切向平移使用 $\ell^{3/2}$ 与 $\ell^3$ 的 Hölder 界，得到
$$
 \sup_{j\in\mathbb Z}\big(|A_R(j)|+|A_R^W(j)|\big)\le C R\delta_R.    \tag{3}
$$
这是[原两域磁腿乘积的全平面估计 (3)](cut-domain-fluctuation.md)，独立于 $j$，包括远大于 $R$ 的位移。

设 $a_R(j)=(2\pi)^{-1}\int_{-\pi}^\pi \phi(Rp)e^{-ijp}dp$，其中大 $R$ 时窗支撑不会折回。定义中的过滤就是
$$
 N_1[\phi(Rp)]
    =\frac12\sum_{j\in\mathbb Z}[a_R(j-1)-a_R(j+1)]A_R(j).            \tag{4}
$$
无过滤时 $a_R(j)={\bf1}_{j=0}$，故系数与原剪切一致。亦可在有限切向周期上对上下层的自旋作离散 Fourier 变换再相乘；全切面求和配对两个插入的相反切向动量，(4) 在无限格给出其绝对收敛定义。谱窗绕 $\pi$ 时 $a_R(j)$ 替换为 $(-1)^j a_R(j)$，所以 (4) 的差系数另乘 $(-1)^{j+1}$。此处仍用原物理 $\sin p$，没有改动原电流。

令 $a(t)=(2\pi)^{-1}\int\phi(k)e^{-ikt}dk$，则 $a_R(j)=R^{-1}a(j/R)$。式 (4) 的系数为 $-R^{-2}a'(j/R)+O_{m,\phi}(R^{-4}(1+|j|/R)^{-m})$；$a'$ 是奇 Schwartz 函数。用 (3)，$|j|<\eta R$ 的费用为 $C_\phi\delta_R(\eta^2+R^{-2})$，$|j|>MR$ 的费用为 $C_{m,\phi}\delta_R M^{-m}$，$M>1$。这两端同样控制带 $(-1)^j$ 的读数。由全系数的 $\ell^1$ 范数可立即得到弱分支的两个 $O_\phi(\delta_R)$ 界。

## 固定宏观位移环内的混合矩

对任意 $0<\eta<M<\infty$，正经典分支上有
$$
 \sup_{\eta R\le |j|\le MR}
           R^{-1}|A_R(j)-A_R^W(j)|\longrightarrow0 .                  \tag{5}
$$
为核对此处不受上限 $|j|<d_0R$ 限制，先取 $|x|\le LR$、$L>3M+10$。交换乘子次序后，两种取向的区别是法向相差一层，而两个内自旋在 $q$ 方向至少相隔 $\eta R$；所有内外根的法向缓冲不随 $j$ 变小。用[矩形的连通核一阶差 (3)–(4)](rectangle-shear-response.md)，在 $q,q+n$ 的深间隙分别估计，两个内点所需的法向一步差均为 $o_{\eta,M,L}(u_R^2/R)$，其中 $u_R^2=\chi_R/R^3$。所有外窗保留固定，其紧集参数仅随 $\eta,M,L$ 变动。二维面积乘上 $\gamma$ 得 (5) 近盘所需的 $o(\delta_R)$。对 $|x|>LR$，两内根与两窗的切向距离都至少为 $c|x|$，绕法向镜折叠，异号腿与普通腿分别由 $C R u_R/|x|^2,\ C R u_R/|x|$ 控制。相乘后求和至多 $C\delta_R/L$。取完格距再令 $L\to\infty$ 得 (5)。

对同一环，$A_R^W(j)/R$ 在正经典分支收敛至 $j/R$ 的一个连续函数，误差对该环一致。具体地，在全平面沿 $q$ 换元后可将两条同层腿的反自伴差消去，余下是两个乘积，每个乘积包含一条法向一步差、另一条腿在 $\pm jq$ 的中心差（不除 $j$），如[单位配对 (2)](fixed-shift-spectrum.md)。前者的 $R$ 倍及普通腿与原光滑窗卷积，在紧集上一致收敛到 Coulomb 腿的相应导数和普通腿；$j/R$ 在固定紧集，保证移位后仍有这份一致性。此式外尾仍由上段边界控制。由 (3)–(5)，式 (4) 内可将 $A_R$ 换为 $A_R^W$，产生 $o_\phi(1)$。在 $\pi$ 窗中，上述连续极限与 $a'$ 的乘积按相邻两格配对，其交错 Riemann 和趋零，证 (2)。

为识别 (1) 的物理系数，也可在 (4) 用 $a_R$ 卷积同层配对的切向中心差，重排得到[原两条磁腿的平面卷积 (2)–(3)](fixed-shift-spectrum.md)的同一证明；唯一新因子是切向乘子 $\phi(k_q)$。在连续 Fourier 表示中，法向一步腿给 Poisson 核 $e^{-h|k|}$，普通腿给 $e^{-l|k|}/(2|k|)$；切向卷积与二核均对易。每种跨端放置仍等于同一个带 $\phi(k_q)$ 的磁接触核，系数之和为 $2\gamma L_c$。检验极限交换可直接将 $a_R$ 的 $|j|>MR$ 部分按上述 Schwartz 尾估计剔除，其余在紧集用上一段的卷积收敛。原外磁态的联合谱的弱极限，或直接将相同中心差和卷积作用于外磁窗，也给 $\mathcal C_R[\phi]$ 的同一 Fourier 权。[外磁态的接触谱 (10)](sharp-even-cut.md)

## 同时扣去两段后的原匹配条件

固定 $0\le\phi\le1$，在 $[-1,1]$ 等于一，支撑于 $[-2,2]$。令 $B$ 从大常数起步，把以上测试换为 $\phi(\cdot/B)$。外磁态的能量与切向动量界给 $|\mathcal C_R-\mathcal C_R[\phi(\cdot/B)]|\le C\exp(-cB)$（调整 $c$ 吸收多项式）。在正经典分支取 $B_R\to\infty$ 充分慢。记 $l_R(p)=\phi(Rp/B_R)$、$h_R(p)=l_R(p-\pi)$。则
$$
 N_1[l_R]=W_1+o(1),\qquad N_1[h_R]=o(1),\qquad
 W_1[1-l_R-h_R]=o(1).                                                  \tag{6}
$$
在弱分支可直接指定宽度。由 (3)，当 $1\le B\le R/4$ 时两窗的相应读数至多 $C_\phi B\delta_R$：系数为宽 $R/B$ 的光滑核的一格中心差，其 $\ell^1$ 范数至多 $C_\phi B/R$。故 (6) 在任意 $B_R\to\infty$、$B_R\delta_R\to0$ 且 $B_R\le R/4$ 时成立，例如 $B_R=\min(\delta_R^{-1/2},R^{1/2})$。对两分支，把 (6) 代回同一原平面，完整 Ward 匹配要求
$$
 rN_1[1-l_R-h_R]=(1-2r\gamma L_c)\mathcal C_R+o(1).                 \tag{7}
$$
该剩余乘子只用一个切向动量就避开了 $0$ 与 $\pi$ 附近的全部转移，原外源和单法向格步仍齐全。式 (7) 的有限系数以及全空间体项的 $o(1)$ 仍待证明。

## 全 Brillouin 区中相对位移谱的强收敛

式 (1)–(2) 实际可以用锐截止，并容许在每个保留带内另取任意随 $R$ 变化的 Borel 子集。要对这些子集估计总变差，先保留 (3) 中随位移衰减的部分。记 $J=|j|/R$，则
$$
 |A_R(j)|+|A_R^W(j)|\le CR\delta_R
                         \frac{\log(2+J)}{1+J}.                         \tag{8}
$$
由[整面磁腿的点态包络](cut-domain-fluctuation.md)，在 $X=x/R$ 坐标异号腿至多 $C(u_R/R)(1+|X|)^{-2}$，同号腿至多 $C u_R(1+|X+jq/R|)^{-1}$；各自磁窗中心的固定宏观平移都能吸收到常数。切面求和中 $R^{-2}$ 倍的这两个空间包络卷积，在 $J\ge4$ 时至多 $C\log(2+J)/J$。具体地，$|X|<J/2$ 花 $C\log(2+J)/J$；在 $|X+jq/R|<J/2$ 花 $C/J$；两盘外且 $|X|<2J$ 的面积乘 $O(J^{-3})$，同样花 $C/J$；更远的二维壳用 $|X|^{-3}$ 求和。格计数和这些积分有相同的一致上盖。负位移及两腿交换同理。正是这一尾界的平方在相对位移的一维变量上可积。

对固定 $R$，(8) 给 $A_R\in\ell^2(\mathbb Z)$。因此其 Fourier 变换 $\widehat A_R(p)=\sum_j A_R(j)e^{-ijp}$ 在 $L^2(dp)$ 中定义，整张切面在动量上的真实有向一步响应有密度 $i\sin(p)\widehat A_R(p)$（采用 $dp/(2\pi)$）。这可先对三角多项式乘子用 Fourier 反演验证，再由 $L^2$ 稠密性延拓；固定 $R$ 的锐区间无端点质量。在 $k=Rp$ 上令
$$
 F_R(k)=R^{-2}\widehat A_R(k/R)\,{\bf1}_{|k|\le\pi R},
 \qquad F_R^W(k)=R^{-2}\widehat A_R^W(k/R)\,{\bf1}_{|k|\le\pi R}.
$$
实际 Ward 密度为 $iR\sin(k/R)F_R(k)$，相对于 $dk/(2\pi)$。于是沿所有尺度有
$$
 \|F_R-F_R^W\|_{L^2(dk/(2\pi))}^2
     =R^{-3}\sum_{j\in\mathbb Z}|A_R(j)-A_R^W(j)|^2=o(1).
                                                                         \tag{9}
$$
在弱分支，两个范数各自至多 $C\delta_R$，直接用 (8)。在正经典分支，先取 $\eta\le |j|/R\le M$ 用 (5)，中央小区用 (3)，远尾用 (8) 的可积平方。再送 $\eta\downarrow0,M\uparrow\infty$，得 (9)。

正分支还存在 $F_\infty\in L^2(\mathbb R)$，使 $F_R^W$ 与 $F_R$ 都在整个实轴上强收敛到 $F_\infty$。以 $a_\infty(s)$ 记上节 $A_R^W(j)/R$ 的连续宏观极限，$s\ne0$。把格值放在宽度 $1/R$、中心在 $j/R$ 的区间上作分段常值延拓。上段的紧环、中央、远尾三步同样给该延拓在 $L^2(ds)$ 中强收敛到 $a_\infty$。其 Fourier 变换在基本区为 $\operatorname{sinc}(k/(2R)) F_R^W(k)$。这里 $\operatorname{sinc}(t)=\sin(t)/t$，在基本区介于 $2/\pi$ 与一之间，且在固定紧集上一致趋一。由 Plancherel 和一致的逆乘子界，先取紧集再去尾即得 $F_\infty=\widehat a_\infty$ 及所述强收敛。式 (1) 所计算的 $ik F_\infty$ 就是 $2\gamma L_c$ 倍的原宏观接触的 $q$ 动量密度；两边均偶，故 (1) 中的偶测试已经确定此密度。

固定 $B<\infty$，在 $|k|\le B$，$iR\sin(k/R)F_R(k)$ 在 $L^1$ 中趋向 $ikF_\infty(k)$（弱分支取零）。在基本区两端 $\pi R-B\le |k|\le\pi R$，$R|\sin(k/R)|\le B$，且 (9) 与配对强收敛都适用。故后两段**实际完整响应及交叉配对的总变差**均为 $o_B(1)$。由此 (1) 对 $\phi={\bf1}_{[-B,B]}$ 仍成立：正分支的外磁态极限在 $k_q=\pm B$ 无原子，见[原外态 Fourier 密度](sharp-even-cut.md)；弱分支 $L_c=0$。同一论证控制两条低、高区带内任取的子集上的连通响应。更一般，对任何可变的 $E_R\subset[-\pi R,\pi R]$，
$$
 \int_{E_R}\! |R\sin(k/R)(F_R-F_R^W)(k)|\,\frac{dk}{2\pi}
 \le\|F_R-F_R^W\|_2
      \left(\int_{E_R}\! R^2\sin^2(k/R)\,\frac{dk}{2\pi}\right)^{1/2}.
                                                                         \tag{10}
$$
因此凡右侧第二因子有界的频段，即使由许多不相连的小区间组成，其连通贡献的总变差都趋零。原 Ward 匹配若在非零接触记录上成立，承担严格正缺额的频段必有发散的这个加权长度。

特别可在 (6)–(7) 将 $l_R,h_R$ 直接换成 $|k|\le B_R$ 与 $\pi R-|k|\le B_R$ 的两个指示函数，正分支仍取 $B_R\to\infty$ 足够慢。在弱分支，两个锐带上的**总变差**均至多 $C\delta_R B_R^{3/2}$，故可取任意 $B_R\to\infty$ 满足 $\delta_R B_R^{3/2}\to0$。例如上述 $B_R=\min(\delta_R^{-1/2},R^{1/2})$ 同时适用。这样留下的是两个锐带的真正补集；其中 $R\sin(k/R)$ 对强 $L^2$ 收敛的放大仍未被控制。

在正经典分支，强收敛还直接定出整张实际切面的反号频段。设 $m_0=3/2$，取 $I=[a,b]$ 为任一非退化闭区间，包含于 $(h\pi/m_0,(h+1)\pi/m_0)$，$h\ge0$ 为整数。写 $\boldsymbol k=(k,k_2)$，则对原物理单步通量有
$$
 \lim_R N_1[\mathbf1_{R|p|\in I}]
 =2\gamma L_c\!\int_{|k|\in I}
     k\sin(m_0k)\,\frac{2\pi c_*}{|\boldsymbol k|}
      \left|\int_0^\infty e^{-v|\boldsymbol k|}
                      \widehat f(\boldsymbol k,v)\,dv\right|^2
                 \frac{dk\,dk_2}{(2\pi)^2}.                            \tag{11}
$$
此积分严格有符号 $(-1)^h$。原测试沿 $q$ 为非零紧支函数的乘积因子，它的 Fourier 变换为整函数，在任何开区间中均存在非零点；另一因子在 $k_2=0$ 的深度 Laplace 变换严格正，由连续性一个二维开块有正质量。故 $2\pi/3<R|p|<4\pi/3$ 内任选一个固定非退化小区间，完整原四点剪切给严格负的阶一读数；相邻的两个波瓣各给严格正的阶一读数。各自与其原交叉配对之差均为绝对 $o(1)$。所有这些符号使用同一对原磁窗，并且没有截去任一中间偶态能量。
