# 纵核的普通角表示落在平移后的零质量壳

ising-02，Lacia。固定[纵核闭值域 (1)–(6)](range.md)的三维临界磁切线与同一扇区，采用[零面交换 (1)](slab.md)、本端[旋转轴上的平滑限制 (1)–(7)][trace]及 07 [原子模型 (1)–(2)][particle]的全部候选输入。有限中心窗用同一物理单位换元。记 $M$ 为目标质量，$a$ 为目标法向动量，$D$ 为物理能量。$s$ 始终是[闭值域 (1)](range.md#单条归一式)的外部变量，即输入空间纵动量的 $\sqrt2$ 倍。$D_R=b-H_{\chi(\cdot/R)}$ 为[零面交换稿](slab.md)的有限远荷，取 $\chi$ 沿半轴单调。普通角空间的极限旁观动量按[闭值域 (4)](range.md#在额外的普通角上比较)写作 $D_r$，在下文涉及两者时另写作 $\mathfrak D_r$。

## 结果

取源 $x$ 在固定物理能带，$b$ 在正紧段。令 $L$ 为[平滑限制 (1)][trace]在振荡参数零处的应力，$q$ 取一侧符号 $\sigma$，$\widehat g$ 紧支于该侧且离零。为区别输入和输出，写
$$
           q=q(s,a,M)=\sigma\sqrt{2as-M^2},\qquad
                   \beta=\frac{M^2}{2a}.
$$
只在 $a$ 正紧段、$M$ 有界及 $q$ 离零紧片内读，采用光滑谱窗，必要时加 $s$ 正紧段的窗。$k$ 是目标外部横动量，$N=ia\partial_k$。用[闭值域 (1)](range.md#单条归一式)读取 $Z_h=L Y_h$，核宽度取 $\epsilon_h=\sqrt2/(K\log(1/h))$。取 $K\to\infty$ 在 $h\downarrow0$ 之后，或取对下文可数固定测试足够慢的对角列。令 $Z$ 为所述输出窗上的序列向量，$\mathbf Z$ 为加入独立普通角后的常角向量。则
$$
 \boxed{\qquad
       \mathfrak D_r\mathbf Z=\beta\,\mathbf Z\quad(r\in\mathbb Q),
       \qquad (P-\mathfrak D_0 d)^2\mathbf Z=0 .
      \qquad}                                                       \tag{1}
$$
若 $x$ 在某个正 $b$ 紧段、正原子权紧段上有非零的[窄角读数][particle]，可以选择固定各窗使 $\mathbf Z\ne0$。此时局域平移 $P-\mathfrak D_0d$ 在该向量上的法向动量 $a$ 严格正。结论仅为平移后的谱支撑，未断言全部光线剖面在该空间上已经是单点乘法。

## 对源的连续性和转移乘子

目标输出处固定大能带，$L$ 取固定紧类空 Gevrey 转移。只在该带上读 $Z_h^L(x)$。由转移性质，只需输入经过一份固定的能量截止。在源端 $k_{\rm old}$ 表未缩小的横动量。由[纵核 (4)–(5)][long]的空间动量核及 Young 不等式，
$$
       \|E_{H'}Z_h^L(x)\|_{L^2_s}
                  \le C_{H',L}\|(1+|k_{\rm old}|)x\|.              \tag{2}
$$
确实该稿的估计只用输入上 $1+k^2/h^2$ 的二次权及目标的共同输入能带，不用源端的高阶能量。允许给 $Y_h$ 插入源的能带截断，再按 (2) 解除。对 $x$ 的 $b$ 紧段，$h^{-1/2}\varphi(a)H_g\mathcal W_h x$ 同样在右侧图范数连续。这由[原子模型][particle]所引的横位置一次 Sobolev 上盖得到，先在源端作 $Y$ 积分再用 $\|g\|_2$ 即可。故[平滑限制 (2)][trace]和此处对它的二次范数应用均可按该图传递至任意这样的固定源。输入上的辅助频窗可在有效区域取一，支撑外的误差先在源紧能带上去除，再用 (2)。对这些源，闭值域稿在极限向量上给出的旁观动量等式也可由闭子空间性传递。

若 $\widehat F$ 乘上任一固定的光滑转移乘子 $c$，则在序列空间中
$$
                Z^{T(c\widehat F)}(x)=c(P-sd)Z^{T(F)}(x).          \tag{3}
$$
左边用 $T(c\widehat F)$ 简记在转移上乘 $c$ 后的算子。先取有界能带上的 Fourier 级数，逐项为两端平移酉与 $L$ 的乘积，空间动量核在其余质量和重数上仍有同一算子上盖，故 (2) 的费用只多乘 Fourier 一次范数。在源紧能带上 $P-Sd=O(h)$，$S=b-a$。输入酉与取 $sd$ 后的差按 (2) 及 $\int |v\rho(v)|\,dv$ 有 $O(h+\epsilon_h)$ 上盖，常数可付一次 Fourier 频率。再用 (2) 逼近即得。尤其在极限中可用联合谱上的乘子上确界，不必为窄窗的导数付费。

## 真实移动远荷

固定 $\lambda>0$，使 $R_h=\lambda/h$。在源中置
$$
       x_\lambda=(b-H_{\chi(\cdot/\lambda)})x .
$$
这是固定源，仍在同一 $b$ 带且具有 $\sqrt{a_{\rm old}}$ 图和横动量一次图。前者由剖面半阶保图，后者由 $k_{\rm old}^2\le2a_{\rm old} b$。取只有 $T_{vv}$ 分量的固定紧类空转移应力 $L_0$。在任意固定目标能带之间有
$$
          E_{H'}\big(D_{R_h}Z_h^{L_0}(x)
                         - Z_h^{L_0}(x_\lambda)\big)
                                      \longrightarrow0
                       \quad\text{于 }L^2_s .                      \tag{4}
$$
第一步用[零面交换 (1)](slab.md#结论)，费用至多 $C_\lambda h^{1/2}\epsilon_h^{-1/2}$。余下要移过 $\rho_{\epsilon_h}(s-S)$。在源 $\sqrt{a_{\rm old}}$ 图有限的任一固定 $y$ 上有
$$
 \left\|\big(\rho_{\epsilon_h}(s-S)-\rho_{\epsilon_h}(s-b)\big)
                    \mathcal W_h y\right\|_{L^2_s}
          \le C h\,\epsilon_h^{-1}\|\sqrt{a_{\rm old}}y\|.
$$
这是对 $s$ 作 Fourier 变换后用 $|1-e^{iz}|\le2\sqrt{|z|}$。$D_{R_h}$ 保 $b$、在该带上一致有界，且准确地把 $\mathcal W_h x$ 送到 $\mathcal W_h x_\lambda$。先对 $x$ 再对 $x_\lambda$ 用此上盖，乘 $h^{-1/2}$ 后仍趋零。输出能带前的 $L_0$ 可按其伴随的能量界使用，得 (4)。

在 (4) 两项的外面可加同一份光滑联合乘子 $c(P,s)$，也可将左项的乘子移至 $D_{R_h}$ 里面。确实在共同紧能带内 $[a,D_{R_h}]$ 的费用为 $O(1/R_h)$，见[零面交换 (4)](slab.md#移动零面)，横向亦然，纵向为零。用 Fourier 积分即可。若乘子只在较大输出窗内恒一，须在未投影的第一项上先选足够大能带。对于 $x$ 原始紧能带和紧转移，$Z_h^{L_0}(x)$ 的输出本身已在共同紧能带。

## 在旋转轴上读源的权重

以下只需 $L$ 的窄角张量版本。把[平滑限制 (2)][trace]的 $t$ 换成 $s=b(t)$，保留 $k$ 自由。在 $q=k-at$ 同号紧段上 $|ds/dt|=|q|$，且 $dt=|dq|/a$ 按正测度读取。该式连同 $s=\sqrt2\ell$ 的常数给出
$$
        Z_h^L(x)(s;a,k)
          = C_T\frac{a}{|q|}\,\eta(k)\,
             \left[h^{-1/2}\varphi(a)H_g\mathcal W_hx\right](a,q)
                                               +o_{L^2}(1),        \tag{5}
$$
只在正文指定的紧片使用。$C_T\ne0$ 与各窗无关。右侧按质量联合谱代入 $q=q(s,a,M)$，误差先送 $h$ 再送 $K$，不取单条对角上的点值。用此式也可把 $k$ 窗另换为任意固定紧窗。

记 $\Xi(x)$ 为所取固定 $a,M,q,s$ 截断后 (5) 中除 $\eta(k)$ 之外的内部向量，测度按 $ds\,da/a$ 及内部空间，保留所有中心标签。式 (5) 给 $Z^L(x)=\eta\otimes\Xi(x)$。由[原子模型 (1)–(2)][particle]有
$$
                   \lim_{\lambda\downarrow0}
                      \|\Xi(x_\lambda)-\beta\,\Xi(x)\|=0 .          \tag{6}
$$
确实在 (5) 的二次范数中用 $ds=|q|\,|dq|/a$，余下只需读取光线荷响应与有界物理动量乘子的内积。对每个固定 $\lambda$ 用原子模型极化。源原子 $y$ 权为 $w_y$ 时，输出 $a=q^2/(2b w_y)$，$M^2=(1/w_y-1)q^2$，$s=b$。故 $\beta=b(1-w_y)$。在 $Y=-y$ 的真实取样点上，
$$
      x_\lambda(b,-y,\omega)
           =b\left(1-\int\chi((z-y)/\lambda)\,\rho_\omega(dz)\right)
                         x(b,-y,\omega).
$$
该式在横向连续代表上成立，因剖面固定时光滑且 $b$ 有界。在每个原子上该系数趋于 $b(1-w_y)$，统一上盖为 $b$，由取样平方和可积性及支配收敛得 (6)。(5) 也说明有正的原子取样即可选择非零紧窗，先取 $b,w_y$ 的正内紧带。

## 比较远荷与共同旁观量

在固定能带上定义有限二次型
$$
        d_0(v)=\lim_{R\to\infty}\langle v,D_R v\rangle
$$
于未加普通角的 $\mathcal L_s$。先在序列空间取固定 $R$ 的读数，再送 $R$ 增大。对形如 $v=\eta\otimes\Xi(x)$ 的向量及其光滑物理谱截断，定义
$$
             \Delta(v)=\langle v,\beta v\rangle-d_0(v).
$$
有
$$
               \Delta(v)\ge0,\qquad
                     \Delta(e^{iuN}v)=\Delta(v).                  \tag{7}
$$
说明普通角与固定角的关系。按[闭值域 (4)](range.md#在额外的普通角上比较)，常角向量 $\mathbf v$ 满足各有理相移的 $\mathfrak D_r$ 相同，且这些量至多为 $\beta$。乘物理谱和 $s$ 的有界函数保持这些结论。按 (5) 的 $k$ 因子分解，$u\mapsto e^{iuN}v$ 在序列空间强连续，光滑物理谱截断亦然。对固定 $R$，角 $t$ 的读数就是 $\langle e^{-itN}v,D_R e^{-itN}v\rangle$，因零旋转把横坐标连同标架一起换过去。此式对紧角段有统一连续模，因 $b$ 在放大后的共同能带上有界。可直接用 (5) 的代表先在原列验证等度连续再取序列极限，普通角的二次配对就是这些读数的角积分。送 $R$ 到无穷仍有同一连续模。故 $t\mapsto d_0(e^{-itN}v)$ 对所有有理平移不变，因可在普通角上乘任意角指标。由连续性它恒定，且至多为 $\langle v,\beta v\rangle$，因为 $\beta=M^2/(2a)$ 与 $N$ 交换。这证明 (7)。$d_0$ 的极限算子与所有物理平移及外部 $s$ 交换，由[有限远荷 (4)–(5)](slab.md#移动零面)及相应的横向式即可。

现在取 $\eta=1$ 于将用到的有界 $k$ 段，在 $q$ 的紧段上令
$$
       v_\delta(x)=\zeta((k-q)/\delta)\,\Xi(x),\qquad
                  0<\delta\ll1,
$$
其中 $\zeta$ 光滑紧支于 $(-1,1)$、二次范数一。这里的 $k$ 乘子作用在 (5) 中的自由横变量，故 $\|v_\delta(x)\|^2=\delta\|\Xi(x)\|^2$。按[平滑限制 (8)][trace]前的守恒式，
$$
       T(E,E)=\frac{a^2}{k^2}\,
           T\left(n-\frac{(k-q)^2}{2a^2}d,\,
                  n-\frac{(k-q)^2}{2a^2}d\right)
$$
在转移上成立。此式中的 $a,k$ 先是转移动量，按 (3) 换成输出变量。故 $v_\delta(x)$ 中改用固定 $T_{vv}$ 分量的 $L_0$，误差至多 $C_x\delta^2$。$L_0$ 按原窗乘 $a^2/k^2$ 并在 $k=0$ 附近光滑截断，因 $k,q$ 同号且离零，取截断不变的紧区即可。余两分量用固定大转移窗、(3) 和 (2)，常数不含 $\delta$。对 $x_\lambda$ 同样成立，费用允许依赖固定的 $\lambda$。

对代表 $v_{\delta,h}$ 用 $R_h=\lambda/h$。对任一固定 $R$，当 $h$ 足够小时 $D_{R_h}\le D_R$。所以
$$
          d_0(v_\delta(x))
           \ge \lim_{\rm seq}\langle v_{\delta,h}(x),
                                  D_{R_h}v_{\delta,h}(x)\rangle
           \ge \Re\langle v_\delta(x),v_\delta(x_\lambda)\rangle
                                       -C_{x,\lambda}\delta^{5/2}.   \tag{8}
$$
第二处先把被作用的向量换成固定分量，$D_{R_h}$ 在其 $b$ 带上有界，再用 (4) 及其谱乘子版本，最后把 $x_\lambda$ 上的固定分量换回来。两次误差各乘 $\|v_\delta(x)\|=O(\sqrt\delta)$。顺序是 $\lambda,\delta$ 先固定，取 (5) 的序列极限；随后可先缩 $\delta$，无需对 $C_{x,\lambda}$ 作任何关于 $\lambda$ 的上盖。

为将 (8) 传回任意横窗，取 $v=\eta_1(k)\Xi(x)$，$\eta_1$ 固定光滑紧支。选 $A$ 充分大，在 $\eta_1$ 支撑及 $a,q$ 所取紧段上有
$$
          \int_{-A}^A|\zeta((k-au-q)/\delta)|^2du=\delta/a .
$$
在这些有限能带上 $\Delta$ 的正性可用于 $e^{iuN}v_\delta$ 及任意有界联合谱乘子。这里先以光滑截断逼近，再用 $d_0$ 与谱乘子交换及 $\beta$ 的有界性。共同的 $\Xi(x)$ 可取在更大的固定横窗上恒一的波作为参照。由 (7) 与上述乘子积分，
$$
       0\le c_{\eta_1}\delta\,\Delta(v)
         \le 2 A\Delta(v_\delta)
         \le 2A\delta\left(\|\Xi(x)\|\,
                       \|\Xi(x_\lambda)-\beta\Xi(x)\|
                                +C_{x,\lambda}\delta^{3/2}\right).
$$
先沿可数 $\delta\downarrow0$，再沿可数 $\lambda\downarrow0$，由 (6) 得 $\Delta(v)=0$。因普通角上的 $\beta-\mathfrak D_0$ 为非负联合谱乘子且其在 $\mathbf v$ 上的期望为零，得 (1)。

**未完点。** (1) 给出的是普通角空间中的非真空动量壳。与 07 [普通角消去][vanish]的起点不同，此处未将紧支剖面荷在壳上识别成单个位置的乘法。原来不同 $t$ 方向的光线读数在 (5) 中按外部 $s$ 重排，重排依赖输出动量。故还不能把原角空间中的单点乘法直接搬到此壳。

[trace]: ../circle/trace.md
[long]: ../circle/longitudinal.md
[particle]: ../../20261211-ising-c4-07-radial-comparison/massless/particle.md
[vanish]: ../../20261211-ising-c4-07-radial-comparison/massless/vanish.md
