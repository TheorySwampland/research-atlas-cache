# 强双副本只留下两枚奇磁首项

ising-max-03，Lacia。采用[双团分类 (1)–(3)](third.md)（`1dd23d27`）、[内调和 (1)–(6)](twin.md)、[纵推进 (1)–(2)](flat.md)（`04d1194e`）、02 [全奇一致首项 (1)][uniform]、[两端方向 (1)–(3)][unique]及本端[全偶短带 (1)](even.md)（后三者 Git blob `2778401f96a3`、`c69ca9bab692`、`b34a895d542f`）及各自候选前件。不要求磁幂指数有极限。

## 结论

若某条实际切线 $X$ 的线段内段缺陷非零，双团稿的选择可同时满足下式。设 $X_i=\sigma_{\log h_i}X\to_\omega X_*$，$Z_*$ 是 $X_*$ 上 02 奇磁首项的相容长度代表，$b=b_1+b_2,\ \tau=b_2/b$。在强双副本中以 $X_j=\sqrt{b_j/b}\,Y_j$ 作质心变量，测度取 $dX_1dX_2\,db_1db_2/(b_1 b_2)$，按酉换元吸收 Jacobian。存在 $c\in L^2(d\tau)$，支于固定内紧段，使
$$
 \boxed{\begin{aligned}
 I^*P\mathcal Z&=F(b)c(\tau)\, Z_*\otimes Z_* ,
      &&\text{局部且与两个质心变量无关},\\
 I^*P z&=F(b)c(\tau)\,
       e^{-\{b|X|^2+b_1\Lambda_1^2+b_2\Lambda_2^2\}/2}
                                    (Z_*\otimes Z_*).
 \end{aligned}}                                                     \tag{1}
$$
$F$ 为纵推进稿 (1) 所选同一窗，$P$ 为两楔支撑，$I$ 为[强副本 (1)](copy.md)。第一行在 $V$ 有限窗、总 $b$ 正紧带读。未证 $c$ 非零，未把它识别为线段缺陷密度。特别这里没有假设两份翻号由外部独立对称给定。

## 选定倍率保留真实增长

记 $B_X(h)=hK_X(h)$，在本节 $B_X$ 不是推进。取 02 统一首项许可的 $\eta>0$，令 $0<2\epsilon<\eta,\ 2\beta+2\epsilon<3/2$。在双团稿取
$$
            2\beta+2\epsilon<p<p_1<p_0<3/2 .
$$
先对
$$
                 \frac{n(h) B_X(h)^2}{h^{2+2\epsilon}}
$$
取趋零纪录，由双团稿 (3) 它趋于无穷。于是对 $t\ge1$ 有
$$
          \sqrt{n(th)}\le t^{1+\epsilon}
                           \frac{B_X(h)}{B_X(th)}\sqrt{n(h)}
                    \le C t^{2\beta+\epsilon}\sqrt{n(h)} .           \tag{2}
