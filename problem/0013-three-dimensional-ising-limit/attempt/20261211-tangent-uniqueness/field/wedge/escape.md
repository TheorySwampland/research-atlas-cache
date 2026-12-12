# 单点梯度沿动量射线的任意标量相位消失

采用[带相位纵条 (1)–(3)](phase.md)、[平方根集中 (3)](critical.md)、[角频率标架 (2)](frame.md)、[角首项 (4)–(7)](shell.md)及各自候选输入，特别采用 02 [完整无原子](../../../20261211-ising-c4-02-entropy/infinite/atom.md)。对照 05 [单磁射线 (1)–(5)](../../../20261211-ising-c4-05/speed/escape.md)和[任意移动纵窗 (1)–(4)](../../../20261211-ising-c4-05/evolution/drift.md)。下文给带任意标量相位的向量积分上盖，允许相位与大动量同时选取。

## 无相干的射线

$W_r$ 可取 05 的单磁等距，也可取[迹标架](frame.md)的 $U_r$，质量测度相应取磁质量或 $d\rho_0/2$。$I\Subset(0,\infty)$ 为固定紧区间。对每个固定 $l$ 属于相应的质量二次空间，
$$
 \boxed{\qquad
       \lim_{R\to\infty}\sup_{\|a\|_{L^2(I)}\le1}
              \left\|\int_I a(s) W_{Rs} l\,ds\right\|=0 .
 \qquad}                                                            \tag{1}
$$
这是一条实际切线上的结论。特别对任一固定秩 $N$，即使允许所取的至多 $N$ 维子空间随 $R$ 改变，$W_{Rs}l$ 在其中的投影平方对 $s$ 的积分也趋于零。每个 $s$ 上的全量仍为 $\|l\|^2$。

