# 升高横频后的法向能量尾

采用伸缩不变概率的增广网及 [02 固定横窗的四分之一阶](../../../20261211-ising-c4-02-entropy/audit/quarter.md)、[法向磨光与 Tomita 恢复](../../../20261211-ising-c4-02-entropy/audit/disjoint.md)及其上游候选输入。目标是把固定横窗的证明用于 $e^{ivy} f(y)$，只付两次横导数的频率代价。以下实坐标写 $(u,z,y)$，其中 $z$ 是 02 稿中的纵坐标 $v$。本文 $v\ge2$ 是横频。记
$$
    H=2ab=k^2+M^2,\qquad
    P=\sqrt H,\qquad
    G_h=\int h(Y+x)\mu(dx),\qquad H_h=bG_h .
$$
$Y=i\partial_k$，使用 $b$ 的任一正紧带。$G_h$ 作用于整个带空间，包含外部横位置。固定 $f\in C_c^\infty(\mathbb R)$ 实，$h(y)=f(y)\cos(vy)$ 或 $f(y)\sin(vy)$。

## 结果

有稠密的平移光滑向量族 $\mathcal E$，对任意 $\epsilon>0$ 和 $x\in\mathcal E$，
$$
     \boxed{\qquad
       \|\mathbf1_{P>L} P G_h x\|
                    \le C_{x,f,\epsilon} v^2 L^{-1/2+\epsilon}
                              \qquad (L\ge v^2).
     \qquad}                                                       \tag{1}
$$
这里 $x$ 是向量，积分内 $x$ 作位置变量。此界的用途见[条件密度稿](density.md)。它控制 $P\gg v^2$ 的能量，尚未控制 $v\ll P\lesssim v^2$。

## 带横频的紧窗推导

先不投 $b$ 带。取 02 稿的紧局域、有界、Hermitian、Poincaré 光滑测试 $A_*$，紧含右楔，其真空波作任意固定宽度的模推进 Gaussian 卷积，记为 $x$。沿用该稿的扩楔和临时截断测试 $x_{0,\delta}=A_{0,\delta}\Omega$，截断参数为 $\gamma\log(1/\delta)$，$0<\gamma<1/20$。用同一 Gevrey 法向窗 $\lambda_\delta$，$\int\lambda_\delta=1$，记
$$
   K_{h,\delta}=-\int \lambda_\delta'(u)e^{iua}H_h e^{-iua}\,du,
       \qquad s=\delta^{2\gamma},\quad l=c_0 s .
$$
$c_0$ 取充分小的固定正数。下面在 $\delta$ 充分小、$2\le v\le C_0\delta^{-1/2}$ 估计，$C_0$ 任意固定。此处可以取 02 四分之一阶稿的 $R=1$ 情形，即任意固定支撑内的横窗。所有导数支撑仍在同一紧集。$x_{0,\delta}$ 的定位满足 $u_A<-c\delta^\gamma$、$z_A>c\delta^\gamma$。因此在 $-2s\le u\le\delta$，$0\le z\le2l$ 的过渡片对该测试仍严格类空，与横频无关。