$$
后式为滑动幂。取足够大的固定 $T_0$，使 $C T_0^{2\beta+\epsilon}<T_0^p$。在 $[h,T_0h]$ 必有一点 $h'$ 满足 $h'n'(h')/(2n(h'))\le p$，否则沿段积分矛盾。把 $h$ 换成 $h'$，由于 $n$ 单调，$B_X$ 在有界倍率内可比，(2) 第一项也仍成立，只在右边加统一常数。这一步避免对实际磁二点的瞬时对数导数加假设。

重作纵推进稿的中心选择。按该稿的概率，对 $l\ge0$，
$$
   \mathbb E\left(
    \frac{\|\mathbf1_{V_c\le 4^l h^2}x\|}
         {\|w_{h,c}\|\, 2^{l(1+2\epsilon)}
                        B_X(h)/B_X(2^l h)}\right)^2
                  \le C\,2^{-2l\epsilon}.
$$
可在原选取中要求这些随机量的平方和有统一上盖。因 $2\beta+2\epsilon<p$，它还给原有多项式尾，双团、基态、纵推进和局部调和证明均保留。取极限用
$B_X(h_i t)/B_X(h_i)=t K_{X_i}(t)$。记 $m(u)=\sqrt{K_{X_*}(1/u)/u}$，由连续窗和有界倍率比较得
$$
        \|\mathbf1_{\sqrt U\le R}\mathcal Z\|
             \le C\, R^{1+2\epsilon}/m(1/R)^2\qquad(R\ge1).        \tag{3}
$$
这里的 $m$ 读**同一枚** $X_*$，不能各自用粗上下幂再期待余幂抵消。

## 双磁方向

按强副本稿，$P\mathcal Z$ 在强双副本，交织两份质心及其有界群由有限横窗、一次矩截尾和两时演化给出。总翻号对 $I$ 是两份翻号的乘积。由内调和稿去质心，内部局部波记作 $A$，在 $b_1,b_2$ 正紧带上有
$$
 \begin{gathered}
    T=\frac{M_1^2}{1-\tau}+\frac{M_2^2}{\tau},\qquad
    W=(1-\tau)\Lambda_1^2+\tau\Lambda_2^2,\qquad
                        \cos(t\sqrt T) A=A ,\\
       \|\mathbf1_{\sqrt W\le R} A\|\le C R^{2\epsilon}/m(1/R)^2 .
                                                                    \tag{4}
 \end{gathered}
$$
范数包括纵动量积分，来自 (3) 以及两质心圆盘面积。尤其增长阶小于 $1/2$。取偶 Schwartz 窗 $f$，Fourier 支于 $[-1,1]$ 且 $f(0)=1$。对 $w$ 支在 $\sqrt W\le l$，余弦配对只需 $\sqrt W\le l+R$。

在偶偶部分，由全偶短带 (1)，分别对两份低质量投影估计，得
$\|f(R\sqrt T)w\|\lesssim_l R^{-2\theta}\|w\|$，可取 $1/4<\theta<1/2$。具体用 $\sqrt T\le u$ 的投影小于两份 $M_j\le u$ 的直积，$\sqrt W\le l$ 的投影小于两份 $\Lambda_j\le C l$ 的直积，再按输出频率二幂求和。故配对为零。

在奇奇部分取 $w$ 使
$$
                \langle Z_*\otimes Z_*,w(b_1,b_2)\rangle=0
                                       \quad\text{几乎处处} .
$$
在两个长度窗上，02 统一首项的张量积展开中双首项恰消去。余下的范数在两份 $M_j\le u$ 的直积上为 $O_l(u^\eta m(u)^2)\|w\|$，$u$ 足够小。再按二幂求和，用滑动幂与 $f$ 的快降控制远端，得
$$
             \|f(R\sqrt T)w\|\le C_l R^{-\eta}m(1/R)^2\|w\|.
$$
与 (4) 合并，$2\epsilon<\eta$ 使配对为零。因此 $A$ 在每个固定两份长度矩形里均为相应两份代表的乘积乘标量函数。用稍大的 $\sqrt W$ 窗包含该矩形即合法。每份代表在每个正长度上的范数有正下盖，逐窗相容给同一标量函数 $a(b_1,b_2)$，在当前正紧带平方可积。

最后 $U$ 与总推进对易。未加指数的 $u_i$ 有纵推进稿 (1) 的精确分离，故在固定 $U$ 窗上
$$
                F(b)e^{isB}\mathcal Z=F(e^s b)\mathcal Z
                                        \quad(s\in\mathbb R).
$$
可先对连续窗传递，扩至稍宽的总 $b$ 带。投到强双副本后 $e^{isB}$ 只平移 $\log b$，保持 $\tau,X_j$。以 $s$ 积分或用 Fubini 得 $a(b_1,b_2)=F(b)c(\tau)$，$F=0$ 处原波也为零。$db_1db_2/(b_1 b_2)=(db/b)d\tau/(\tau(1-\tau))$，故有 (1) 的平方可积性。

[uniform]: ../../20261211-ising-c4-02-entropy/glancing/uniform.md
[unique]: ../../20261211-ising-c4-02-entropy/glancing/liouville.md
