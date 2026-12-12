# 交面上两种慢中心的完整线性系数

[入口](ATTEMPT.md) · Lacia · atlas-69

以下只用本题三角至单边四量子的正规交面 $a+b=3c$。在正交正规管中令
$$
 x=s n,\qquad y=t n+v u,\qquad
 c=\sqrt2 s,\qquad n\cdot u=0,\quad |n|=|u|=1,\quad v>0.
$$
用[旁观公式](soft.md)的正环流和[单根超荷 (D.5)–(D.7)](../20261128-embedded-channel/work/dark-transport-source.md)的号。记 $j,l$ 为两中心平面外七个方向的指标，
$$
 \Gamma_n=\begin{pmatrix}1&0\\0&-1\end{pmatrix}\otimes I,\quad
 \Gamma_u=\begin{pmatrix}0&1\\1&0\end{pmatrix}\otimes I,\quad
 \Gamma_j=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\otimes g_j,
\qquad g_j^t=-g_j .
$$
$g_j$ 满足七维负号 Clifford 关系。称上、下八个分量为 $+,-$。在[三阶延拓 (1)](soft.md)或[同一延拓的集体识别](scalar.md)中，残余旋量到相对双矢量 $e_j\otimes e_l$ 的**裸四阶块**，其含一份慢 Clifford 的全部项为
$$
 \boxed{\begin{aligned}
  +:\ &d'_+\left(\frac{\theta_{y,+}-(t/s)\theta_{x,+}}v-
                      \frac{\theta_{x,-}}{2s}\right)^t g_j^t g_l\,\zeta_+,\\
  -:\ &d'_-\left(\frac{\theta_{y,-}-(t/s)\theta_{x,-}}v+
                      \frac{\theta_{x,+}}{2s}\right)^t g_l^t g_j\,\zeta_- .
 \end{aligned}}
\tag{1}
$$
$\zeta_\pm$ 是两个环流的残余八维旋量。集体两份通过[十六超荷](vertex.md)识别，$|d'_\pm|=|d_\pm|/(2\sqrt{2c})>0$，相位分别由该识别约定。要点是每个括号**内部的相对号与系数**。公式不含[二次检验](division.md)中的输运修正，也暂不描述不含慢 Clifford 的项。

## 短根超荷的一级压缩

采用实色括号 $[A,B]_{\mathbb R}=-i[A,B]$。取短根色平面基 $t_1,t_2$，$T$ 为 $x$ 的 Cartan 单位元，满足
$$
 [T,t_1]_{\mathbb R}=\sqrt2 t_2,\qquad
 [T,t_2]_{\mathbb R}=-\sqrt2 t_1,\qquad
 [t_1,t_2]_{\mathbb R}=\sqrt2 T .
$$
用正向环流中的正短根玻色湮灭子 $b_+=a_-$，反向 $b_-=a_+$，其中 $a_\pm=(a_1\pm i a_2)/\sqrt2$。令 $J_{rt}$ 为送 $e_t$ 到 $e_r$、送 $e_r$ 到 $-e_t$ 的实反对称矩阵，$r,t$ 此段均指 $n^\perp$ 的坐标。旋量代表为 $K_{rt}=\Gamma_r\Gamma_t/2$，满足 $[K_{rt},\Gamma_t]=\Gamma_r$。

在一次只保留同一占据的 $P$ 块时，与 $\theta_x$ 线性且可转动相对矢量的 $Q_{1,P}$ 为
$$
 \frac{i}{2s}\sum_{r<t}\Gamma_r\Gamma_t\,\theta_x\,
       (J_{rt,+}-J_{rt,-}).
\tag{2}
$$
这里 $J_{rt,\pm}$ 是该方向全部量子的矢量及旋量总生成元；标架在计算点对短根横向取平行。具体推导如下。

* 超荷中括号项以 $+\Gamma_r\Gamma_t[Z_r,Z_t]_{\mathbb R,x}\theta_x$ 进入，$r<t$，与动量项共同给上述 (D.5)。置
  $Z_r^\pm=(Z_r^1\pm i Z_r^2)/\sqrt2=(b_{\mp,r}+b^\dagger_{\pm,r})/\sqrt{2c}$。
  色括号为 $i\sqrt2(Z_r^+Z_t^--Z_r^-Z_t^+)$。保数后是
  $i(J^B_{rt,+}-J^B_{rt,-})/(2s)$，其中 $J^B_{rt,\pm}=b^\dagger_{\pm,r}b_{\pm,t}-b^\dagger_{\pm,t}b_{\pm,r}$。