按[该稿 (5)–(6)](../../../20261211-ising-c4-02-entropy/audit/quarter.md#固定横壳的法向细化)的真空代表，取 $\rho_l(z)=\rho(z/l)$ 为从一到二过渡的光滑阶跃，先读
$$
   j_\delta=-\int\lambda_\delta(u)\rho_l(z)h'(y)
                                           T_{yv}(u,z,y)\Omega\,du\,dz\,dy .
$$
应力下标 $v$ 指纵向。$K_{h,\delta}x_{0,\delta}$ 等于 $(D'_\delta-A_\delta)j_\delta$ 加任意幂小的余项。$D'_\delta,A_\delta$ 范数一致有界。这里余项对上述 $v$ 一致，因为 [Tomita 恢复 (8)–(12)](../../../20261211-ising-c4-02-entropy/audit/disjoint.md#tomita-图的恢复) 中的任意高阶推进微分从不作用于横窗，横窗只用固定有限个 Schwartz 半范数，至多增加 $\delta$ 的固定逆幂。$H_h$ 的算子上盖只用 $\|f\|_\infty b$。令 $\lambda_s^-$ 为支在 $(-2s,-s)$ 的固定形状概率窗，$\theta'=\lambda_\delta-\lambda_s^-$，取紧原函数。守恒后出现
$$
        j_s^- - \int \theta\rho_l h'' T_{yy}\Omega
               + \int \theta\rho_l' h' T_{yu}\Omega .
$$
最后一项在 $(D'_\delta-A_\delta)$ 作用下任意幂小，理由仍是上述类空定位和扩楔的真空代表，固定阶测试上盖足够。

只估前两项的真空范数。令
$$
             d_v(k)=(1+|k-v|)^{-N}+(1+|k+v|)^{-N}
$$
其中 $N$ 充分大。$\widehat{h^{(j)}}$ 对 $j=1,2$ 分别有 $C_{N,f} v^j d_v(k)$ 上盖。由 $|T_{yy}|\lesssim ab$ 的真空谱系数界及 $\widehat\theta,\widehat\rho_l$ 各退一次幂，第二项的系数至多
$$
              C_{N,f} v^2 d_v(k)(1+\delta a+l b)^{-N}\qquad(b>0).
$$
第一项则由 $T_{yv}$ 的系数上盖 $Cb(M+|k|)$ 得
$$
              C_{N,f} v d_v(k)(M+|k|)(1+s a+l b)^{-N}.
$$
在 $db\,dk\,dM/b$ 求二次范数时，$\int |d_v|^2dk\le C_N$，不另付整个横频区间的宽度。第二项用 $B=l b$，$m=\sqrt{\delta l} M$，于是 $\delta a\ge m^2/(2B)$，给 $C_f v^2(\delta l)^{-1/4}$。第一项的 $M+|k|\le 2\sqrt{2ab}$ 可花 $C(sl)^{-1/2}$ 并降一次迅降阶，故上盖为 $C_f v(sl)^{-3/4}$。在近 $B=0$ 处由 $m$ 的有效长度 $O(\sqrt B)$ 保证可积。因 $3\gamma<1/4+\gamma/2$，两项给
$$
              \|K_{h,\delta} x_{0,\delta}\|
                         \le C_{x,f,\gamma} v^2 \delta^{-1/4-\gamma/2}.
                                                                    \tag{2}
$$
纵向无界阶跃的真空波按所引稿的截断极限解读，极限在每个固定频率先取，以上上盖直接用于极限波。

## 转成质量带

在 $K_{h,\delta}$ 的积分中用 $x$ 替换 $e^{-iua}x_{0,\delta}$，代价为常数，因为 $\|H_h\eta\|\le\|f\|_\infty\|b\eta\|$，被替换的两向量在 $b$ 图的差为 $O_x(\delta)$ 于 $|u|\le\delta$。故 (2) 给
$$
           \|a\widehat\lambda(\delta a)H_h x\|
                        \le C_{x,f,\gamma} v^2 \delta^{-1/4-\gamma/2}.
$$
现在把 $x$ 投到固定 $b$ 正紧带。因 $b$ 与所有算子强对易且有正下界，可将 $H_h$ 换成 $G_h$。在 $L<P\le2L$ 上，$a\asymp L^2$，取 $\delta=c/L^2$ 使 $\widehat\lambda$ 的模有固定正下界，有
$$
           \|\mathbf1_{L<P\le 2L} P G_h x\|
                   \le C v^2 L^{-1/2+\gamma} .
$$
对 $L$ 的二幂段平方求和、取 $\gamma<\epsilon$ 即得 (1)。任意上述测试投影的复张成稠密，使用楔内小菱形循环性和 Gaussian 宽度可任意取小。此处未对任意输入宣称 (1)。
