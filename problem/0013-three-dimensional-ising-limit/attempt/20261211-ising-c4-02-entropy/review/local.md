# 从分离横窗到逐条切线的二重对易子

ising-c4-02，Lacia。候选条件证明。沿用 [光面通量和分离横窗](../audit/disjoint.md)、[有限轨道窗](../balance/ward.md)、[热核](../heat.md) 和 [二重对易子](../metric.md) 的记号及上游前提。使用 $2\,du\,dv-dy^2$ 和 [08 增广网 (1)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)。本页独立复核了分离横窗的局部论证，细节见 [复核](pair.md)。未独立复核自原格到这些输入的全部推导。

## 结论

记 $\mathsf L=k^2+M^2=2ab$，$G_f=\int f(Y+x)\mu(dx)$，$H_f=bG_f$。在每枚实际切线的 $b>0$ 表示上，对实 $f,g\in C_b^\infty(\mathbb R)$ 有
$$
 \boxed{\quad
 D_{fg}=\tfrac12[G_f,[\mathsf L,G_g]]=G_{f'g'},\qquad R_g=0 .
 \quad}                                                            \tag{1}
$$
其中 $C_b^\infty$ 要求函数和各阶导数有界。左侧先按 $\operatorname{Dom}\sqrt{\mathsf L}$ 上的连续型理解，等式给出有界延拓。此处不需要先识别 $\kappa=h$ 或证明伸缩不变概率存在。

## 不经高强度酉极限的上界

