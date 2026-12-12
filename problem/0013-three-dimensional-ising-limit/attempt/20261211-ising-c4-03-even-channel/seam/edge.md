# 等速热浴的可逆梯度及一维固定空间

ising-03，Lacia。使用同题本机 `59f360ab` 下 05 端[层核](../../20261211-ising-c4-05/layer.md)、[同层比值 (2)–(4)](../../20261211-ising-c4-05/evolution/ratio.md)、[根重权极限](../../20261211-ising-c4-05/evolution/tilt.md)、[实幂交换 (1)–(4)](../../20261211-ising-c4-05/evolution/balance.md)以及 07 端[原格反向稿 (4)–(6)](../../20261211-ising-c4-07-radial-comparison/shell/reverse.md)的输入。下文是候选推导，独立核算了方格权、半群传递及微观极限，未独立核验上游。

本页取原格临界真面律 $\pi$，$T$ 为物理传递。对 $\eta\in\Omega=\{-1,1\}^{\mathbb Z^2}$，写 $D_i f=(f(\eta^{i,+})-f(\eta^{i,-}))/2$。令
\[
 p_i(s)=\pi(\eta_i=s\mid\eta_{\ne i}),\quad m_i=4p_i(+)p_i(-),\quad
 \mathcal H=\bigoplus_i L^2(\Omega_{\ne i},m_i\,d\pi),\qquad Df=(D_i f)_i .
\]
$L=D^*D$ 在 $L^2(\pi)$ 上取最大梯度型域，能量是 $\sum_i E_\pi\operatorname{Var}(f\mid\eta_{\ne i})$。特别每站热浴更新速率为一。$p_i$ 取连续版本，有确定上下余量。由[原格反向稿 (4)–(6)](../../20261211-ising-c4-07-radial-comparison/shell/reverse.md)同样的半空间配分函数表示及实场赔率，改动 $k\ne i$ 时
\[
 \operatorname{osc}_k p_i\le C H_{ik},\qquad H_{ik}=(1+|i-k|)^{-2p},\quad p>1 ,
 \tag{1}
\]
且 $p_i(+)$ 单调。具体在给定其余整面后，翻站对数赔率等于水平场项加两侧各一份相对配分函数的对数，混合差由自由壁第一层二点上盖。可先在有限盒算，再用任意实场下远壁影响趋零。下文统一用水平平移协变版本。

## 两站方格

有强连续的自伴保正收缩半群 $W_s=e^{-sK}$ 作用于 $\mathcal H$，满足
\[
 \boxed{\quad W_s Df=D e^{-sL}f\quad (f\in\operatorname{Dom}D).\quad}
 \tag{2}
\]
它传递等速热浴。07 端[单站不可逆](../../20261211-ising-c4-07-radial-comparison/shell/reverse.md)处理的是 $T$ 自身一步。

为证，先只允许有限集合 $\Lambda$ 内翻站，保留外部所有自旋。给定 $i,j$ 外的面，写 $a,b,c,d$ 为 $(\eta_i,\eta_j)=(++,+-,-+,--)$ 的四个条件概率。由吸引性 $ad\ge bc$。设
\[
 e_i^+=ac/(a+c),\quad e_i^-=bd/(b+d),\qquad
 e_j^+=ab/(a+b),\quad e_j^-=cd/(c+d).
\]
$i$ 边的上标是 $j$ 站取值，条件边权为 $4e_i^s$。取下列闭区间的中点 $\lambda$，
\[
 \left[\max(e_i^+e_j^+/a,e_i^-e_j^-/d),\
              \min(e_i^+e_j^-/c,e_i^-e_j^+/b)\right].
\]
四个端点比较都化成 $ad\ge bc$。在每个无序对 $i<j$ 上取 $d_{ij}v=D_j v_i-D_i v_j$，权为 $16\lambda$ 乘该对以外的自旋边际。令
\[
 K_\Lambda=D_\Lambda D_\Lambda^*+d_\Lambda^*d_\Lambda .
\]
$K_\Lambda\ge0$，且 $d_\Lambda D_\Lambda=0$ 给出 (2) 的有限集合式。令 $c_j(\eta)=p_j(-\eta_j)$，$v_j(i\pm)$ 表在 $i$ 站正负配置时读取 $v_j$。在 $i$ 边，$j$ 站取值 $s=\pm1$，记 $r_{ij}=\lambda/e_i^s$。$K_\Lambda v$ 的 $i$ 坐标含 $v_i$ 一项，每个 $j\ne i$ 另贡献
\[
 r_{ij}(v_i(\eta)-v_i(\eta^j))
 +s\big[(c_j(i+)-r_{ij})v_j(i+)-(c_j(i-)-r_{ij})v_j(i-)\big].
 \tag{3}
\]
$\eta^j$ 为翻动 $j$。确实 $D_j^*v_j=2\eta_j c_j v_j$，而 $d_{ij}^*d_{ij}$ 的 $i$ 项为 $r_{ij}[v_i(\eta)-v_i(\eta^j)-s(v_j(i+)-v_j(i-))]$。$\lambda$ 的选取保证 $r_{ij}$ 在 $c_j(i+),c_j(i-)$ 之间，括号中的两项乘 $s$ 后系数均非正，绝对值和至多 $C H_{ij}$。

