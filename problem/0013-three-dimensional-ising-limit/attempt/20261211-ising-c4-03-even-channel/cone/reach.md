# 两楔制备代价给出纵向尺度

ising-max-03，Lacia。对题定实际切线列。采用本端[半侧测量](side.md)的超积与应力从属条件，t16w [慢窗 (1)–(3)][slow]、[两端 (1)–(4)][ends]、[光滑输出 (2)–(3)][smooth]（Git blob `64a785d5de4f`、`8974f562156e`、`f1e0d1873724`），08 [抛物线与一般剖面 (1)–(2)][profile]（`7678f3853717`）与 02 [应力真空谱 (3) 前][ward]（`49d4cf4c64b1`），保留各自的候选前件。下文用 $2du\,dv-dy^2$，$a,b$ 为 $u,v$ 方向的正动量，$D=(a+b)/\sqrt2$。这是定量的版本，允许制备算子范数发散。

## 纵位零点

取 $N_i\to_\omega\infty$，$z=[z_i]$ 在物理能量谱紧超积 $\mathcal L$，$z_i$ 一致有界。设有两份原网算子
$$
   A_{+,i}\in\mathcal M_i\{u<0,\ v>-l_i\},\qquad
   A_{-,i}\in\mathcal M_i\{u>0,\ v< l_i\},
$$
其中 $0\le l_i=o_\omega(N_i)$，满足
$$
     \|A_{\pm,i}\Omega_i-z_i\|=o_\omega(1),\qquad
                       \|A_{\pm,i}\|=o_\omega(N_i^{3/2}).          \tag{1}
$$
在**任给的移动横中心** $y_i$ 用两端稿读 $\xi=v/N_i,\ x=y-y_i$ 的位置测量 $\widetilde\rho$。无需 $z$ 在该中心的二阶矩紧。则
$$
       \boxed{\qquad
          \widetilde\rho(\{\xi\ne0\})z=0 ,
                      \quad \xi\in[-\infty,+\infty].
                    \qquad}                                       \tag{2}
$$
只用负楔代表即给 $\xi>0$ 的消去，反之亦然。总质量只读 $x$ 有限部分。变动横平移保持能量带，且不改变两份楔。

先取 $g\in C_c^\infty(\mathbb R)$，$h$ 光滑、在 $\xi<c$ 为零且充分大处恒定，$c>0$。对 $L\ge1$ 取 $\gamma$ 截断如[半侧测量 (2) 后](side.md)。先在普通时间按 $\chi\in C_c^\infty((-1,0))$ 磨光，测试
$$
   T_{i,L}=\int\chi(t)e^{itD_i}
     T_{vv,i}\big(\delta_0(u)h(v/N_i)\gamma(v/(L N_i))g(y-y_i)\big)
                           e^{-itD_i}dt .
$$
在充分大的指标上这个紧支实应力测试从属于负楔代表的对易代数，允许 $L$ 变化。复核真空端的幂。按应力真空谱，振幅有 $C b^2$ 上盖，对应三份标签均有 $\rho_j([0,m])\le C m$。写 $N=N_i$。纵窗变换在 $b>0$ 满足
$$
     |\widehat{h(\cdot/N)\gamma(\cdot/(LN))}(b)|
                                  \le C_j b^{-1}(1+N b)^{-j}.
$$
对导数分部即可，对 $L$ 一致。由 $2ab=M^2+k^2$，
$\int (1+a)^{-4}dk\,d\rho_j(M)\le C b$，先积 $k$ 再分 $M/\sqrt b$ 二幂段。普通时间磨光供给 $(1+a)^{-4}$。故有
$$
     \boxed{\qquad
     \|T_{i,L}\Omega_i\|^2\le C\int_0^\infty
             b^4 b^{-2}(1+N b)^{-4}\,b\,\frac{db}{b}
                         \le C' N^{-3} .
                  \qquad}                                         \tag{3}
$$
这里 $g$ 是**固定宽度**的横窗，未令宽度随 $N$ 增长。使用 $\|\widehat g\|_\infty$ 即可。无真空或非真空零壳的额外项。

