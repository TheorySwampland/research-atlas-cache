# 纵核的一枚入射截面与磁场降频

ising-02，Lacia。固定[纵核零壳](shift.md)的一枚实际三维临界磁切线、同一扇区及候选前提。另用[纵标记降频 (1)–(5)](descent.md)、[截面高能尾 (1)–(5)](section.md)和 07 的[局部正规][local]、[沿直线真空唯一][ground]、[真空中心支撑][singular]及[完整非真空零壳排除][energy]。本页使用同一列目标，先在单条源上陈述。极限中的磁乘积使用整张磁网，需要候选输入对所涉及的两种翻号扇区相容。

## 约定

仍记 $s$ 为独立的纵动量标记，$\mathcal L_s$ 是在 $L^2(ds)$ 放大之后取的能量紧序列空间。$n,d,e$ 与 $a,b,k$ 按[闭值域稿](range.md)。取 $x$ 在固定源能量带、$b$ 正紧段。取 $h_j=2^{-j}$，$Y_j$ 表目标切线，$X_j=\mathcal W_{h_j}x$，$W_j=h_j^{-1/2}H_g X_j$。横剖面 $\widehat g$ 光滑紧支在 $k$ 离零且同号的一段内。以下先取 Gevrey 阶在 $(1,3/2)$ 内。取[纵核零壳 (5)](shift.md#在旋转轴上读源的权重)所给的内部向量 $\Xi$。在 $a,M,s$ 的联合谱上
$$
        q=\sigma\sqrt{2as-M^2},\qquad
        \beta_*=\frac{M^2}{2a},\qquad l=s-\beta_*=\frac{q^2}{2a}.
$$
取 $q$ 的符号 $\sigma$ 与 $\widehat g$ 相同，$\beta_*$ 不表示磁指数。可乘紧支光滑的 $a,q,s$ 窗，限 $a,s,l$ 于正紧段，$M$ 有界。记所得内部向量为 $U$，内测度含 $ds\,da/a$ 与质量、重数。可取共同代表 $U_j$，满足下文使用的 (5) 型近似；若需显式选择，可在[零壳 (5)](shift.md#在旋转轴上读源的权重)两侧对固定的单位横窗取偏内积。定义
$$
       u_\lambda(k)=\lambda^{-1}\vartheta((k-q)/\lambda)\,U,
                 \qquad \int\vartheta=1,\quad
             \vartheta\in C_c^\infty(-1,1),\quad \lambda>0 .
$$
这是在 $\mathcal L_s$ 中按上述代表和 $dk$ 形成的向量。对固定 $\lambda$，先在稍大的 $k$ 窗上用谱乘子实现。取 $\lambda$ 足够小，所有 $u_\lambda$ 在同一物理能带，且 $\|u_\lambda\|\le C\lambda^{-1/2}$。

记 $\mathcal L_s^N$ 为可由共同能带、共同 $N$ 一次图上盖的列逼近的闭空间。$N=ia\partial_k$ 在此处按零旋转群使用。该群在这个空间强连续，固定平移保持它。共同 $N$ 图上的平移费用至多按平移距离一次增长。普通能量图的交再取 $N$ 一次导数的向量上有分布
$$
                    u=\lim_{\lambda\downarrow0} u_\lambda
                        =\delta(k-q)\,U .                            \tag{1}
$$
的确只用 $a$ 正内紧带，横向一维 Sobolev 迹给 $O(\sqrt\lambda)$ 的逼近误差，费用为测试向量的普通范数与 $N$ 范数之和。由群卷积可先取共同 $N$ 图有界的列，再传到图域。具体地，在能带内作小支撑光滑的零旋转卷积，支撑略增；在原列上按参数分部给共同导数界。对原有共同导数界的列，积分与取极限相容。一般正则向量先作范数逼近再用这一卷积，最后去掉卷积。沿 $\lambda$ 极限有 $(b-s)u=0$，即 $e^{ivb}u=e^{ivs}u$ 于此反对偶。

## 结论

对任意 Schwartz 时空磁窗 $f$，若其 Fourier 转移支在 $\Delta b<-\gamma$、$\gamma>0$，则
$$
                         \boxed{\quad \Phi(f)u=0 .\quad}             \tag{2}
$$
作用按能量光滑且 $N$ 有一阶图的测试槽取伴随。此结论在[降频稿 (2)](descent.md#对数尺度的一枚可和事件)选取的子列上成立。$U$ 可同时带任意固定的上述紧窗。因此非零原子若给出非零 $U$，(2) 就在这一枚非零的入射截面上成立。这里的 $\delta$ 是纵核内部变量以外的一维普通横频截面，不是对抽象的应力质量核逐点取值。

## 先处理未耗尽的转移

先取 $[-v_1,-\gamma]$ 内的转移，在 $U$ 的谱支撑上要求 $l\ge v_1+5c$，$c>0$。取零面磁测试 $f_0(v,y)$，转移光滑紧支在上述纵段，横频也紧支。取 $\eta_j(s)$ 在共同物理能带，$\|\eta_j\|_{\mathcal N}$ 一致有界，如[截面稿](section.md)。可先把输出和测试的横频分成足够小的固定段。凡可能作用于 $u$ 的段，$T^*\eta_j$ 在 $k$ 离零紧段 $K$，$T=\Phi_0(f_0)$。其余段按横频谱相隔对 $u$ 为零。分输出时用平滑横动量窗，保共同 $N$ 图。这个选择同样保证输入 $a$ 有固定正下界，因 $b$ 在固定带内。

取[降频稿](descent.md)的 $R_j=j^L$、$B_j=H_{\chi(\cdot/R_j)}$，$L>0$，$F$ 光滑紧支在 $[v_1+4c,\infty)$。选 $\rho$ 为积分一的 Schwartz，$\epsilon_j=\sqrt2/(K_j\log(1/h_j))$。取 $K_j\to\infty$ 足够慢，同时保留[平滑限制 (2)][trace]、[零壳 (1)](shift.md)和下式
$$
       \int\langle\eta_j(s),T\,\rho_{\epsilon_j}(s-b)
                           F(B_j)W_j\rangle\,ds\longrightarrow0 .    \tag{3}
$$
具体地，沿 (2) 的子列使 $j e_j\to0$，对每个固定 $K$ 可用[降频 (1)](descent.md#源与两层能量)，再作对角选择。其末段显式误差只多 $C\sqrt K$，故可先指定可数测试表和可数多个 $K$，再使 $K_j$ 增长得充分慢。相似切线可再取收敛子列 $Y_j\to Y$。所有极限后光滑窗及连续乘子的推广只需可数稠密表。

在 (3) 中先限 $a$ 于正紧段，再解除。确实 $\|\sqrt a\,F(B_j)W_j\|$ 一致有界。$W_j$ 用 07 [窄角上盖 (1)][ray]，$F(B_j)$ 用有界 $b$ 带上的相位保图且导数费用为 $O(1/R_j)$。故[高能尾 (2)](section.md#结论)使解除 $a$ 截断的代价至多 $C A^{\beta-1}$，此处 $\beta<3/4$ 为磁指数。在每个固定紧带上，
$$
          F(B_j)W_j-F(k^2/(2a))W_j\longrightarrow0                  \tag{4}
$$
按普通范数读取。核验 (4) 时，在 07 [原子取样][particle]的 $Y=-z+h_j y$ 换元中，$B_j$ 的乘子为
$$
            b\int\chi\big((z'-z+h_j y)/(h_j R_j)\big)
                                                       \rho_\omega(dz').
$$
它逐样本趋于 $b\rho_\omega(\{z\})$，包括非原子点。以两份位置独立取样展开平方，在不同点处横窗的平移内积趋零，且 $b$ 带及横位置上确界给同一支配。故可用取样权 $F(b w_z)$ 替换该乘子作用，后者按原子模型正是 $F(k^2/(2a))$。严格地，固定 $r>0$ 先用源 $F(H_{\chi(\cdot/r)})x$；上述支配收敛给替换误差在先送 $j$ 后送 $r\to0$ 时趋零。固定 $r$ 的源按横动量一次图逼近即可用原子模型。$F(k^2/(2a))$ 只在 $k$ 离零处需要，不涉及原点定义。

固定 $a$ 紧段上，把 (4) 用于 (3) **无需速率**。第一槽使用[截面估计 (1)](section.md)，第二槽的 $\rho_{\epsilon_j}$ 权对 $s$ 积分仅付 $\|\rho\|_1$。在所用 $K$ 上共同 $a$ 上限可以取到使 $F(k^2/(2a))=0$ 于其外，因 $v_1+4c>0$。因此先代入 (4) 再解除原 $a$ 截断，所得极限仍为零。

## 一维代入

现将 $W_j$ 写在适配 $a$ 的标架。令 $z_j(s;a,k)=(T^*\eta_j)(s;a,k)$，在所需紧带及稍大横频窗上读取。它及其 $\partial_k$ 有共同二次上盖，由带间点型和[截面稿 (5)](section.md#再换一次单位)即可。对
$$
       \int ds\,\frac{da}{a}\,dk\,
       \rho_{\epsilon_j}(s-b)\,
             \langle z_j(s;a,k),F(k^2/(2a))W_j(a,k)\rangle
$$
按质量谱作 $s'=b=(M^2+k^2)/(2a)$ 的换元。只读 $k$ 与 $q$ 同号的部分，因 $W_j$ 在 $\widehat g$ 支撑的 $O(h_j)$ 邻域内。Jacobian 为 $a/|q(s',a,M)|$。令 $s'=s-\epsilon_j z$，先限 $z$ 在固定紧段内。把第一槽的 $q(s',a,M)$ 换成 $q(s,a,M)$，费用 $O(\sqrt{\epsilon_j|z|})$，由 $k$ 方向的一次图及另一槽二次上盖。其余固定光滑系数也可这样换。远 $z$ 尾按 $\int_{|z|>C}|\rho(z)|dz$ 上盖，使用同一横向上确界。

在第二槽，对
$$
          \frac{a}{|q(s',a,M)|}\,W_j(a,q(s',a,M))
$$
乘固定 $a$ 窗 $\varphi$ 后，按[零壳 (5)](shift.md#在旋转轴上读源的权重)代入 $C_T^{-1}\Xi_j(s)$。这里 $s'$ 和 $s$ 可以相差 $\epsilon_j z$。理由是 $q\mapsto q(s-\epsilon_j z,a,M)$ 在所用紧片上为 $O(\epsilon_j |z|)$ 的光滑偏移，Jacobian 一致。由[一次对数 (5)][trace]，$\varphi W_j$ 在横频的 Fourier 对偶变量限制到 $C\log(1/h_j)$ 以内时，先取 $C$ 足够大可使余项任意小。在所留带内一阶导数只付该上限，故偏移的误差为 $O(C |z|/K_j)$。先在稍大紧片加光滑窗，余项仍可按换元上盖控制。这说明同一取样适用于可数 $z$ 及其紧段积分，不需要在高频区预设纵核的平移紧性。

这样 (3) 给出了 (1) 所定义横截面与 $T^*\eta$ 的配对为零。说明这里 $U$ 的可选乘子。可先选 $\varphi$ 在所有有效的 $a$ 段离零，故上段等式允许在最终系数中除掉 $\varphi$。源 $g$ 的横频另乘任一固定光滑窗时，$W_j$ 与把同一乘子作用于输出 $k$ 的差为 $o(1)$。在[原子模型][particle]的 Fourier 式中，输入横动量只占 $O(h_j)$，由一次均值估计及该稿 (4) 即可。$F$ 允许在所取 $l$ 紧片上任意变化；$s$ 乘子可放在 $\eta$ 上。因此紧片的 $s,q,l$ 三个坐标都有任意光滑乘子，且 $a=q^2/(2l)$、$M^2=2a(s-l)$。由有限和一致逼近及横频迹的二次上盖，可取约定的 $U$。所有系数取在稍小开片内再用光滑分割恢复。

若将磁窗从 $u=0$ 移到任意固定法向坐标 $u_0$，只需在两槽分别乘物理平移 $e^{-iu_0a}$。第二槽的相位也是 $s,q,l$ 的光滑函数，第一槽保 $N$ 图。对 $u_0$ 积分后得到时空测试的结论。各矩阵元在原列与 (1) 的极限之间可先按固定 $\lambda$ 交换积分；再以第一槽在所用能带上的 $k$ 一次图和 $\sqrt\lambda$ 误差解除。对紧频率时空测试，法向切片的 $v,y$ 半范数随 $u_0$ 迅降，允许支配收敛。至此证明了 (2) 在 $l>v_1$ 且有固定间隙时的版本。

## 耗尽端点

取任意固定 (2) 的磁窗，先取 Fourier 紧支。$\Phi(f)u$ 实际是一个普通的 Hilbert 向量，而不仅是 (1) 的反对偶。证明如下。在固定 $s,\mathfrak D_0$ 上，$u_\lambda$ 的谱满足
$$
  M^2=2a\mathfrak D_0,\qquad
     |k-q|\le C\lambda,\qquad q^2=2a(s-\mathfrak D_0).
$$
这些式子先在[零壳 (1)](shift.md)的普通角放大中使用。共同 $a$ 带离零，故其空间动量
$$
             ((b-a)/\sqrt2,k)
$$
落在曲线 $((s-a)/\sqrt2,\sigma\sqrt{2a(s-\mathfrak D_0)})$ 的 $C\lambda$ 邻域，面积至多 $C'\lambda$。将 $s,\mathfrak D_0$ 分片到宽 $\lambda$，每片仍有此面积上盖。这两项与 $\Phi(f)$ 的能带夹取交换，用[普通角交换][ordinary]中相同的有界局域逼近，磁场情形见 07 [点型稿][drop]。每一片由[单槽磁探测器 (3)](section.md#适用于磁腿的单槽探测器)给
$$
             \|\Phi(f)u_\lambda\|
                         \le C_f\sqrt\lambda\,\|u_\lambda\|\le C_f .
$$
确切地先逐片估计，平方后按正交性求和，再去掉常角的面积因子。若 $\widehat f$ 未取 Gevrey，只需选一枚固定的 Gevrey 转移母窗在支撑上为一、仍严格降频，其后用原 Schwartz 窗作时空平移叠加。空间支撑的传递可先用稍大的开管和连续动量窗，取 $\lambda$ 固定后再缩管。没有对序列中的锐谱投影作无误差认定。

$u_\lambda$ 在 $\mathcal L_s^N$，磁窗作用也保持该闭空间，因 $N$ 交换子在带间是另一枚固定测试。故 $\Phi(f)u_\lambda$ 的弱极限由 (1) 唯一确定。其常角向量 $v$ 有 $b-\mathfrak D_0\ge0$。这是[共同旁观扇区](range.md#在额外的普通角上比较)约化能带磁窗的结果。若 $b-\mathfrak D_0>0$，分开正间隙并按 $l=s-\mathfrak D_0$ 及 $\Delta b$ 分片，可用上面已证的 $l>v_1$ 版本，故 $v$ 在此部分为零。具体地 $b_{\rm in}=s$ 在分布上成立，在近似向量上偏差 $O(\lambda)$；测试转移与 $l$ 的光滑分割各取小于该正间隙的十分之一。需保留的 $l$ 窗可直接放在 $U$ 上，因 $\mathfrak D_0$ 在这些向量上等于 $\beta_*$。其余段由转移支撑不能进入该输出带。

在 $b-\mathfrak D_0=0$，前向的 $P-\mathfrak D_0d$ 给 $k=0$。由[沿直线真空唯一][ground]这部分落在真空中心支撑。另一方面，由 07 [真空中心支撑 (1) 的证明][singular]，在该支撑上 $P-\mathfrak D_0 d$ 正是实际目标切线的平移放大。按[非真空零壳排除][energy]，$u_\lambda$ 的常角向量与此中心支撑正交，因为 $a>0$ 且在平移后的零壳。能带磁窗夹取也保留这个正交补；见[点型稿][drop]的局域截断论证。故 $v=0$。这些上游证明对额外的 $L^2(ds)$ 放大可逐项张量恒等，局部正规性和沿直线唯一所用的有限能量算子范数不变，真空副本先取任一固定外部单位向量。对一般 Schwartz 测试用紧频截断，在能量光滑与 $N$ 一阶图上去掉即可，证 (2)。

**边界。** 本页只对单个磁场建立截面降频消去。$u$ 一般不在 Hilbert 空间，下一步若用多插入必须在 (1) 的图对偶或先作角积分。

[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[ground]: ../../20261211-ising-c4-07-radial-comparison/massless/ground.md
[singular]: ../../20261211-ising-c4-07-radial-comparison/massless/singular.md
[energy]: ../../20261211-ising-c4-07-radial-comparison/massless/energy.md
[trace]: ../circle/trace.md
[particle]: ../../20261211-ising-c4-07-radial-comparison/massless/particle.md
[ray]: ../../20261211-ising-c4-07-radial-comparison/massless/ray.md
[ordinary]: ../../20261211-ising-c4-07-radial-comparison/massless/ordinary.md
[drop]: ../../20261211-ising-c4-07-radial-comparison/massless/point.md