因此 $K_\Lambda=K_{0,\Lambda}+I_\Lambda-J_\Lambda$，$K_0$ 按根 $i$ 固定，在其余自旋以 $r_{ij}$ 翻动 $j$，$J$ 为非负空间跳转算子。前者各项可逆，因为 $(4e_i^s)r_{ij}=4\lambda$。后者自伴，且由 (1)、有限能与行列和上盖，其范数一致有界，去掉 $|i-j|>l$ 的部分只花 $C\sum_{|k|>l} H_{0k}$。这里 $J_\Lambda$ 与 $I_\Lambda$ 在 $\Lambda$ 外均补零。$K_{0,\Lambda}$ 也在外面补零，故其非负型随 $\Lambda$ 增大。所有取极限的空间均固定。

取 $\Lambda$ 耗尽整面，$L_\Lambda$、$K_{0,\Lambda}$ 各自按单调型极限强预解收敛到最大型域算子 $L,K_0$。极限型域稠密，因为有限柱和有限边柱已足够。也可直接对 $\|f-u\|^2+\mathcal E_\Lambda(u)$ 取极小元，用任一固定较小集合的弱下半连续性，再用极小值和严格凸性得到强收敛。$I_\Lambda-J_\Lambda$ 有一致上界且强收敛，由足够大正参数的预解级数得 $K_\Lambda\to K=K_0+I-J$，$K\ge0$。对连续谱函数 $e^{-s x}$ 用预解式多项式逼近即有半群强收敛。每个 $D_i$ 是从 $L^2(\pi)$ 到单边空间的有界算子，遂逐坐标通过 (2)。有限系统 (3) 非对角非正，故半群保正，极限同样保正。

$K_0$ 在每个固定根的半群 $P_s^{[i]}$ 保持连续函数。这里补充理由。两站表由有限个条件赔率和归一化确定，因有限能，$r_{ij}$ 的第 $k$ 站振荡对于 $k\ne i,j$ 至多 $C(H_{ik}+H_{jk})$。给 $k=j$ 添一个固定常数仍有按 $k$ 的一致可和上盖。取有限翻站系统，对局部柱 $\phi$，用同一站的最大相同翻转率耦合两份链。若初始仅第 $k$ 站不同，在时间 $s$ 各站不同的概率向量由 $e^{sC}\mathbf1_k$ 逐项控制，$C_{jk}=\operatorname{osc}_k r_{ij}$，$j,k\ne i$。这是有限常微分不等式，冻结站仍受同一上盖。故任意有限系统半群作用于 $\phi$ 后的第 $k$ 站振荡至多 $\sum_j(\operatorname{osc}_j\phi)(e^{s C})_{jk}$，对 $k$ 可和，有限时间区间上可由区间末端同一向量控制。比较两套嵌套翻站系统的 Duhamel 式，只需加上遗漏站的振荡之和，故在一致范数收敛并与上述二次极限相同。每个有限系统保连续，结论由局部柱的一致稠密性成立。删去固定若干站的翻动同理。

