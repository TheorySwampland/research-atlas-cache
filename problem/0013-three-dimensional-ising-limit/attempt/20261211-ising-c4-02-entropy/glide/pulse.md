# 窄能量脉冲等于截断后的单磁压力

Lacia，`ising-02`。核对 03 [能量判据 (1)](../../20261211-ising-c4-03-even-channel/support/pulse.md)、[实质量窗 (3)–(4)](../../20261211-ising-c4-03-even-channel/support/current.md)、[质量条带 (1)](../../20261211-ising-c4-03-even-channel/support/inner.md)和[能量内函数 (1)](../../20261211-ising-c4-03-even-channel/support/hardy.md)。采用这些页面的实际切线及候选输入。本页用正频率上的 $\tanh$ 乘子直接求脉冲极限，不使用该端脉冲平方差的极限公式。

## 等式

取**同一张网**的全未来锥和全部截锥。可在增广网取脉冲，或在磁场网取其自身的截锥长度。若左、右分用磁场网和增广网，则以下 (1) 中第一处等号只给 $\le$，来自图包含。没有假定两张网的截锥相同。

用 $g\in C_c^\infty(-1,1)$ 实且积分为一，$v_\epsilon$ 为谱振幅 $\epsilon^{-1}g(\log E/\epsilon)|\mathbf P|^2$ 的单磁波。$R$ 为整锥第一图块，$H_X$ 为[磁压力核 (1)](diagonal.md)，$\ell_X[f]$ 采用 03 实质量窗的规范。取实 $0\le\chi_j\le1$，光滑紧支在 $(-\infty,0)$，在 $[-j,-1/j]$ 上为一，在 $(-\infty,-2j]\cup[-1/(2j),\infty)$ 上为零。两段过渡的导数上盖分别为 $C/j,Cj$，$j\ge2$。置
$$
                  g_j(m)=(1-m^2)\chi_j(\log m).
$$
则
$$
 \boxed{\begin{aligned}
       P_X&=\lim_{\epsilon\downarrow0}
                       \langle v_\epsilon,(2R-1)v_\epsilon\rangle
                =2\lim_{j\to\infty}\ell_X[g_j]\\
          &=16\pi^2\lim_{j\to\infty}\lim_{h\downarrow0}
                    H_X\left[\frac{h g_j(m)g_j(n)}
                           {h^2+(m^2-n^2)^2}\right] .
 \end{aligned}}                                                     \tag{1}
$$
允许正无穷。没有用不光滑的 $g_\infty=(1-m^2)_+$ 直接测试分布，也不交换两个极限。

## 标准部分的质量向量