取任意共同有界能量测试列 $w_i$。光滑输出稿给 $\sup_{i,L}\|T_{i,L}^* w_i\|<\infty$，如半侧测量稿用两端稿 (3) 处理 $L\to\infty$。于是
$$
    \langle T_{i,L}^* w_i,z_i\rangle
           =\langle w_i,A_{-,i}T_{i,L}\Omega_i\rangle+o_\omega(1)
           =o_\omega(1)
$$
对 $L$ 一致。这里把测试作用在一侧的**普通向量**上，未对 $T_{i,L}$ 作有界算子范数断言。依半侧测量稿 (2) 后先取原列的弱半线极限，再取超积，得
$\langle w,\int\chi(t)e^{itD}\widetilde\rho(hg)e^{-itD}z\,dt\rangle=0$。先给 $z_i$ 截能量足以传入，去截断仍用施在 $w_i$ 上的共同界。取负侧近似单位，先在共同有界 $b$ 段读，便得 (2) 的正半轴。换号给另一半。三组极限顺序中没有从变动的制备范数推出超积楔代数内实现。

## 同时保留两楔的滤波

给任意非负连续、至多二次增长剖面 $g$，令 $H_g=b\int g(y)dp(y)$ 是整份横位置概率上的荷。这里 $p$ 已含质心。对整数 $n\ge3$ 取
$$
     f_n(x)=\left(\frac{2}{1+\sqrt{1+x/n}}\right)^{2n},
               \qquad x\ge0 .
$$
若 $u=A_+\Omega=A_-\Omega$，$A_\pm$ 在未平移的原网两楔，则 $f_n(H_g)u$ 仍有同一性质，制备范数至多原来的 $C_n$ 倍，与 $g$ 无关。可把 $g$ 乘任意正实数。并有
$$
    f_n(x)\longrightarrow e^{-x/2},\qquad
    0\le -2 f_n'(x)/f_n(x)=
          \frac{2}{\sqrt{1+x/n}\,(1+\sqrt{1+x/n})}\le1 .           \tag{4}
$$

确实 $f_n$ 在上、下半面取平方根主支，各有一条边界函数，在 $x>0$ 相同。两边分别有 $L^1$ Fourier 表示，频率分别非负及非正，按 $e^{itx}$ 读。说明绝对可和性，在 $x=-n$ 附近是光滑项加平方根乘光滑项，平移 $l$ 的 $L^2$ 差为 $O_n(|l|\sqrt{1+|\log|l||})$，由近 $2|l|$ 区和外部一阶导数平方积分即可。远处衰减 $O_n((1+|x|)^{-n})$ 且导数可积。因此边界有任意 $1/2<s<1$ 的 $H^s$ 范数，Fourier 变换可积。支撑也可直接移入相应半面求得。对正频率用 $e^{itH_g}$ 把 $A_+$ 共轭进原楔，对负频率同样处理 $A_-$。按标量 Fourier 表示弱积分，真空腿恰为所需向量。两楔所用的系数函数不同。

还允许在一组固定数目的 $0\le d_j\le1$ 有界剖面荷上乘固定紧支光滑函数 $w(H_{d_1},\ldots,H_{d_m})$。以 Fourier 积分保留 $\sum|t_j|\le L$ 的支撑即可把范数再乘固定常数，楔沿 $v$ 至多扩大 $L$，真空腿误差至多 $C_{w,k}L^{-k}\|u\|$，任意 $k$。因为所有剖面荷强对易，且 $|\sum t_j d_j|\le L$，用剖面稿的几何公式即可。若 $N$ 是倍率的固定正幂，则 $L=\sqrt N$ 已足以抵消任意固定幂的归一化损失。

[slow]: ../../20261211-conformal-locality/horizon/slow.md
[ends]: ../../20261211-conformal-locality/horizon/ends.md
[smooth]: ../../20261211-conformal-locality/horizon/split.md
[ward]: ../../20261211-ising-c4-02-entropy/balance/ward.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
