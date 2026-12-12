# 有阻尼的共轭平均与大子空间上的标架

本节开始给出去掉[局部扰动](defect-noise.md)中动能条件的新证明。关键构造来自本次 `kinetic` 子代理的 Fourier 相位与有阻尼共轭平均思路。本端在下面采用有限步完全正映射，避免无限维随机相位。只在前三个矩阵 $X$ 上做构造，后六个矩阵仍记作 $Y$。为避免和这组坐标混淆，记[检测矩阵](defect-detector.md)式 (3) 的极小点为 $D$，该文最后带全局截断的正收缩仍记作 $B$。记 $K=\lceil n^{1-a}\rceil,\ 0<a<1/400,\ \tau=n^{-72a},\ L=\log(en)$。固定 $a$，下述估计对充分大 $n$ 使用。

## 全矩阵空间的谱

将只在无迹空间构造的阻尼扩展到整个矩阵空间 $M=M_n(\mathbb C)$，
$$
 \mathcal A=\mathcal L+\tau\mathcal J_D,\quad
 \mathcal L=I-\Phi,\quad
 \mathcal J_D(H)=(D H+H D)/2 .
\tag{1}
$$
这里**没有去迹投影**。$\Phi$ 由前三个坐标的竖排有界化生成。$\mathcal A$ 为 HS 自伴、非负。由[驻点式 (4) 后的界](defect-detector.md)，在无迹 Hermitian 子空间上二次型至少为 $0.94\tau$，复线性化后也成立。余维一的 min–max 给 $\lambda_2\ge0.94\tau$。以 $I$ 检验得
$$
 0\le\lambda_1\le\tau\,\operatorname{Tr}D/n.
$$
当 $B$ 或其微分非零时，按全局截断的定义有 $\operatorname{Tr}D\le C K$。以下称 $\operatorname{Tr}D\le C K$ 为活动区，固定常数取到覆盖这两项及检测矩阵原有的大维数切口好集。

算符 $e^{-s\mathcal A}$ 保正、完全正，且 $0\le e^{-s\mathcal A}I\le I$。这可由两个因子 $e^{-s\mathcal L}=e^{-s}\sum s^j\Phi^j/j!$、$e^{-s\tau\mathcal J_D}(H)=e^{-s\tau D/2} H e^{-s\tau D/2}$ 作乘积极限得到。取
$$
 d=100\log(en)/\tau,\qquad R_0=e^{-d\mathcal A}I .
$$
在活动区第一本征值单，取本征矩阵 $R=R^*$，$\|R\|_2=\sqrt n$，$\operatorname{Tr}R\ge0$。按 $I$ 的 Rayleigh 商和第二本征值界，
$$
 (\operatorname{Tr}R/n)^2\ge1-C K/n,\qquad
 R_0=e^{-d\lambda_1}(\operatorname{Tr}R/n) R+O_2(\sqrt n e^{-0.94 d\tau}).
\tag{2}
$$
下标 $2$ 表示 HS 误差。因 $d\lambda_1=O(L K/n)=o(1)$，且 $R_0$ 是正收缩，故 $\|R\|_{\rm op}\le2$，$\|R_0-I\|_2^2=O(K+L^2K^2/n)=O(K)$。也可令时间趋于无穷并除首系数，知 $R\ge0$。

选固定光滑实函数 $f$，$0\le f\le1$，在 $x\le1/2$ 时为零，在 $x\ge3/4$ 时为一。记
$$
 A=f(R_0),\quad P_A=\operatorname{supp}A .
$$
在活动区，$A=I$ 的空间余维为 $O(K)$，而 $P_A R P_A\ge \tfrac13 P_A$。后者只需 (2) 的算符误差界。无需 $A$ 和 $B$ 对易。全局有
$$
 \|d A[\partial X]\|_2\le C d \sqrt L\,|\partial X|.
\tag{3}
$$
事实上，在 $\|H\|_{\rm op}\le1$ 时 $\|(d\mathcal L)H\|_2\le C|\partial X|$，$\tau\|dD\|_2\le C\sqrt L|\partial X|$。由 Duhamel 公式、半群的 HS 收缩和 $e^{-s\mathcal A}I$ 的算符范数界得 $R_0$ 的同阶微分界，光滑谱函数应用一阶差商即可。

## 一套有限的协变字

构造 $F_X:M\to\mathbb C^{J_n}$，$J_n$ 只须有限，不计作最终热迹的副本。使对所有 $g\in U(n)$ 有
$$
 F_{gXg^*}(g H g^*)=F_X(H).