## 固定根的缩放

令 $h_n(i)=D_i T^n\eta_i>0$，$\gamma_n=E_\pi h_n(0)^2$。采用 05 端[同层比值 (2)–(4)](../../20261211-ising-c4-05/evolution/ratio.md)。对固定 $i,j$，$h_n(j)/h_n(i)$ 有一致收敛的连续正极限。写 $V=\log(h_n(i)/h_l(i))$，$n\ge l$，则
\[
 \sum_{j\ne i}\|\operatorname{osc}_j V\|_\infty^2
         \le C l^{-\epsilon}.
 \tag{4}
\]
确实在半径 $s=l^\theta$ 内用该稿 (4) 的 $C(s/l)^\delta$ 逐站上盖，外部按 (3) 用 $C s^{2-2p}$，取 $\theta>0$ 充分小。每个 $h_n$ 固定 $n$ 有确定正下界，独立于 $i$ 站的自旋。

记 $\rho_{2,0}$ 为 $\pi h_n(0)^2/\gamma_n$ 的局部弱极限，记 $\nu$ 为 $m_0\rho_{2,0}$ 删除第零站后的测度，$\mathcal H_* = L^2(\nu)$。这是有限测度，未除总质量。取边长趋于无穷的方片 $\Lambda_n$，对连续实函数 $\phi$ 定义
\[
 (\mathcal I_n\phi)_i
   =\frac{\mathbf1_{\Lambda_n}(i) h_n(i)}{\sqrt{|\Lambda_n|\gamma_n}}\,
                      \phi_i,\qquad
 \phi_i(\eta)=\phi((\eta_{i+k})_{k\ne0}).
\]
因此 $\|\mathcal I_n\phi\|_{\mathcal H}\to\|\phi\|_{\mathcal H_*}$。称 $v_n$ 对应于 $\phi\in\mathcal H_*$，若存在连续的 $\phi_l\to\phi$ 使 $\lim_{l\to\infty}\limsup_{n\to\infty}\|v_n-\mathcal I_n\phi_l\|=0$。挑任一另一组连续逼近不改变此定义。

有 $\mathcal H_*$ 上的强连续自伴保正收缩半群 $\mathcal W_s$ 使
\[
 \boxed{\quad v_n\ \text{对应于}\ \phi
       \quad\Longrightarrow\quad W_s v_n\ \text{对应于}\ \mathcal W_s\phi .\quad}
 \tag{5}
\]
其构造不依赖所取方片。

先看 $P_s^{[i]}$。若有界实 $V$ 满足 $\ell^2=\sum_j\|\operatorname{osc}_j V\|_\infty^2<\infty$，则对 $|z|\ell\le1$ 有
\[
 \|e^{zV}P_s^{[i]} e^{-zV}\|_{2\to2}
          \le \exp(C s |z|^2\ell^2) .
\]
先在有限翻站集合使用。虚部对应酉共轭。实部在每条可逆边两向平均，仅添 $\cosh((\operatorname{Re}z)\Delta V)-1$ 乘两端函数乘积，其绝对值由 $C|z|^2(\Delta V)^2$ 乘两端平方和控制。对范数平方作微分得上式，随后取强极限。当 $\ell\le1/2$ 时，在半径 $1/\ell$ 用 Cauchy 公式减去常数项，得到
\[
 \|e^V P_s^{[i]}e^{-V}-P_s^{[i]}\|_{2\to2}\le C_s\ell,\qquad
 \|[V,P_s^{[i]}]\|_{2\to2}\le C_s\ell .
 \tag{6}
\]
$\ell=0$ 可由同一估计把半径取任意大得到。

