# 类空能量转移的整面估计

采用 [08 实时间应力 (1)–(4)](../../20261211-ising-c4-08-even-spectrum/operator.md)、[平移谱的输出表示](../global/angle.md#内部表示)及[真实应力的三种偏振](../../20261211-ising-c4-08-even-spectrum/average.md)。以下在不变概率的直积分中工作。第一节是把局域探测器常用的 Buchholz 型估计写成允许应力无界的形式，参照[探测器文献](https://arxiv.org/abs/1211.3393)的物理对象，证明直接给出。本页不假设质量隙。

## 能带版

令 $u$ 为未来单位类时向量，$P$ 为物理总动量，$E_L=\mathbf1_{P\cdot u\le L}$。取 $A=T(f)$，时空 Schwartz 测试的 Fourier 紧支，能动量转移全满足 $p\cdot u\le-\gamma<0$。任意一个非零类空转移的小邻域都允许如此选择 $u$。写 $A(\mathbf x)$ 为空间平移。则
$$
                  \int_{\mathbb R^2}\|A(\mathbf x)\psi\|^2d^2x
                              \le C_L\|\psi\|^2
                       \qquad(\psi=E_L\psi).                         \tag{1}
$$
常数在上述共同支撑、共同 $\gamma$ 和有界 Schwartz 测试族中一致。

确实，有限 $P\cdot u$ 带在实验室也是有界能带。$A(\mathbf x)$ 在这些带上有界，且送入 $E_{L-\gamma}$，$A^*$ 至多将能带增至另一固定高度。对每个固定 $L,N$，
$$
 \|E_L[A(\mathbf x),A(\mathbf y)^*]E_L\|
                      \le C_{L,N}(1+|\mathbf x-\mathbf y|)^{-N}.     \tag{2}
$$
先用平移将一端移到零。把两个测试分别截在以其中心为心、半径为间距小固定倍的时空球中。两截断的交换子因类空分离为零。每个余项以相应中心为原点测得的有限 Schwartz 半范数有任意幂上盖，故由两次 [08 能量 (1)](../../20261211-ising-c4-08-even-spectrum/operator.md)得 (2)。外部和两个测试之间的空间平移与能量权对易，故不随间距另付损失。

对 $\|\psi\|=1$ 和有界空间区域 $I$，置 $D_I=\int_I A(\mathbf x)^*A(\mathbf x)d^2x$。在有限能带上该式为强积分。若 (1) 对 $L-\gamma$ 已成立，交换中间两因子并用 (2) 和卷积不等式，得到
$$
 \begin{aligned}
 \langle\psi,D_I\psi\rangle^2
  &\le \|D_I\psi\|^2\\
  &\le C_L'\int_I\|A(\mathbf x)\psi\|^2\,d^2x
      +\int_{I^2}\|A(\mathbf x)A(\mathbf y)\psi\|^2\,d^2x\,d^2y\\
  &\le (C_L'+C_{L-\gamma})\langle\psi,D_I\psi\rangle .
 \end{aligned}
$$
第二行中的后项由 Cauchy 交换 $\mathbf x,\mathbf y$ 后相同。$L<\gamma$ 时 $A E_L=0$，故有限次归纳和耗尽得 (1)。

## 固定空间动量的含义

取普通 Fourier 约定 $e^{-i\mathbf k\cdot\mathbf x}$，有有界算子
$$
         \mathscr B:E_L\mathcal H\to L^2(d^2x;\mathcal H),
                  \qquad (\mathscr B\psi)(\mathbf x)=
                         A U(-\mathbf x)\psi .
$$
谱乘法 $\mathbf P$ 在 $\mathscr B$ 后变成 $\mathbf x$ 变量的 Fourier 动量，正负号按平移约定取。故归一 Fourier 后 $\mathscr B$ 可逐空间动量分解为
$$
 B(\mathbf k):\mathcal H_{\mathbf k,L}\longrightarrow \mathcal H,
                  \qquad \operatorname*{ess\,sup}_{\mathbf k}
                            \|B(\mathbf k)\|\le C_L^{1/2}.           \tag{3}
$$
这里只需在应力输入上分解，其正质量部分有 $d^2\mathbf k\,dm/(2E_m)$ 的共同测度，常数移入偏振归一即可。用可数稠密族在谱片上的估计也能逐点得 (3)。输出特意不固定其空间动量，只取整个输出 Hilbert 范数。

## 应用于软谱边缘

采用[软界](soft.md)的正质量输出紧片，$r\ne0$ 紧片。以普通实验室空间动量 $\mathbf k$ 及输出 $p$ 为坐标，$k^0=(|\mathbf k|^2-q^2)^{1/2}$，$q$ 很小。奇异的谱项来自中间动量 $K_m=(E_m,\mathbf k)$。转移 $p-K_m$ 处在固定类空紧集内，先在该集作有限光滑分割。每块可取 $T_2(f)$ 等于原 $T_2(0)$ 在该转移块的核，精确含义是取 $\widehat f$ 在该块为一，且支于稍大的同类开集。对 $0<m<\delta$，由[两指标相消](soft.md#横向两指标消去分母)及 (3)，这一段尚未在 $\mathbf k$ 积分的 Cauchy 项满足
$$
        \int_{\mathbf k\in K}\|\Psi_{q,\delta}(\mathbf k)\|^2 d^2k
                                                  \le C_K\delta .  \tag{4}
$$
$K$ 为固定离零紧集，输出取紧带。具体做法是对 $p$ 展开绝对可和的 Fourier 级数，每项先把 $e$ 的时间和空间分量移到输入极化，乘以谱分母的倒数。经 (3) 后再作有界输出乘法。输入范数是 $O(\sqrt\delta)$，系数按固定次数 $p$ 导数估计一致可和。该做法与[软界](soft.md)相同，但此处在 $\mathbf k$ 上得到二次可积密度。它未单独控制一枚指定输出质量或一枚指定 $\mathbf k$ 的细节。

## 尚缺的小量

若 (3) 的固定 $\mathbf k$ 算子在三应力输入的 $m\downarrow0$ 处有严格小的范数，例如其限制紧，支配收敛可把 (4) 改成 $o(\delta)$。单有[物理零壳消失](../massless/README.md)只给输入投影强趋零，并不保证该算子范数断言。下一步见[细管检验](tube.md)。