本节只用 [二重对易子 (1)](../metric.md) 和有界剖面的代数几何。写 $D_g=D_{gg}$、$K_g=i[a,H_g]$。固定 $\lambda>0$。以 $W_p$ 记光面剖面区域，由
$$
  \sup_z\left(\lambda g(z)-\frac{|y-z|^2}{2\delta}\right)
    \le \lambda g(y)+\tfrac12\delta\lambda^2(g'(y))^2+C_{\lambda,g}\delta^2
$$
可知右侧剖面的区域沿 $u$ 移 $-\delta$ 后含于 $W_{\lambda g}$。按 [08 法向半阶域 (5)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md#法向半阶域) 的模序作相同的相减。记 $H_p(w)=e^{iwa}H_pe^{-iwa}$，在平移光滑测试上
$$
 \lambda\big(H_g-H_g(-\delta)\big)
 \le \delta a+\tfrac12\delta\lambda^2 H_{(g')^2}(-\delta)
                           +C_{\lambda,g}\delta^2 b .
$$
除以 $\delta$ 送零，得
$$
                \lambda K_g\le a+\tfrac12\lambda^2 H_{(g')^2}.       \tag{2}
$$
[08 同一处](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md#法向半阶域) 已有 $K_g$ 在 $\operatorname{Dom}\sqrt{1+a+b}$ 上的连续型界，故 (2) 伸至此域。

在 $b$ 的正紧带上，型域等于 $\operatorname{Dom}\sqrt{\mathsf L}$ 在带上的限制。$e^{itH_g}$ 保持它，且按 [二重对易子 (1)](../metric.md) 有
$$
 e^{-itH_g}a e^{itH_g}=a+t K_g+\tfrac12 t^2 bD_g,\qquad
 e^{-itH_g}K_g e^{itH_g}=K_g+t bD_g .
$$
后一式可把前式的参数取作 $s+t$，在 $e^{itH_g}v$ 上比较 $s$ 的一次系数。将 (2) 用在 $e^{i\lambda H_g}v$，而 $H_{(g')^2}$ 与 $H_g$ 强对易，故
$$
         \tfrac12\lambda^2 \big(bD_g-H_{(g')^2}\big)\le a .
$$
令 $\lambda\to\infty$ 再取所有正紧带。由 [二重对易子末节](../metric.md#横向质心的扣除) 的横向导数计算，得到
$$
    G_{g'}^2\le D_g\le G_{(g')^2}.
                                                                    \tag{3}
$$
若已使用 [二重对易子 (3)](../metric.md)，则可以直接从该式和同页末节读取 (3)。此处给另一个不用强预解极限的证明。

## 用两条有序的半轴

先固定一份表示。仅假设 (3) 和
$$
 D_{fg}=0\quad(f,g\in C_c^\infty(\mathbb R)\text{ 实，支撑有正距}).
                                                                    \tag{4}
$$
后者由 [分离横窗 (1)](../audit/disjoint.md) 给出。设
$$
             S_{fg}=G_{f'g'}-D_{fg}.
$$
取任意向量 $w$，令 $\nu(F)=\langle w,G_F w\rangle$。这是有限正 Borel 测度。由 (3) 及极化，在实 $L^2(\nu)$ 的导数像上，
$$
 r(f',g')=\langle w,S_{fg}w\rangle,\qquad
 0\le r(f',f')\le\|f'\|_{L^2(\nu)}^2 .
$$
这里 $D_{fg}$ 按型对 $f,g$ 对称，因为 $G_f,G_g$ 在型域上对易。Cauchy–Schwarz 表明 $r$ 只依赖于两导数的等价类。任一实光滑紧支函数的原函数均在 $C_b^\infty$，所以导数像稠密，$r$ 延成全空间上的正压缩型，记对应算子为 $P$。

若实光滑紧支 $\varphi,\psi$ 的支分别落在 $(-\infty,t)$ 和 $(t,\infty)$，取
$$
        f(y)=-\int_y^\infty\varphi(s)\,ds,\qquad
        g(y)= \int_{-\infty}^y\psi(s)\,ds .
$$
这两份原函数的支已有正距。再同乘一枚实光滑远截断 $\chi(y/L)$，其中 $\chi$ 紧支且在零附近为一，支距不会减小。由 (4) 和两导数乘积为零，截断后的交叉型为零。两导数在 $L^2(\nu)$ 中趋于 $\varphi,\psi$，因为原函数有界，截断导数为 $O(1/L)$。故 $r(\varphi,\psi)=0$。

取 $t$ 为 $\nu$ 的非原子点。两半轴内的测试分别稠密，故 $P$ 与该半轴的指标投影交换。这样的 $t$ 稠密，取单调极限得与全部半轴投影交换。另一方面 $g_L(y)=y\chi(y/L)$ 的导数一致有界且逐点趋一，故 $G_{g_L'}\to I$ 和 $G_{(g_L')^2}\to I$ 强成立。由 (3)，
$$
    0\le r(1,1)=\lim_L r(g_L',g_L')
         \le \lim_L \langle w,(G_{(g_L')^2}-G_{g_L'}^2)w\rangle=0 .
$$
于是 $P1=0$，与各半轴投影交换得到 $P$ 杀掉所有半轴指标。其线性张成稠密，故 $P=0$。让 $w$ 任意并极化得到 (1)。这个论证只在最后一步趋向常斜率，不需把无界仿射函数送入二重对易子。

## 固定任一实际切线

选任一实际切线 $X$，在长度一对数轨道段 $I$ 上取 $X_t=\sigma_t X$ 的 $dt$ 直积分，保留参数为中心标签。[有限轨道窗](../balance/ward.md) 给该积分上的有界剖面、混合 Ward 和 [08 通量 (1)](../../20261211-ising-c4-08-even-spectrum/ward/flux.md)。[分离横窗](../audit/disjoint.md) 中的真空谱只用 $C\,db\,dk\,dM/b$ 上盖，包括 $b\downarrow0$ 的无原子性。此界见有限轨道窗的 (3)。模数据只取 Poincaré 变换，不用同一纤维的伸缩。故先在 $I$ 上得到 (4)，再由上节得 (1)。

说明怎样把这一有界算子等式搬回 $X$。取对紧支实光滑窗在 $C^1$ 范数下稠密的可数表。对表中每个 $g$，在直积分上
$$
 D_g=\mathrm{w}\!-\!\lim_{n\to\infty}
 \tfrac12[G_g,[n(1-e^{-\mathsf L/n}),G_g]] .
$$
[二重对易子 (1)](../metric.md) 的 Cauchy 界在每枚单纤维上给同一范数上盖，故该弱极限即逐纤维的 $D_g$ 的直积分。右侧 $G_{(g')^2}$ 也逐纤维分解。于是可选一个 $t\in I$ 同时满足可数表中的 (1) 对角式。由 (3) 和极化，
$$
 \|D_g-D_f\|\le\|g'-f'\|_\infty(\|g'\|_\infty+\|f'\|_\infty),
$$
故这枚 $X_t$ 上对所有紧支实光滑剖面都成立。

置 $r=e^t$。由 [有限轨道窗 (2)](../balance/ward.md) 和平移协变，单位换元从 $X_t$ 到 $X$ 把 $\mathsf L$ 送到 $r^2\mathsf L$，把 $G_g$ 送到 $G_{g(\cdot/r)}$。因此对角式两边共同多出 $r^2$，得到 $X$ 上全部紧支剖面的等式。极化给 (4)，在该单纤维上再用两半轴论证即得 (1) 的完整范围。

不同切线间不须识别光面代数的弱极限。本页没有由 (1) 推出磁场律唯一性。