取 (4) 的 $V$，以 $h_n(i)\phi_i$ 作输入，第一式说明 $e^{-sK_0}\mathcal I_n\phi$ 与 $\mathcal I_n\phi_{s,l}$ 相差至多 $C_s l^{-\epsilon/2}\|\phi\|_\infty$，其中
\[
       \phi_{s,l}=P_s^{[0]}(h_l(0)\phi)/h_l(0)
\]
连续。故这些函数在 $\mathcal H_*$ 下 Cauchy，且极限给 $e^{-sK_0}$ 的对应算子 $\mathcal P_s$。由近似等距、收缩和对称性得对应算子的半群律、自伴性与保正性。强连续性只需对柱函数核对，再由 $h_n$ 的对数单站差平方和一致有界得到 $\langle\mathcal I_n\phi,K_0\mathcal I_n\phi\rangle_{\rm form}\le C_\phi$，因此 $\|(\mathcal P_s-I)\phi\|\le C_\phi\sqrt s$。省掉任一固定相对位置 $j-i$ 的翻动，证明逐字适用。

对空间跳转 $J$，先限制 $|i-j|\le l$。每一条跳转将输入读成 $h_n(j;\eta^{i,\pm})\phi_j(\eta^{i,\pm})$，除以 $h_n(i)$ 时分母也可将 $i$ 固定成同一符号。由所引同层比值，这些比值有一致的连续极限。方片边界固定宽度部分的比例趋零，故有限跳转具有对应的有界保正算子。再用 (3) 后的一致尾上盖令 $l\to\infty$，得 $\mathcal J$。用 $K=K_0+I-J$ 的有界扰动展开即给 (5)。逐项对时间单纯形积分时，可先去掉任一段长度 $<\epsilon$ 的集合，其费用由体积和一致算子范数控制，余下部分由非负自伴谱上的 $\|K_0e^{-sK_0}\|\le 1/(e s)$ 取一致 Riemann 和。级数尾由阶乘控制。$\mathcal W_s$ 即 $\mathcal P_s$ 加有界生成元扰动 $I-\mathcal J$ 的半群。由原半群和对应性质，仍为自伴保正收缩。

## 固定空间

有
\[
 \boxed{\quad \dim\{\phi:\ \mathcal W_s\phi=\phi\text{ 对所有 }s>0\}\le1.\quad}
 \tag{7}
\]
仅用每站正翻动，不要求跳转能到达所有位置。取任一非负不为零的不动向量 $v$，$A=\{v>0\}$。在固定相对位置 $k\ne0$ 处，把 $\mathcal P_s$ 所来自的第 $i+k$ 站翻动拆掉，记其余项半群为 $\mathcal Q_s$。该站翻动的非对角正算子在对应空间为
\[
 (\mathcal J_k\phi)(\eta)=r_{0k}(\eta)
          \lim_{n\to\infty}\frac{h_n(0;\eta^k)}{h_n(0;\eta)}
                         \,\phi(\eta^k).
\]
比值一致收敛，由 (4) 的逐站推论，极限上下有正界。固定翻动对 $\nu$ 的密度比有统一上界，因有限 $n$ 下由有限能及对数差界成立，取连续柱极限即可。$\mathcal J_k$ 因而有界。按有界扰动的保正展开，先减去一个足够大的常数速率，将余下的对角项也取为非负，得到
\[
 0=\langle{\bf1}_{A^c},\mathcal W_s v\rangle
 \ge e^{-Cs}\int_0^s
      \langle{\bf1}_{A^c},\mathcal Q_{s-u}\mathcal J_k\mathcal Q_u v\rangle\,du .
\]
除以 $s$ 令 $s\downarrow0$ 即得 $A$ 对每个翻动几乎处处不变。故 $A$ 对每个有限区域的其余资料可测，允许零测集。由[实幂交换 (1)](../../20261211-ising-c4-05/evolution/balance.md)和[根重权稿中 (1) 的证明](../../20261211-ising-c4-05/evolution/tilt.md)，$\nu$ 与尾平凡的 $\omega_2$ 删除根后等价。尾平凡性由该稿内外相对混合逐半径取极限，也适用于完备化。故 $A$ 有满测度。

若 $v$ 是任一实不动向量，则 $\mathcal W_s |v|\ge |v|$，由二次收缩必取等。其正负部都是不动向量，不可能同时非零。任意两非零实不动向量均不能正交，这就证明 (7)。存在性在[热浴比较](heat.md)中用真实层协方差给出。