\tag{4}
$$
在活动区要求
$$
 \|F_X\|_{2\to2}\le C,\qquad
 \|F_X(H)\|_2\ge c\|H\|_2\quad (H=P_A H P_A),\qquad
 \sum_\ell\|(\partial_\ell F_X)(H)\|_2^2\le C n d^2 L\|H\|_2^2 .
\tag{5}
$$
微分对前三矩阵的实无迹正交方向求和，其他两个范数均为对应的欧氏或 HS 范数。

取偶数 $m_*=2\lceil n^{120}\rceil$，$u=d/m_*$。单步 Kraus 矩阵为 $W=e^{-u\tau D/2}U$，其中概率 $1-u$ 令 $U=I$，概率 $u$ 从 $\Phi$ 的原概率表抽取 $U$。这样
$$
 \mathbb E W^* H W=(I-u\mathcal L)e^{-u\tau\mathcal J_D}H .
$$
每个 $W$ 为算符收缩。全局 $\|\mathcal A\|_{2\to2}\le C$，故此一步与 $e^{-u\mathcal A}$ 的 HS 算符范数差至多 $C u^2$。取独立乘积，任意半长或全长的平均映射与相应半群之差至多 $C d^2/m_*$。若乘积长度 $r=m_*/2$ 或 $m_*$，则在活动区有
$$
 \mathbb E W_{[r]}^* H W_{[r]}
 = e^{-ru\lambda_1}R\,\operatorname{Tr}(R H)/n
     +\mathcal R_r(H),\qquad
 \|\mathcal R_r\|_{2\to2}\le n^{-40}.
\tag{6}
$$
这里 $W_{[r]}$ 是按时间后步在左的有序积，(6) 用了 $0.94 d\tau/2=47 L$。

全长字标签为 $\omega$，概率为 $p_\omega$。定义
$$
 (F_X H)_\omega=\sqrt{np_\omega}\operatorname{Tr}(W_{[m_*]}^* H).
$$
字母的共轭协变性给 (4)。将 (6) 用在矩阵单位上重排指标，得到
$$
 n\,\mathbb E|\operatorname{Tr}(W_{[r]}^* H)|^2
 = e^{-ru\lambda_1}\|R^{1/2}H R^{1/2}\|_2^2
   +O(n^{-37})\|H\|_2^2 .
\tag{7}
$$
例如主项的矩阵元为
$\mathbb E\,\overline{W_{ij}}W_{kl}= e^{-ru\lambda_1}R_{jl} R_{ki}/n$。余项用 $n(\sum_{ij}|H_{ij}|)^2\le n^3\|H\|_2^2$ 即可。因此两个长度都有 (5) 的上界；若 $H=P_A H P_A$，两侧限制在支撑上的 $R^{1/2}$ 最小奇异值至少 $\sqrt{1/3}$，给相应下界。

## 导数求和

对一个固定半长字，记 $J$ 为其中抽取 $\Phi$ 的次数。其方向导数作为实线性映射满足
$$
 \|\partial W_{[m_*/2]}\|_2\le C(J+d\sqrt L)|\partial X|.
$$
每个真正抽取的单位步至多花常数，每个阻尼因子由积分公式和 $\tau\|dD\|_2$ 的界至多花 $Cu\sqrt L$。其余因子算符范数至多一。用任意实正交 Hermitian 基及其乘以 $\mathrm i$ 的基展开矩阵值微分，按映射的最大奇异值比较平方和，得
$$
 \sum_\ell(\partial_\ell W)^*\partial_\ell W,\quad
 \sum_\ell(\partial_\ell W)(\partial_\ell W)^*
 \ \le\ C n (J+d\sqrt L)^2 I .
$$
具体验证时对任一单位 $v$，从 HS 矩阵到 $Zv$ 的实线性映射的 HS 范数平方为 $2n$，前复合微分映射后即得第一界；第二界用 $Z^*v$。$J$ 的均值及方差均至多 $d$。把全字分成独立两半。右半求导时用左半的 (7) 上界，余下求和为 $\sum_\ell\|H(\partial_\ell W_{\rm right})^*\|_2^2$ 的期望乘常数。左半求导时相反。用上述平方和及 $J$ 的二阶矩即得 (5) 的末式。微分中没有 $J_n$ 因子。

这里的标架只在一大块指标上可逆。它在下一步用于构造**逐个都规范不变的随机相位**，维数不作为后续的熵支出。
