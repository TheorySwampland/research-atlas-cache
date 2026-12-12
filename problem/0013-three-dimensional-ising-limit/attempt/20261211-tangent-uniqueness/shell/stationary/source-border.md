# 热流范数的积分只需有界

采用[移动高斯的磁标定 (1)–(7)](source-charge.md)、[大动量环 (3)–(5)](source-disk.md)、[重权上盖 (3)–(5)](source-history.md)和[动量入口 (1)–(6)](source-dini.md)所列输入。另用 05 [单磁角频率 (1)、(7)][angle]及其[双楔磁波 (1)–(4)][packet]、10 [变化测试 (2)–(3)][moving]、02 [共同磁多项式][common]和[截锥强连续 (1)–(2)][cone]。以下允许实际归一切线 $X_j\to X$ 变化，$r_j\to\infty$。结论不含一般重数的调和性。

## 结论

置
$$
  D_j(x)=m_{X_j}(r_j,r_j x),\qquad
  M_j(s)=\|W_{r_j,s}\|^2,\qquad
  W_{r,s}=e^{rP-r^2 s}e^{-sT}\zeta .
$$
$P$ 是第一水平轴动量，$T$ 为闭梯度上的压缩位置平方。$D_j$ 只用在 $x\ge 3/r_j^2$。以下两个条件等价，
$$
 \boxed{\qquad
     \sup_j\int_{3/r_j^2}^{1}\sqrt{D_j(x)}\,\frac{dx}{\sqrt x}<\infty ,
      \qquad
     \sup_j\int_0^1\sqrt{M_j(s)}\,ds<\infty .
       \qquad}                                                     \tag{1}