* Gauss 约束为
  $\sum_i [W,X_i]_{\mathbb R}\cdot p_i=-i\theta^t\operatorname{ad}_{\mathbb R}(W)\theta/2$。
  先取 $W=t_1$，在纵向动量一级中只保留含 $\theta_x$ 的项，得 $-c\,p^{(1)}_{n,2}=-i\sqrt2\,\theta_x^t\theta^2$，另一方向相同。代回超荷，并把 $\theta_x$ 移到右边，得
  $-i\Gamma_n\sum_{A=1}^2(\theta^A\theta^{A,t})\theta_x/s$。
  取 $\psi=(\theta^1+i\theta^2)/\sqrt2$，则括号的 $\gamma,\eta$ 元为
  $\delta_{\gamma\eta}+\psi_\gamma^\dagger\psi_\eta-\psi_\eta^\dagger\psi_\gamma$。正荷在 $\Pi_-$ 上为空穴，负荷在 $\Pi_+$ 上为粒子。保数后各自反对称部分都是
  $F_{\pm,\gamma}^\dagger F_{\pm,\eta}-F_{\pm,\eta}^\dagger F_{\pm,\gamma}$，空穴换序的两次变号相消。
* 每个 $\Pi_\mp$ 上的 $28$ 个 $K_{rt}$ 是 $\mathfrak{so}(8)$ 的正交基，Frobenius 范数平方恰为二，由 Clifford 迹直接得到。故上述反对称部分是
  $\sum_{r<t}(K_{rt})_{\gamma\eta}\, J^F_{rt,\pm}$，
  $J^F_{rt,\pm}=F_\pm^\dagger K_{rt}F_\pm$。左乘 $-i\Gamma_n/s$ 恰补上 (2) 中的费米旋转，因正荷为空穴的子空间有 $\Gamma_n=-1$。这也解释了只保留玻色势不能得到完整 (2)。
* 其余项同[旁观中心证明](soft.md)。慢导数的固定快层投影给密度与连接，短根横向标架此处已取平行，两长根为真空，标量项不转动 $L_\pm$。在一次含慢色的项中，两个快色必须属于同一色根，进入 $\theta_x$ 的短根系数已由上述括号与 Gauss 项全部计入。一次正规化对占据内的 $Q_0$ 只给簇补交换，块内为零。

在同向双量子分解中，总生成元于相对 $L_\pm$ 恰为标准矢量生成元，另一项作用于集体模，不动该相对线。这由[同向分解 (6)](vertex.md)的等变性给出。

## 两腿方程中的相对号

正环流考察 $L_+$ 上从 $u$ 到 $e_j$ 的行。在短根横向平行标架内
$$
 P_{n^\perp\cap u^\perp}\,d u
   = \frac{P_{n^\perp\cap u^\perp}}v
       \left(dy-\frac ts\,dx\right).
$$
于是[旁观交换式 (3)](soft.md)中的一阶慢合成与 $Q_{1,P}M_0$ 合起来，恰将右端的 $\Gamma_j\theta_y/v$ 换为
$$
 \Gamma_j\left(\frac{\theta_y-(t/s)\theta_x}v
                 -\frac{\Gamma_u\theta_x}{2s}\right).
\tag{3}
$$
符号由左合成 $-i\Gamma_j\,du$ 与 (2) 中的 $+i\Gamma_j\Gamma_u/(2s)$ 决定。$M_0 Q_{1,T}$ 因其像仍在 $u$ 上消失，含 $\theta_x$ 的 $D$ 仅使用同向集体生成元，不能把 $Q_3$ 的相对线转出。其余的次数与交换正是[旁观推导](soft.md)中所列。

在两腿十六生成元唯一奇解中，只有新负短根生成元的相对部分能使原残余旋量通过旁观乘法，选取 $S_-^t\Gamma_j$。由 $S_-^t\Gamma_j=g_j S_+^t$ 的分块含义及 $\Gamma_u$ 换半，得 (1) 的正环流。负环流由 $L_-$ 比较，(2) 的转动反号，改选 $S_+^t\Gamma_j$，即取下半并吸收共同负号，目标交换 $j,l$。这给出第二式。

可由短根超荷平方的 $\theta_x$ 行复核 (2)。记正负短根集体快电荷为 $q_\pm$。在平行标架对固定 $\alpha$ 属 $\Pi_+$，有
$$
 \partial_s q_\alpha=\frac{q_{+,\alpha}}{2s},\qquad
 \partial_{x_j}q_\alpha=-\frac{(\Gamma_j q_-)_{\alpha}}{2s}
 \quad (j\perp n).
$$
八个横向行 $(\Gamma_j)_{\alpha\cdot}$ 给负半的正交基，所以 $Q_0^2$ 慢合成线性行是
$-i\theta_{x,+,\alpha}q_{+,\alpha}/(2s)+i\theta_{x,-}^t q_-/(2s)$，不求和 $\alpha$。由 $[J_{rt,+},q_+]=-K_{rt}q_+$ 及这些 $K_{rt}$ 的正交完备性，(2) 的反对易补上
$-i(\theta_{x,+}^t q_+-\theta_{x,+,\alpha}q_{+,\alpha})/(2s)$。正好得到[实际一级势 (D.6)](../20261128-embedded-channel/work/dark-transport-source.md)。颜色共轭补中心平面半转也把 (1) 的两个括号交换至整体相位。这次计算的 Gauss 项、超荷平方和取向由另一份只读推导单独核对。