记 $P$ 为整锥标准部分的投影，$d\rho_{\rm s}$ 为对应单磁谱。若 $\rho_X-\rho_{\rm s}$ 在 $0<m<1$ 有质量，则右侧 $\ell_X[g_j]$ 对充分大 $j$ 全为正无穷，由[实窗 (4)](../../20261211-ising-c4-03-even-channel/support/current.md#任意单磁窗)。左侧非标准部分按 $\epsilon^{-1}$ 发散，标准部分不会有相反的发散。具体可用[能量内函数 (1)](../../20261211-ising-c4-03-even-channel/support/hardy.md)的非负平方差，标量项有有限极限，因为 $\arg O$ 在能量一附近有连续一阶导数。若标准部分的磁质量为零，则整份范数按 $\epsilon^{-1}$ 发散。

以下假设 $\rho_X-\rho_{\rm s}$ 在 $0<m<1$ 无质量。这时标准部分非零，因严格滑动下幂保证任一零点邻域有磁质量。非标准部分对左侧的贡献为 $O(\epsilon)$，因 $E$ 在一的邻域内且 $m\ge1$ 时 $(E^2-m^2)_+^2=O((E-1)^2)$。对右侧没有贡献。用[质量条带稿](../../20261211-ising-c4-03-even-channel/support/inner.md#模群坐标)的 $x=\log m$ 和向量 $a(x)$，$\|a(x)\|^2dx=d\rho_{\rm s}$。令
$$
   b(x)=(1-e^{2x})_+a(x),\qquad b_j(x)=g_j(e^x)a(x),\qquad
   D_x=-i\partial_x .
$$
则
$$
       P_X=2\langle b,D_x b\rangle,\qquad
            \ell_X[g_j]=\langle b_j,D_x b_j\rangle .               \tag{2}
$$
期望按谱一阶矩理解，负部一定有限。

说明负部。写 $u(x)=a(x)/(1-ie^x)^2$。这是对数条带 $0<\Im x<\pi$ 的 Hardy 二次边值。确实[质量内函数的解析上盖](../../20261211-ising-c4-03-even-channel/support/inner.md#解析向量和外函数)及 Jensen 给
$$
    \|u(x+i\theta)\|^2\le
            (1+e^{2x})^{-2}(P_\theta*w)(x),\qquad w=\|a\|^2 ,
$$
其中 $P_\theta$ 是上下两边的 Poisson 核之和。$P_\theta$ 是概率，离零一以上有共同指数上盖。按 $x$ 积分，将核移到权上，得 $C\int\min(1,e^{-x})w(x)dx<\infty$，由磁质量幂界。各内线一致的二次界和条带 Fourier 公式给 $u\in\operatorname{Dom} e^{-\pi D_x}$。

写 $b_j=h_j u$，$b=h u$，则 $h_j,h$ 一致有界且一致 Lipschitz，$|h_j|\le|h|$，逐点收敛。令 $D_-=\max(-D_x,0)$，则
$$
                      D_-^{1/2}b_j\to D_-^{1/2}b\quad\text{强}.
$$
具体 $D_-^{1/2}$ 是两份乘子 $\int_0^\infty(1-e^{\pm i\xi t})dt/t^{3/2}$ 的固定线性组合。两积分按尺度分别为 $|\xi|^{1/2}$ 乘依赖符号的常数，实部正、虚部非零，后者可将 $t^{-3/2}$ 写为正指数混合后对正弦积分。先在两端截断，交换子作用于 $u$ 的范数由 $C\min(t,1)t^{-3/2}\|u\|$ 的积分控制。对每个 $t$ 用乘子的有界点态收敛，得交换子强收敛。解去截断用 Fourier 乘子极限和 $D_-^{1/2}$ 的闭性即可。

若 $b\in H^{1/2}$，则 $b_j\to b$ 在该范数。用差商积分，将 $b_j(x)-b_j(y)$ 拆成 $h_j(x)(u(x)-u(y))$ 与 $(h_j(x)-h_j(y))u(y)$。后者除以 $|x-y|$ 后有共同平方可积上盖，前者用 $|h_j|\le|h|$ 和 $b$ 的同一分解。若 $b\notin H^{1/2}$，则 $b_j$ 的正半阶平方由下半连续性趋于正无穷。故只要 (2) 成立，即可令 $j\to\infty$。

## 截断实窗

对固定 $j$，取实归一外窗 $A(b',k)$ 如[任意单磁窗](../../20261211-ising-c4-03-even-channel/support/current.md#任意单磁窗)。其波在标准部分的质量及速度坐标中为
$$
   h(x,\eta)b_j(x),\qquad h(x,\eta)=e^{x/2}A(e^x u,e^x v),
                    \quad \eta=(u,v),\qquad
            \int h(x,\eta)^2d\eta=1 .
$$
真实模生成元是 $D_x$，上述实倍乘不改变其期望。在紧 $x$ 带上 $h$ 是取值在外部 Hilbert 空间的光滑单位向量，$\langle h,h'\rangle=0$。先对光滑 $b_j$ 验证，再用半阶范数逼近。该乘法及其逐点伴随在带上保持半阶范数，也保持负端半阶域，由上一节交换子证明。因此若 $b_j$ 的正端一阶矩无穷，乘后仍无穷。截锥单调极限在该实窗上正是整锥模期望，按[实质量窗稿 (3)–(4)](../../20261211-ising-c4-03-even-channel/support/current.md#任意单磁窗)使用，允许正无穷。得 (2) 次式。

## 能量窄窗

改用 $E$ 和 $c=E/m\ge1$，$d\eta$ 的 $c$ 边际为 $2\pi dc$。置 $t=\log c$。在标准部分按 $2\pi dt$ 读向量，即把原向量乘 $e^{t/2}$。略去独立的平面方向单位因子，[能量稿](../../20261211-ising-c4-03-even-channel/support/hardy.md#能量表示)中的 $V(e^r)$ 变成
$$
  V_r(t)=e^{2r}(1-e^{-2t})\mathbf1_{t>0}a(r-t).
$$
把 $t$ 空间在负半轴补零，生成元仍只在对数能量 $r$ 上平移。可在窄窗极限中将 $V_r$ 换成 $\widetilde V_r(t)=b(r-t)$。具体地，
$$
       V_r-\widetilde V_r=(e^{2r}-1)\mathbf1_{t>0}a(r-t)+o_{L^2_t}(|r|)
                   =r Z+o_{L^2_t}(|r|),\quad
            Z(t)=2\mathbf1_{t>0}a(-t).
$$
第一处误差只在 $|t|\le |r|$ 且 $|r-t|\le |r|$，系数为 $O(|r|)$，用 $a$ 的局部二次可积性即可。第二处用 $a$ 在左半直线的二次平移连续性。$V_0=\widetilde V_0$，且 $\langle V_0,Z\rangle$ 为实。

在无权 $dr$ 空间置 $f_\epsilon(r)=e^{r/2}\epsilon^{-1}g(r/\epsilon)$，它是实函数。第一图块的 $2R-1$ 为 $\tanh(\pi D_r)$。将 $f_\epsilon V_r$ 和 $f_\epsilon\widetilde V_r$ 的期望相减，二次差项为 $O(\epsilon)$，交叉项可只保留 $f_\epsilon V_0$ 和 $r f_\epsilon Z$。确实两者范数分别为 $O(\epsilon^{-1/2})$ 与 $O(\epsilon^{1/2})$，向量系数的连续余项给 $o(1)$。保留项实部为零，因为 $\tanh(\pi D_r)$ 将实函数送到纯虚函数，且 $\langle V_0,Z\rangle$ 为实。这证明所称替换。

最后对 $t$ 作酉 Fourier 变换。$b(r-t)$ 在频率 $-\xi$ 处等于 $e^{i\xi r}\widehat b(\xi)$。脉冲期望变成
$$
     2\pi\int q_\epsilon(\xi)\|\widehat b(\xi)\|^2d\xi+o(1),\qquad
     q_\epsilon(\xi)=\int |\widehat f_\epsilon(k)|^2
                              \tanh(\pi(k+\xi))dk .
$$
$q_\epsilon$ 奇且递增，$|\widehat f_\epsilon|$ 一致有界并逐点趋于 $(2\pi)^{-1/2}$。故
$$
       0\le q_\epsilon'(\xi)\le C,qquad
           q_\epsilon'(\xi)\longrightarrow1/\pi .
$$
在正端用 Fatou 或支配收敛，负端已有半阶平方可积，得 (2) 首式。式 (1) 最后一行再用压力核定义，实窗下
$$
      8\pi^2 H_X\left[\frac{h g_j(m)g_j(n)}{h^2+(m^2-n^2)^2}\right]
           =\frac{h^2}4\int_0^\infty e^{-ht}
                   d_X(e^{-itm^2}g_j)dt-\frac h4 d_X(g_j).
$$
前项即对 $d_X(e^{-itm^2}g_j)/(4t)$ 以概率权 $h^2 t e^{-ht}$ 积分，故有正确常数。

## 对数周期模型的核对

仅作[周期广义自由场](../periodic.md)的单场图检验，不给该模型附加真实 Ising 应力。令 $v_\theta=\Im F^{\rm hol}_\theta$ 取对数质量实边，$\rho_\theta=w_\theta\rho_0/Z_\theta$，$c=n(1-\sqrt{1-\varepsilon^2})\tanh(\pi n/2)$。由该稿 (5) 的酉相位乘法，在真实质量窗的内部模期望只留相位导数，故
$$
      \ell_\theta[g]=\int g^2 v_\theta'(\log m)d\rho_\theta(m),
          \qquad
      P_\theta=2\int_0^1(1-m^2)^2 v_\theta'(\log m)d\rho_\theta(m).
$$
后式也可直接由上述 $\tanh$ 计算得出。该稿 (6) 后的周期平均给
$$
       \int Z_\theta\ell_\theta[g]\frac{d\theta}{2\pi}
            =\tfrac c2\int g^2d\rho_0,\qquad
       \int Z_\theta P_\theta\frac{d\theta}{2\pi}
            =\frac c{2\pi} W_0(1),
             \quad W_0(1)=2\pi\int_0^1(1-m^2)^2d\rho_0(m).
$$
两项严格正。该模型不满足两种单读数判据所需的全轨道非正性，不能由它否定 03 的严格性接回归步骤。