在[回归平均的联合谱](mellin.md#联合谱)中，若 C 失败，对每个 $0<A<B<\infty$、$L<\infty$ 有
$$
 \boxed{\qquad
   \lim_{R\to\infty} R\sup_{v\in\mathbb R}
       \mu\{\, A\le |j|/R\le B,\ |\lambda-v|\le L\,\}=0 .
 \qquad}                                                            \tag{2}
$$
所以按[首项 (2)](shell.md)及[径向移动 (1)](radial.md)，该带有正的 $1/R$ 量级，其伸缩频率逃出每个定宽移动窗，却全在某个 $o(\sqrt R)$ 窗内达到首项。这一性质与[正质量自由反测 (1)](gaussian.md)不同。未从此种分散得到矛盾。

## 先取一枚径向包络

取 $H\in C_c^\infty(0,\infty)$ 在 $I$ 上恒为一。记 $w_R(s)=H(s)W_{Rs}l$，负半轴补零。下面两式中第二式的 $v_R$ 满足[带相位稿 (1)](phase.md)，也即 $v_R$ 模一、对每个固定 $t$ 有 $\sup_s|v_R(s+t/R)-v_R(s)|\to0$。帽是 $s$ 上的酉 Fourier 变换。
$$
 \begin{aligned}
    &\|\mathbf1_{|\xi|>\delta\sqrt R}\widehat w_R\|_2
                        \longrightarrow0 &&(\delta>0),\\
    &\|\mathbf1_{|\xi|\le L}\widehat{v_R w_R}\|_2
                        \longrightarrow0 &&(L<\infty).
 \end{aligned}                                                      \tag{3}
$$

具体采用 05 单磁射线稿 (4)–(5) 的取回方法。在 $b,k,m$ 处取输入
$\psi=\sqrt b\,\chi(k)H(b)l(m)$，$\chi$ 单位二次范数、支在 $|k|\le d$，$d$ 小且先固定。不同质量槽里的共同 Fourier 常数按等距吸收。对 $J_\epsilon\psi$ 作真面位置 Fourier 变换，把 $n=Rs$ 换元，乘 Jacobian 平方根。所得向量与
$$
                      \chi(k)H(s)W_{(Rs,k)}l
$$
在 $ds\,dk$ 的二次误差趋零。确实动量标架前的质量系数为
$\sqrt{Rb/E}\,H(b)l(m)$，$E=\sqrt{R^2s^2+k^2+m^2}$，$b=(E+Rs)/(2R)$，$db/ds=Rb/E$。先在有限质量带用紧段上换元，再用等距去掉质量截断。对迹槽用 $J_\ell$ 的规范，和[标架 (2)](frame.md)相同，$d\rho_0$ 与 $d\rho_0/2$ 的常数按输入归一。

再将 $W_{(Rs,k)}$ 换成 $W_{Rs}$，误差按先 $R\to\infty$ 再 $d\to0$ 消失。对磁波可直接引用 05 单磁射线稿 (5)。对迹波也可照 05 [角标架 (7)–(9)](../../../20261211-ising-c4-05/boost/spin.md)作。具体地，在固定 $d$ 时，先将上述二次向量按 $n$ 作宽度一的光滑卷积，误差趋零，因为在逆变换侧 $x$ 集中于零。平滑后 $n$ 导数范数有一致上盖。故将 $n$ 换成 $\sqrt{n^2-k^2}$，Jacobian 有共同界，距离 $O(R^{-1})$，误差仍趋零。此时半径精确为 $n$，包络的改变可略，方向差为 $O(d/R)$。按[标架 (2)](frame.md)的角频率紧性，先把 $|j|$ 限于 $KR$，再令 $d$ 小，可把转动也移去。上述替换都先在无相位的向量上作，最后只将剩余误差乘同一模一的 $v_R(s)$，没有对 $v_R$ 求导。

对无相位向量，$\xi$ 的绝对值对应 $R|x|$，故由 05 [平方根集中 (1)](../../../20261211-ising-c4-05/evolution/critical.md)得 (3) 首行。对乘相位后的向量，$v_R(s)$ 由[带相位稿](phase.md)的 $V_\epsilon$ 在梯度后精确产生。对 $|\xi|\le L$ 的投影即读 $|x|\le L/R$，(2) 型上盖在无原子前提下为零。两次换回射线均容许先取固定 $d$，因为 $\xi$ 投影不增加误差。这证明 (3)。

## 撤掉相位限制

第二式推出
$$
               \left\|\int v_R(s) w_R(s)\,ds\right\|\to0 .
                                                                    \tag{4}
$$
确实 $\widehat{v_R w_R}$ 在全部实轴上有共同的一阶导数上盖，因为支撑固定且 $w_R$ 有界。故一段上的二次收敛给中心点收敛。

现取任一可测 $|z_R|\le1$，取宽度 $R^{-1/2}$ 的光滑紧支概率核 $\eta_R$，记 $\widetilde z_R=\eta_R*z_R$。在
$\int z_R w_R$ 中作此替换，误差趋零。把卷积移到 $w_R$ 上，(3) 首行给卷积前后的二次差趋零，因乘子为在零处等于一的固定连续函数作用于 $\xi/\sqrt R$。再用固定紧支上的一次范数即可。

$\widetilde z_R$ 模至多一，Lipschitz 常数至多 $C\sqrt R$。其实部 $h_R$ 可写为
$$
        \tfrac12\left[e^{i\arccos h_R}+e^{-i\arccos h_R}\right].
$$
$\arccos$ 在闭区间上为半阶 Hölder，故两相位均满足 (3) 的小位移条件。虚部同理。由 (4) 得任意有界乘子的统一消失。最后对 (1) 中的 $a$，模不超过 $K$ 的部分按刚才的结论，剩下部分一次范数至多 $1/K$。用 $\|W_{Rs}l\|=\|l\|$，先 $R\to\infty$ 再 $K\to\infty$ 即得 (1)。正交投影版逐取单位正交基再用对偶即可。

## 高角余项的算子范数

记 $P_R=\sum_{A\le |j|/R\le B}\Pi_j$。则
$$
   \lim_{R\to\infty}
      \int d\pi(X)\ \sup_{\|a\|_{L^2(I)}\le1}
          \left\|\int_I a(s)P_R D_X(Rs)\,ds\right\|^2=0 .           \tag{5}
$$
按[首项稿 (5)](shell.md)将 $P_R D_X(Rs)$ 拆成各枚质量窗 $h_T$ 的像。对每个固定 $T$，去掉 $P_R$ 只扩大 (5) 中的算子范数，逐切线用 (1)。由首项稿 (4) 次式的可积上盖，有限和可直接支配收敛。算子范数不超过 Hilbert–Schmidt 范数，故两头由该稿 (7) 在截断后统一去掉。可测性用 $L^2(I)$ 的可数稠密测试和该稿的 Gram 配对。

在 (5) 取 $I=[1,2]$，$a(s)=s^{-1/2-iv}$，二次范数至多一。按联合谱表示，先固定 $v$ 再积分所得平方范数等于
$$
    R\int_{A\le|j|/R\le B}
                  \left|\int_1^2 s^{i(\lambda-v)}ds\right|^2
                                                  d\mu(j,\lambda).
$$
内积分在 $|\lambda-v|\le1$ 的模有固定正下盖。由 (5) 先取 $L=1$，有限覆盖得任意固定 $L$ 的 (2)。同理可用对角选取允许 $L$ 充分慢地发散，未得到幂次速度。