$$
在 (1) 下，[入口 (2)–(3)](source-dini.md#结论)全部成立。特别若 $a_X$ 是该稿的角平均最小值，则
$$
       \liminf_j a_X(x)D_j(x)\ge1,\qquad
       \liminf_j a_X(x)\,\pi x M_j(x/2)\ge1
                                                \quad(x>0).
                                                                    \tag{2}
$$
任一式在一处取等，极限切线 $X$ 整场尺度固定。取等未证。这里只用**范数的一次时间积分有界**，允许非消失的一份集中在零端。

还可以在 (1) 两处分别插入同一枚权 $w(x),w(s)$。有一枚可对所有实际切线共用的非减连续权，满足
$$
        w(0+)=0,\qquad w(1)=1,\qquad
        1\le \frac{w(t)}{w(s)}\le(t/s)^{1/8}
                                   \quad(0<s\le t\le1),             \tag{3}
$$
使上述结论仍成立。任意更大且满足 (3) 的权也可。此处不主张某一事先指定的正幂可取作 $w$。权可在一张固定的可数稠密磁窗表上按后文的统一尾模选择。

## 变化切线的角频率和径向导数

取 05 [双楔磁波 (4)][packet] 中的质量窗 $f$。以下 $p=|\mathbf p|$，$\varphi$ 为动量角，$I(\mathbf p)$ 为[磁标定稿](source-charge.md)的单磁梯度等距。写
$$
   v(\mathbf p)=I(\mathbf p)f=e^{i\varphi\mathcal J}v(p,0),\qquad
   v_n(p)=\mathbf1_{\mathcal J=n}v(p,0),\quad n\in\mathbb Z .
$$
$\mathcal J$ 为标记点处的转动，角正向可按此式选取。令
$$
 \begin{aligned}
    H_L(p)&=\|\partial_p v(p,0)\|^2+
                \sum_{|n|>Lp}(n/p)^2\|v_n(p)\|^2 ,\\
    e_f(R,L)^2&=\sup_{X\ {\rm 实际}}
                   \int_1^8 H_L(Ru)\,du .
 \end{aligned}
$$
必要的共同极限为
$$
              \lim_{L\to\infty}\limsup_{R\to\infty} e_f(R,L)=0 .
                                                                    \tag{4}
$$
固定 $X$ 的对应式直接见 [05 (1)、(7)][angle]。补充在变化切线上应用该证明的依据。

* 取任意收敛切线列及 $R_j\to\infty$。令 $\epsilon_j=1/(\sqrt2 R_j)$。05 [双楔磁波 (2)][packet]的两份 Schwartz 表示由该稿 (4) 统一选取，也可先乘任意固定光动量多项式。在 $|u|,|v|$、$1+|y|$ 的分档中，固定阶几何费用由两端的无限阶消失和快速衰减支付。因而只须对紧含在相反楔的两枚实紧支磁场证明二次尾。
* 10 [变化测试的另一槽][moving]中四段论证可用于这两枚磁场。确实，按 05 [双楔磁波 (1) 后][packet]，硬切与大环段只需两枚磁场真空向量、其乘积的固定阶能量图、局域性及两份抛物线图。前述普通图对共同磁多项式由 02 [共同向量族][common]连续，故乘积去真空后的横动量零附近仍有共同小量。抛物线图的二阶谱矩上盖及一次谱矩连续性见 02 [截锥强连续 (2) 前后][cone]，反向同理。因此各自的主光荷二次尾可以一致撤去。10 余下按 $\epsilon_j$ 乘环半径的两端求和只需共同几何常数、图上盖和壁幂。
* 在 05 [有限零线段 (1)][line]中每个固定的正高度参数处，改单位后的真面预测有共同上确界。只在这一步先将两端换成有界局域算子，真空向量的二次误差即可支付整个配对误差。具体按 t16x [实时间磁场 (3)][field]将 $\varphi(F)$ 写成单面磁乘法的实时间积分，在每个时刻把实磁乘法的数值截在 $[-N,N]$。所得算子仍在原楔紧内，范数至多为 $N$ 乘固定时间长度。利用单面磁窗共同四阶矩，替换的真空向量误差至多 $C_F/N$，推进后相同。固定 $N$ 时这些算子和伴随都强传递，因为每个时刻是有界连续柱及其固定实时间移动，见 05 [有限段 (2) 后][line]，再用紧时间积分。于是 10 变化测试的有限段论证适用，送 $N\to\infty$ 即得原配对。这里不要求对截断后的乘积求能量导数。
* 由以上二次尾及 10 [有界位置截断 (3)][moving]的有界型传递，位置二次矩在这组两楔磁波上趋于极限切线的抛物线矩，纵向位置二次矩趋零。固定有界位置权对这组强列的传递也可先在共同双楔有界测试上作，再于 $\sqrt{1+A}$ 图逼近。按 05 [角频率 (2)–(7)][angle]，去外包络的误差只用共同的单侧粗界。角二阶矩极限与角分布弱极限仍在同一极限切线上，后者见 05 [角分解 (6)–(9)][spin]，其证明只用纵向集中、横向紧性、固定横窗和单磁波的等距。因此高角二阶矩尾消失，径向导数的平方积分也趋零。

如 (4) 失败，取 $L_j,R_j\to\infty$ 及相应切线，再取收敛子列即矛盾。全角和径向项不取极限时的共同上盖沿用[大动量环 (3)](source-disk.md)。

## 把热流的角导数放回测试

略去 $j$，记 $r=r_j$。在[磁标定稿 (5)](source-charge.md#标量热方程)的标量热方程中，源的绝对值为
$$
          |\langle\nabla v,\nabla\widehat W_{r,s}\rangle| .
$$
记 $X_s=\mathbf p-2rs e_1$，省去帽子，以 $W$ 表 $\widehat W_{r,s}$。$W=e^{r p\cos\varphi-r^2s} e^{i\varphi\mathcal J}W_0(p)$，这里 $W_0(p)$ 是 $e^{-sT}\zeta$ 在第一轴的径向代表。于是
$$
 \begin{aligned}
    \partial_\varphi W&=i\mathcal J W-rp\sin\varphi\, W ,\\
    \|\partial_\varphi W\|^2&=\|\mathcal J W\|^2+
                                   (rp\sin\varphi)^2\|W\|^2 .
 \end{aligned}
$$
这在几乎处处的正动量上成立。可先限在动量环，转动协变的角函数有一次弱导数就给出转动域，亦可用有限角投影后求和。

由[磁标定 (3)](source-charge.md)的 $\Pi\nabla v=0$，配 $\partial_\varphi v$ 时第一行末项**整项为零**。消去之后才按 $|n|\le Lp$ 和余部切分。在低段用 $\mathcal J$ 的谱把另一份角导数也放在 $v$ 上，高段用第二行。得到逐点上盖
$$
  |\langle\nabla v,\nabla W\rangle|
        \le H_L(p)^{1/2}\|\nabla W\|
                          +L^2\|f\|_{L^2(\rho_X)}\|W\| .             \tag{5}
$$
这一步若在去掉整项前只用 $\|\nabla W\|$，在 $s\downarrow0$ 时会丢掉低角段的增益。

在 $s\in[l,2l]$，取 $R=rl\ge1$、$2l\le1$。按[大动量环 (4)](source-disk.md)的两次高斯积分，
$$
 \int_l^{2l}\int e^{-|X_s|^2/(4s)}H_L(p)\,d^2\mathbf p\,ds
       \le C_f l^2\big[e_f(R,L)^2+e^{-c R^2/l}\big] .
$$
区间 $[R,8R]$ 外用未切角的上盖，每个固定动量盘还可用[局部估计 (2)](source-charge.md)。由[高斯位置能量 (8)](source-shift.md)，
$$
 \int_l^{2l}\!\|e^{|X_s|^2/(8s)}\nabla W\|^2 ds\le C M^*(l,r),
                   \qquad M^*(s,r)=\|e^{|X_s|^2/(8s)}W\|^2
$$
且 $M^*$ 非增。$\|W\|_1\le C\sqrt s\sqrt{M^*(s,r)}$。故 (5) 在整档上的一次时间、一次空间费用至多
$$
       C_f l\sqrt{M^*(l,r)}
                [e_f(rl,L)+e^{-c r^2l}+L^2\sqrt l] .
                                                                    \tag{6}
$$
指数中的 $c$ 已缩小。这里的一次费用是绝对值积分，不依赖各档间的符号。

## 时间端点

取 $l$ 为二幂。$l\le r^{-1/2}$ 的全部费用先按[大动量环 (5) 后](source-disk.md)作，至多
$$
 C_f\sqrt{N_X(r)}\big[r^{-1/4}+r^{-1/2}\log(2+r)\big]=o(1),
           \qquad N_X(r)=1/(rK_X(r))\le C r^{2\beta-1}.
$$
这里使用 $2\beta-1<1/2$。其余小档有 $rl\ge1/l$，(6) 的方括号可以取为不随 $r$ 的
$$
      \omega_f(l)=e^{-c/l}+
                \inf_{L\ge1}\left[\sup_{R\ge1/l}e_f(R,L)+L^2\sqrt l\right] .
$$
由 (4) 先固定 $L$ 再令 $l\downarrow0$，得 $\omega_f(l)\to0$。采用[重权上盖 (3)](source-history.md)，如该稿的时间求和，至多另付 $C_f r^{\beta-3/2}\log^2(2+r)$ 即可把 $\sqrt{M^*(l,r)}$ 换成 $2\sqrt{M(l/2,r)}$。后者乘 $l$ 由 $\sqrt M$ 在 $[l/4,l/2]$ 的积分支付。因此 (1) 下对每个上述 $f$，
$$
    \lim_{\eta\downarrow0}\limsup_j
       \sup_{r_j^{-2}\le t\le\eta}
       \|b_{r_j,t}(\cdot;f)-
              \overline{f(0)}G_t(\cdot-2r_j t e_1)\|_1=0 .          \tag{7}
$$
这里 $b$ 为梯度的磁系数，$G_t=(4\pi t)^{-1}e^{-|\,\cdot\,|^2/(4t)}$。标量方程的初值、热收缩和动量截断同[原证明](source-disk.md)。只用 (6) 对整档的上盖支付该档内的任意部分。

(1) 的等价由[高斯平均 (5)](source-history.md)及该式后两条单调界，取固定上端并积分。改变上端任一固定倍不影响有界性，因 $M$ 及 $D_j$ 均非增。由 (1) 得 $D_j(x)\le C/x$ 于 $3/r_j^2\le x\le1$，近起点用 $D_j\le C N_{X_j}(r_j)$。在[动量入口 (2)–(6)](source-dini.md)中，历史条件只用于这个逐点上盖及 (7)。故得 (2) 和相同的弱极限、初值标定。

## 可撤一枚慢权

对可数稠密的上述质量窗表 $f_n$，将各 $\omega_{f_n}$ 先除以 $1+\sup_{0<l\le1/2}\omega_{f_n}(l)$，和记为
$$
   u(t)=\sum_{n\ge1}2^{-n}
      \frac{\sup_{l\le t,\ l\le1/2}\omega_{f_n}(l)}
                      {1+\sup_{l\le1/2}\omega_{f_n}(l)} .
$$
$u(0+)=0$。把 $u(1)$ 增至一，置
$$
            w(s)=\sup_{s\le t\le1}(s/t)^{1/8}\sqrt{u(t)} .
$$
它满足 (3)，零端极限可把 $t$ 切成固定小段和余段验证。对每枚固定表中窗有 $\omega_{f_n}(l)/w(l)\to0$。故在 (6) 以带权的一次积分求和也给 (7)。入口末段只需在稠密表求初值，再用长度图连续性。

带权 (1) 的等价仍由相同两条单调界，固定倍时间伸缩时权的比值有共同上盖。此时
$$
       D_j(x)\le C/(x w(x)^2)\le C x^{-5/4}
                              \qquad(3/r_j^2\le x\le1).
$$
[入口稿 (4) 前](source-dini.md)的 $\mathcal E_1,\mathcal E_2$ 仍有界，因 $x^{1/2-5/4}$ 可积。故相同的算子图和弱极限有效。长度截断 $\|\mathcal C_{\le L}\|\le C(1+L)^{5/4}$，对偶 Schwartz 磁波仍足够。其余证明不变。对未带权的 (1)，还可直接由 Fatou 及[调和稿的长度图步骤][harmonic]得 $(1+\Lambda)^{-1}\mathcal C\in\mathcal K$。

**界限。** (4) 使用 05 的极限次序，没有给出角尾或径向消失的明确速率。未推得仅凭 $xD_j(x)$ 有界就能读取同一初值，也未证明存在满足 (1) 的检测列。一般重数调和性另见 rotation [端点](../../harnack/rotation/border.md)及[慢权](../../harnack/rotation/slow.md)，两份慢权满足 (3) 时取逐点最大。

[angle]: ../../../20261211-ising-c4-05/energy/angle.md
[packet]: ../../../20261211-ising-c4-05/energy/packet.md
[spin]: ../../../20261211-ising-c4-05/boost/spin.md
[moving]: ../../../20261211-ising-c4-10-replica-coupling/orbit/moving.md
[common]: ../../../20261211-ising-c4-02-entropy/infinite/weak.md
[cone]: ../../../20261211-ising-c4-02-entropy/infinite/cone.md
[line]: ../../../20261211-ising-c4-05/energy/line.md
[field]: ../../../20261211-ising-kac-fold/modular/energy.md
[harmonic]: ../../harnack/rotation/dini.md
